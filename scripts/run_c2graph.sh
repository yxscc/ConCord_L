#!/bin/bash

# C2Graph 运行脚本

# 1. 设置 C2Graph 的根目录 (脚本所在位置的上级目录)
SCRIPT_DIR=$(cd "$(dirname "$0")" && pwd)
REPO_ROOT=$(cd "$SCRIPT_DIR/.." && pwd)
C2GRAPH_DIR="$REPO_ROOT/C2Graph"
echo "Using C2Graph directory: $C2GRAPH_DIR"

# Prefer the repo-local JDK when the current shell has no usable JAVA_HOME.
LOCAL_JAVA_HOME="$REPO_ROOT/venv/toolchains/openjdk@17/17.0.19/libexec/openjdk.jdk/Contents/Home"
if [[ -z "${JAVA_HOME:-}" && -x "$LOCAL_JAVA_HOME/bin/java" ]]; then
  export JAVA_HOME="$LOCAL_JAVA_HOME"
fi

if [[ -n "${JAVA_HOME:-}" && -x "$JAVA_HOME/bin/java" ]]; then
  JAVA_BIN="$JAVA_HOME/bin/java"
else
  JAVA_BIN="java"
fi
echo "Using Java: $JAVA_BIN"

# 2. 使用 jar-with-dependencies (包含所有依赖)
CP="$C2GRAPH_DIR/target/C2Graph-1.0-SNAPSHOT-jar-with-dependencies.jar"

# 添加 lib 目录下的 jar (CDT 等额外依赖)
for jar in "$C2GRAPH_DIR"/lib/*.jar; do
  CP="$CP:$jar"
done

# 3. 设置主类和 Java 选项
MAIN_CLASS="org.c2graph.Main"
JAVA_OPTS="-Xmx2g" # 增加内存分配

# 4. 执行 Java 命令
echo "Classpath: $CP"
echo "Running C2Graph with arguments: $@"
cd "$C2GRAPH_DIR" && "$JAVA_BIN" $JAVA_OPTS -cp "$CP" $MAIN_CLASS "$@"
