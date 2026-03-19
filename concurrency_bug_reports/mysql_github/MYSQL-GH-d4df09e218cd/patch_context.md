# Patch Context: MYSQL-GH-d4df09e218cd

## Section 1
- **Source**: https://github.com/mysql/mysql-server/commit/d4df09e218cd45d619d9c5bd894cd50b018ef745

### Commit Message
```
[PATCH] Bug#37065268 Null Pointer Exception in ReconnectTest

This patch for MySQL 8.4 and up reverts some changes that were
introduced in fixes for bug#29931625 "fix Java 11 deprecation
warnings" and bug#31710047 "distinct SessionFactories should not
share DomainTypeHandlers."

I begin by looking at SessionFactoryImpl in Cluster 7.4, where two
maps, proxyClassToDomainClass and typeToHandlerMap, are both marked
"TODO make this non-static." I understand this comment to be correct
in the second case (typeToHandlerMap), but incorrect in the first
one (proxyClassToDomainClass).

When Cluster/J creates an object for a user in session.newInstance(),
the object will belong to a proxy class. The proxyClassToDomainClass
map can associate the proxy class with some other class from the
user's code. This mapping is not tied to a specific database or
SessionFactory, and it does not become invalid after a disconnect.
It can safely be static, and the logic from bug#31710047 that cleared
this map after reconnect handling is unnecessary.

When the Java Module System was introduced in Java version 11,
Proxy.getProxyClass() was marked as deprecated (though not
for removal), because the returned class cannot be used in
other modules to create objects. This makes no difference at
all to Cluster/J, where the class is simply used as a hash key.
This patch reverts the work-around for getProxyClass() introduced
with bug#29931625.

All the synchronization needed to accees both maps is done in
SessionFactoryImpl, so this patch removes locking from
SessionImpl.

Change-Id: I66dce9b46e99f1ee3290c0d2f9f6b5921df4fbd8
---
 .../clusterj/core/SessionFactoryImpl.java     | 46 ++++++-------------
 .../com/mysql/clusterj/core/SessionImpl.java  | 12 ++---
 .../core/metadata/DomainTypeHandlerImpl.java  | 11 +++--
 .../clusterj/core/spi/DomainTypeHandler.java  |  2 +-
 .../CrazyDomainTypeHandlerFactoryImpl.java    |  2 +-
 5 files changed, 27 insertions(+), 46 deletions(-)
```

### File: `storage/ndb/clusterj/clusterj-core/src/main/java/com/mysql/clusterj/core/SessionFactoryImpl.java`

