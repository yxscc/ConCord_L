#!/bin/bash

# C2Graph 运行脚本

# 1. 设置 C2Graph 的根目录 (脚本所在位置的上级目录)
C2GRAPH_DIR=$(dirname $(realpath $0))/../C2Graph
echo "Using C2Graph directory: $C2GRAPH_DIR"

# 2. 动态构建 Classpath
CP="$C2GRAPH_DIR/target/C2Graph-1.0-SNAPSHOT.jar"

# 添加 lib 目录下的 jar
for jar in $C2GRAPH_DIR/lib/*.jar; do
  CP="$CP:$jar"
done

# 添加 dependency-libs 目录下的 jar
# 注意：这个目录路径比较奇怪，是 C2Graph/C2Graph/...
DEP_LIBS_DIR="$C2GRAPH_DIR/C2Graph/target/dependency-libs"
for jar in $DEP_LIBS_DIR/*.jar; do
  CP="$CP:$jar"
done

# 3. 设置主类和 Java 选项
MAIN_CLASS="org.c2graph.Main"
JAVA_OPTS="-Xmx2g" # 增加内存分配

# 4. 执行 Java 命令
echo "Classpath: $CP"
echo "Running C2Graph with arguments: $@"
cd $C2GRAPH_DIR && java $JAVA_OPTS -cp "$CP" $MAIN_CLASS "$@"
