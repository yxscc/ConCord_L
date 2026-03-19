"""
面向对象的状态机DSL模型

提供基于对象生命周期和状态机的查询接口
"""

from typing import List, Dict, Optional, Set, Union, Any
from dataclasses import dataclass
from concord.ccpg import CCPG, Event, EventType

class ObjectDef:
    """对象定义
    
    表示一类内核对象（如 work_struct, timer_list）
    """
    def __init__(self, name: str):
        self.name = name
        self.transitions: List['Transition'] = []
        self._initial_state = "Uninitialized"
    
    def initial_state(self, state: str) -> 'ObjectDef':
        """设置对象的初始状态"""
        self._initial_state = state
        return self
    
    def transition(self, 
                  event_trigger: 'EventTrigger', 
                  target_state: str,
                  source_state: Optional[Union[str, List[str]]] = None) -> 'ObjectDef':
        """定义状态转移"""
        print(f"[DEBUG] Inside ObjectDef.transition. self is {type(self)}")
        self.transitions.append(Transition(event_trigger, source_state, target_state))
        return self

class EventTrigger:
    """事件触发器
    
    定义触发状态转移的事件模式
    """
    def __init__(self, 
                 func_name: Optional[str] = None, 
                 event_type: Optional[EventType] = None,
                 arg_index: Optional[int] = None):
        self.func_name = func_name
        self.event_type = event_type
        self.arg_index = arg_index  # 哪个参数是该对象

    def matches(self, event: Event) -> bool:
        """检查事件是否匹配触发器"""
        if self.event_type and event.type != self.event_type:
            return False
        
        # 简单的函数名匹配（假设Event有target或name字段包含函数名）
        # 在实际实现中，可能需要更复杂的解析
        if self.func_name:
            # 假设 event.target 存储了函数名，或者 event 是函数调用
            # 这里做简化处理，适应 CCPG 的 Event 结构
            if event.target != self.func_name: 
                 return False
        
        return True

@dataclass
class Transition:
    trigger: EventTrigger
    source_state: Optional[Union[str, List[str]]]
    target_state: str