**Changed lines:**
```diff
+import java.util.concurrent.ConcurrentHashMap;
-    /** Map of Proxy Interfaces to Domain Class */
-    final private Map<String, Class<?>> proxyInterfacesToDomainClassMap = new HashMap<String, Class<?>>();
+    /** Map of Proxy to Class */
+    static private Map<Class<?>, Class<?>> proxyClassToDomainClass =
+            new ConcurrentHashMap<>();
-    public <T> DomainTypeHandler<T> getDomainTypeHandler(Class<T> cls) {
+    <T> DomainTypeHandler<T> getDomainTypeHandler(Class<T> cls) {
-    /** Generate a key from the given interfaces to lookup the proxyInterfacesToDomainClass map
-     * @param proxyInterfaces List of proxy interfaces to generate the key from
-     * @return the generated lookup key
-     */
-    private static String generateProxyInterfacesKey(Class<?>[] proxyInterfaces) {
-        // The generated key is of form : CanonicalNameOfInterface1;CanonicalNameOfInterface2;...
-        StringBuilder key = new StringBuilder();
-        for (Class<?> proxyInterface : proxyInterfaces) {
-            key.append(proxyInterface.getCanonicalName()).append(';');
-        }
-        return key.toString();
-    }
-
-    public <T> DomainTypeHandler<T> getDomainTypeHandler(Class<T> cls, Dictionary dictionary) {
+    <T> DomainTypeHandler<T> getDomainTypeHandler(Class<T> cls, Dictionary dictionary) {
-                    + cls.getName() + "(" + cls
-                    + ") returned " + domainTypeHandler);
+                    + cls.getName() + "(" + cls + ") returned " + domainTypeHandler);
-                        + cls.getName() + "(" + cls
-                        + ") returned " + domainTypeHandler);
+                        + cls.getName() + "(" + cls + ") returned " + domainTypeHandler);
-                Class<?>[] proxyInterfaces = domainTypeHandler.getProxyInterfaces();
-                if (proxyInterfaces != null) {
-                    String key = generateProxyInterfacesKey(proxyInterfaces);
-                    proxyInterfacesToDomainClassMap.put(key, cls);
+                Class<?> proxyClass = domainTypeHandler.getProxyClass();
+                if (proxyClass != null) {
+                    proxyClassToDomainClass.put(proxyClass, cls);
-    public <T> DomainTypeHandler<T> getDomainTypeHandler(T object, Dictionary dictionary) {
+    <T> DomainTypeHandler<T> getDomainTypeHandler(T object, Dictionary dictionary) {
-            // The underlying class is a Proxy. Retrieve the interfaces implemented
-            // by the proxy class and use them to fetch the domain class from
-            // proxyInterfacesToDomainClass map.
-            Class<?>[] proxyInterfaces = cls.getInterfaces();
-            String key = generateProxyInterfacesKey(proxyInterfaces);
-            cls = proxyInterfacesToDomainClassMap.get(key);
+            cls = proxyClassToDomainClass.get(cls);
-            factory.proxyInterfacesToDomainClassMap.clear();
```

### File: `storage/ndb/clusterj/clusterj-core/src/main/java/com/mysql/clusterj/core/SessionImpl.java`

**Changed lines:**
```diff
-    protected synchronized <T> DomainTypeHandler<T> getDomainTypeHandler(T object) {
-        DomainTypeHandler<T> domainTypeHandler =
-                factory.getDomainTypeHandler(object, dictionary);
-        return domainTypeHandler;
+    protected <T> DomainTypeHandler<T> getDomainTypeHandler(T object) {
+        return factory.getDomainTypeHandler(object, dictionary);
-    public synchronized <T> DomainTypeHandler<T> getDomainTypeHandler(Class<T> cls) {
-        DomainTypeHandler<T> domainTypeHandler =
-                factory.getDomainTypeHandler(cls, dictionary);
-        return domainTypeHandler;
+    public <T> DomainTypeHandler<T> getDomainTypeHandler(Class<T> cls) {
+        return factory.getDomainTypeHandler(cls, dictionary);
```

### File: `storage/ndb/clusterj/clusterj-core/src/main/java/com/mysql/clusterj/core/metadata/DomainTypeHandlerImpl.java`

**Changed lines:**
```diff
+    /** The Proxy class for the Domain Class. */
+    private Class<T> proxyClass;
+
-    @SuppressWarnings( "unchecked" )
+    @SuppressWarnings( {"unchecked","deprecation"} )
+            proxyClass = (Class<T>)
+                Proxy.getProxyClass(cls.getClassLoader(), proxyInterfaces);
-    public Class<?>[] getProxyInterfaces() {
-        return proxyInterfaces;
+    public Class<?> getProxyClass() {
+        return proxyClass;
```

### File: `storage/ndb/clusterj/clusterj-core/src/main/java/com/mysql/clusterj/core/spi/DomainTypeHandler.java`

**Changed lines:**
```diff
-    public Class<?>[] getProxyInterfaces();
+    public Class<?> getProxyClass();
```

### File: `storage/ndb/clusterj/clusterj-test/src/main/java/testsuite/clusterj/domaintypehandler/CrazyDomainTypeHandlerFactoryImpl.java`

**Changed lines:**
```diff
-                public Class<?>[] getProxyInterfaces() {
+               public Class<?> getProxyClass() {
```