class Violation:
    """违例规则"""
    def __init__(self, name: str, obj_def: ObjectDef):
        self.name = name
        self.obj_def = obj_def
        self.trigger: Optional[EventTrigger] = None
        self.required_state: Optional[str] = None
        self.error_message: str = ""

    def trigger_on(self, event_trigger: EventTrigger) -> 'Violation':
        self.trigger = event_trigger
        return self

    def require_state(self, state: str) -> 'Violation':
        self.required_state = state
        return self

    def history_must_contain(self, event_trigger: 'EventTrigger') -> 'Violation':
        """
        定义在到达 trigger_on 事件之前，对象的事件历史中必须包含的事件。
        可用于替代 require_barrier。
        """
        # 在原型阶段，我们先简单记录下来。引擎实现时再处理。
        if not hasattr(self, 'required_history_events'):
            self.required_history_events = []
        self.required_history_events.append(event_trigger)
        return self

    def otherwise_report(self, message: str) -> 'Violation':
        self.error_message = message
        return self

    def check(self, ccpg: CCPG) -> List[Dict[str, Any]]:
        """执行检查 (引擎v3.0-alpha)"""
        results = []
        
        if not self.trigger:
             raise ValueError("Violation check triggered without a trigger condition.")

        # 1. 找到所有触发该违例检查的事件 (例如 kfree)
        trigger_events = []
        # TODO: 使用更高效的 EventQuery
        for event in ccpg.events:
            if self.trigger.matches(event):
                trigger_events.append(event)

        # 为快速查找转移规则创建map
        transitions_map = {}
        for t in self.obj_def.transitions:
            if t.trigger.func_name:
                 transitions_map[t.trigger.func_name] = t
        
        # 2. 对于每个触发事件，回溯其历史并检查不变式
        for trigger_event in trigger_events:
            history = self._resolve_history(trigger_event, ccpg)
            
            # 3. 根据历史推演最终状态
            current_state = self.obj_def._initial_state
            for event in history:
                trans = transitions_map.get(event.target)
                if trans:
                    # v3.1 引擎增强: 检查 source_state 是否匹配
                    if trans.source_state:
                        allowed_sources = trans.source_state if isinstance(trans.source_state, list) else [trans.source_state]
                        if current_state not in allowed_sources:
                            # 这是一个非法的状态转移，我们可以选择报告一个独立的违规
                            # 或者只是简单地忽略这个转移，因为它不符合状态机定义
                            # 为避免干扰，我们先忽略
                            continue
                    current_state = trans.target_state
            
            # 4. 检查 state invariant
            if self.required_state and current_state != self.required_state:
                results.append({
                    "violation": self.name,
                    "trigger_event": trigger_event,
                    "actual_state": current_state,
                    "required_state": self.required_state,
                    "message": self.error_message
                })
                continue # 避免重复报告
            
            # 5. 检查 history invariant
            if hasattr(self, 'required_history_events'):
                history_event_triggers = self.required_history_events
                
                history_targets = {e.target for e in history}
                
                for required_trigger in history_event_triggers:
                    # 简化检查：只检查函数名是否存在于历史路径中
                    if required_trigger.func_name not in history_targets:
                        results.append({
                            "violation": self.name,
                            "trigger_event": trigger_event,
                            "missing_history_event": required_trigger.func_name,
                            "message": self.error_message
                        })
                        break # 找到一个缺失就报告并继续下一个trigger_event
        
        return results

    def _resolve_history(self, trigger_event: Event, ccpg: CCPG) -> List[Event]:
        """
        [新引擎] V3.0-alpha
        基于时序逻辑（Happens-Before），为给定的触发事件（如kfree(obj)），
        回溯并构建出该对象实例的状态演化历史路径。
        """
        # TODO: 替换为真正的对象实例追踪
        target_obj_id = trigger_event.target 
        if not target_obj_id:
            return []

        # 1. 收集所有与该对象实例相关的状态转移事件
        relevant_events = []
        for trans_def in self.obj_def.transitions:
            # 使用 EventQuery 来高效筛选
            # 暂时假设 EventTrigger 和 EventPattern 可以互相转换
            # 或者 EventTrigger.matches 可以被引擎高效执行
            # 这里简化为遍历
            for event in ccpg.events:
                if event.target == target_obj_id and trans_def.trigger.matches(event):
                    relevant_events.append(event)
        
        # 2. 过滤出所有在时序上发生在 trigger_event 之前的事件
        predecessors = [e for e in relevant_events if ccpg.happens_before(e, trigger_event)]
        
        if not predecessors:
            return []
            
        # 3. 构建前驱HB图，并找到最长路径
        # 这是一个复杂的图算法，我们在这里用一个简化的逻辑来替代：
        # 我们假设状态演化是一条链，我们只需要把所有前驱事件按照HB关系排序即可。
        # 注意：这在存在并发分支时是不完全准确的，但作为原型是可行的第一步。
        
        # 使用 functools.cmp_to_key 进行拓扑排序
        from functools import cmp_to_key

        def compare_events(e1, e2):
            if ccpg.happens_before(e1, e2):
                return -1
            if ccpg.happens_before(e2, e1):
                return 1
            return 0

        sorted_history = sorted(predecessors, key=cmp_to_key(compare_events))
        
        return sorted_history


    def _resolve_state(self, trigger_event: Event, ccpg: CCPG) -> str:
        """
        [旧引擎-已废弃]
        回溯确定对象在 trigger_event 发生时的状态。
        """
        history = self._resolve_history(trigger_event, ccpg)
        
        # 根据历史路径推演最终状态
        current_state = self.obj_def._initial_state
        if not history:
            return current_state
            
        # 重新获取一次完整的转移定义，以便查询
        transitions_map = {} # TODO: 优化数据结构
        for t in self.obj_def.transitions:
            # 假设一个触发器只对应一个转移，这里简化
            if t.trigger.func_name:
                 transitions_map[t.trigger.func_name] = t
        
        for event in history:
            # 假设通过 event.target (函数名) 可以找到转移定义
            trans = transitions_map.get(event.target)
            if trans:
                # TODO: 检查 source_state 是否匹配
                current_state = trans.target_state

        return current_state

# 辅助构建函数
def Call(func_name: str) -> EventTrigger:
    return EventTrigger(func_name=func_name, event_type=EventType.FUNCTION_CALL)

def AsyncEvent(name: str) -> EventTrigger:
    # 假设异步事件有特殊的类型或标记
    return EventTrigger(func_name=name) # 简化




