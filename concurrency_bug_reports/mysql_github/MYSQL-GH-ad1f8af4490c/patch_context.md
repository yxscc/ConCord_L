# Patch Context: MYSQL-GH-ad1f8af4490c

## Section 1
- **Source**: https://github.com/mysql/mysql-server/commit/ad1f8af4490c52319ddeff961990b559a679622c

### Commit Message
```
[PATCH] BUG#25392280 - X PLUGIN RELEASES CONNECTIONS WHICH WERE NOT
 INITIALIZED WHEN VALIDATION OCCURS

Description
===========
Race condition that occurs seldom disconnects a client before
the authentication process is finished, even the client has a lot time left.

Analyzis
========
Race condition occurs when ngs::Servers verification callback goes
through all connected clients and in mean time a new client is beeing accepted.
Accepting takes some CPU cycles to mark the client as accepted and in
mean time the verification callback checks the clients data. The data aren't
valid thus the ngs::Server tries to release the object.

RB: 15100
Reviewed by: Grzegorz Szwarc <grzegorz.szwarc@oracle.com>
Reviewed-by: Andrzej Religa <andrzej.religa@oracle.com>
---
 rapid/plugin/x/ngs/include/ngs/client.h       |   4 +-
 .../include/ngs/interface/client_interface.h  |   4 +-
 .../include/ngs/interface/server_interface.h  |   3 +-
 rapid/plugin/x/ngs/include/ngs/server.h       |   3 +-
 .../x/ngs/include/ngs/server_client_timeout.h |  47 ++++
 rapid/plugin/x/ngs/src/client.cc              |   6 +-
 rapid/plugin/x/ngs/src/server.cc              |  44 +---
 .../plugin/x/ngs/src/server_client_timeout.cc |  54 +++++
 rapid/plugin/x/source_files.cmake             |   3 +-
 rapid/unittest/gunit/xplugin/mock/session.h   |  12 +-
 .../gunit/xplugin/server_client_timeout_t.cc  | 216 ++++++++++++++++++
 11 files changed, 347 insertions(+), 49 deletions(-)
 create mode 100644 rapid/plugin/x/ngs/include/ngs/server_client_timeout.h
 create mode 100644 rapid/plugin/x/ngs/src/server_client_timeout.cc
 create mode 100644 rapid/unittest/gunit/xplugin/server_client_timeout_t.cc
```

### File: `rapid/plugin/x/ngs/include/ngs/client.h`

**Changed lines:**
```diff
- * Copyright (c) 2015, 2016 Oracle and/or its affiliates. All rights reserved.
+ * Copyright (c) 2015, 2017 Oracle and/or its affiliates. All rights reserved.
-    virtual void reset_accept_time(const Client_state new_state = Client_accepted);
+    virtual void reset_accept_time();
```

### File: `rapid/plugin/x/ngs/include/ngs/interface/client_interface.h`

**Changed lines:**
```diff
- * Copyright (c) 2015, 2016 Oracle and/or its affiliates. All rights reserved.
+ * Copyright (c) 2015, 2017 Oracle and/or its affiliates. All rights reserved.
+  virtual void reset_accept_time() = 0;
+
```

### File: `rapid/plugin/x/ngs/include/ngs/interface/server_interface.h`

**Changed lines:**
```diff
- * Copyright (c) 2015, 2016 Oracle and/or its affiliates. All rights reserved.
+ * Copyright (c) 2015, 2017 Oracle and/or its affiliates. All rights reserved.
-
```

### File: `rapid/plugin/x/ngs/include/ngs/server.h`

**Changed lines:**
```diff
- * Copyright (c) 2015, 2016 Oracle and/or its affiliates. All rights reserved.
+ * Copyright (c) 2015, 2017 Oracle and/or its affiliates. All rights reserved.
-  void validate_client_state(chrono::time_point &oldest_object_time_of_life, const chrono::time_point& time_of_release, Client_ptr);
```

### File: `rapid/plugin/x/ngs/include/ngs/server_client_timeout.h`

**Changed lines:**
```diff
+/*
+ * Copyright (c) 2015, 2017 Oracle and/or its affiliates. All rights reserved.
+ *
+ * This program is free software; you can redistribute it and/or
+ * modify it under the terms of the GNU General Public License as
+ * published by the Free Software Foundation; version 2 of the
+ * License.
+ *
+ * This program is distributed in the hope that it will be useful,
+ * but WITHOUT ANY WARRANTY; without even the implied warranty of
+ * MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the
+ * GNU General Public License for more details.
+ *
+ * You should have received a copy of the GNU General Public License
+ * along with this program; if not, write to the Free Software
+ * Foundation, Inc., 51 Franklin St, Fifth Floor, Boston, MA
+ * 02110-1301  USA
+ */
+
+#ifndef MYSQLX_NGS_SERVER_CLIENT_TIMEOUT_H_
+#define MYSQLX_NGS_SERVER_CLIENT_TIMEOUT_H_
+
+#include "ngs_common/chrono.h"
+#include "ngs/interface/client_interface.h"
+#include "ngs_common/bind.h"
+
+
+namespace ngs
+{
+
+class Server_client_timeout
+{
+public:
+  Server_client_timeout(const chrono::time_point &release_all_before_time);
+  void validate_client_state(
+      ngs::shared_ptr<Client_interface> client);
+
+  chrono::time_point get_oldest_client_accept_time();
+
+private:
+  chrono::time_point m_oldest_client_accept_time;
+  const chrono::time_point& m_release_all_before_time;
+};
+
+} // namespace ngs
+
+#endif // MYSQLX_NGS_SERVER_CLIENT_TIMEOUT_H_
```

### File: `rapid/plugin/x/ngs/src/client.cc`

**Changed lines:**
```diff
- * Copyright (c) 2015, 2016 Oracle and/or its affiliates. All rights reserved.
+ * Copyright (c) 2015, 2017 Oracle and/or its affiliates. All rights reserved.
-void Client::reset_accept_time(const Client_state new_state)
+void Client::reset_accept_time()
-  m_state.exchange(new_state);
-  reset_accept_time();
```

### File: `rapid/plugin/x/ngs/src/server.cc`

**Changed lines:**
```diff
- * Copyright (c) 2015, 2016 Oracle and/or its affiliates. All rights reserved.
+ * Copyright (c) 2015, 2017 Oracle and/or its affiliates. All rights reserved.
+#include "ngs/server_client_timeout.h"
-void Server::validate_client_state(chrono::time_point &oldest_client_time, const chrono::time_point& time_of_release, Client_ptr client)
-{
-  const chrono::time_point client_time = client->get_accept_time();
-  const Client_interface::Client_state state = client->get_state();
-
-  if (Client_interface::Client_accepted_with_session != state &&
-      Client_interface::Client_running != state &&
-      Client_interface::Client_closing != state)
-  {
-    if (client_time <= time_of_release)
-    {
-      log_info("%s: release triggered by timeout in state:%i", client->client_id(), static_cast<int>(client->get_state()));
-      client->on_auth_timeout();
-      return;
-    }
-
-    if (!chrono::is_valid(oldest_client_time) ||
-        oldest_client_time > client_time)
-    {
-      oldest_client_time = client_time;
-    }
-  }
-}
-
-  chrono::time_point oldest_object_time;
+  log_debug("Supervision timeout - started client state verification");
-  log_info("Supervision timeout - started client state verification");
+  const chrono::time_point time_oldest =
+      chrono::now() - get_config()->connect_timeout;
+  const chrono::time_point time_to_release =
+      time_oldest + get_config()->connect_timeout_hysteresis;
-  chrono::time_point time_oldest = chrono::now() - get_config()->connect_timeout;
-  chrono::time_point time_to_release = time_oldest + get_config()->connect_timeout_hysteresis;
+  Server_client_timeout client_validator(time_to_release);
-  go_through_all_clients(ngs::bind(&Server::validate_client_state, this, ngs::ref(oldest_object_time), time_to_release, ngs::placeholders::_1));
+  go_through_all_clients(ngs::bind(&Server_client_timeout::validate_client_state, &client_validator, ngs::placeholders::_1));
-  if (chrono::is_valid(oldest_object_time))
+  if (chrono::is_valid(client_validator.get_oldest_client_accept_time()))
-    start_client_supervision_timer(oldest_object_time - time_oldest);
+    start_client_supervision_timer(client_validator.get_oldest_client_accept_time() - time_oldest);
+    client->reset_accept_time();
```

### File: `rapid/plugin/x/ngs/src/server_client_timeout.cc`

**Changed lines:**
```diff
+/*
+ * Copyright (c) 2015, 2017 Oracle and/or its affiliates. All rights reserved.
+ *
+ * This program is free software; you can redistribute it and/or
+ * modify it under the terms of the GNU General Public License as
+ * published by the Free Software Foundation; version 2 of the
+ * License.
+ *
+ * This program is distributed in the hope that it will be useful,
+ * but WITHOUT ANY WARRANTY; without even the implied warranty of
+ * MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the
+ * GNU General Public License for more details.
+ *
+ * You should have received a copy of the GNU General Public License
+ * along with this program; if not, write to the Free Software
+ * Foundation, Inc., 51 Franklin St, Fifth Floor, Boston, MA
+ * 02110-1301  USA
+ */
+
+#include "ngs/server_client_timeout.h"
+#include "ngs/log.h"
+
+using namespace ngs;
+
+Server_client_timeout::Server_client_timeout(
+    const chrono::time_point &release_all_before_time)
+: m_release_all_before_time(release_all_before_time) {
+}
+
+void Server_client_timeout::validate_client_state(
+    ngs::shared_ptr<Client_interface> client) {
+  const chrono::time_point client_accept_time = client->get_accept_time();
+  const Client_interface::Client_state state = client->get_state();
+
+
+
+  if (Client_interface::Client_accepted == state ||
+      Client_interface::Client_authenticating_first == state) {
+    if (client_accept_time <= m_release_all_before_time) {
+      log_info("%s: release triggered by timeout in state:%i", client->client_id(), static_cast<int>(state));
+      client->on_auth_timeout();
+      return;
+    }
+
+    if (!chrono::is_valid(m_oldest_client_accept_time) ||
+        m_oldest_client_accept_time > client_accept_time) {
+      m_oldest_client_accept_time = client_accept_time;
+    }
+  }
+}
... (truncated)
```

### File: `rapid/plugin/x/source_files.cmake`

**Changed lines:**
```diff
-# Copyright (c) 2015, 2016 Oracle and/or its affiliates. All rights reserved.
+# Copyright (c) 2015, 2017 Oracle and/or its affiliates. All rights reserved.
-
```

### File: `rapid/unittest/gunit/xplugin/mock/session.h`

**Changed lines:**
```diff
- * Copyright (c) 2015, 2016 Oracle and/or its affiliates. All rights reserved.
+ * Copyright (c) 2015, 2017 Oracle and/or its affiliates. All rights reserved.
-  MOCK_METHOD0(restart_client_supervision_timer, void());
-
+  MOCK_METHOD0(restart_client_supervision_timer, void ());
-
+  MOCK_METHOD0(reset_accept_time_void, bool ());
+
+  void reset_accept_time()
+  {
+    reset_accept_time_void();
+  }
```

### File: `rapid/unittest/gunit/xplugin/server_client_timeout_t.cc`

**Changed lines:**
```diff
+/* Copyright (c) 2015, 2017 Oracle and/or its affiliates. All rights reserved.
+
+ This program is free software; you can redistribute it and/or modify
+ it under the terms of the GNU General Public License as published by
+ the Free Software Foundation; version 2 of the License.
+
+ This program is distributed in the hope that it will be useful,
+ but WITHOUT ANY WARRANTY; without even the implied warranty of
+ MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.  See the
+ GNU General Public License for more details.
+
+ You should have received a copy of the GNU General Public License
+ along with this program; if not, write to the Free Software
+ Foundation, Inc., 51 Franklin St, Fifth Floor, Boston, MA  02110-1301  USA */
+
+#include <gtest/gtest.h>
+#include <gmock/gmock.h>
+
+#include "mock/session.h"
+#include "ngs/server_client_timeout.h"
+
+
+namespace ngs
+{
+
+namespace test
+{
+
+using namespace ::testing;
+// The ngs::chrono is missing string to time_point conversion
+// lets make initialize time constants in constructor
+// relativly from now()
+const ngs::chrono::time_point TIMEPOINT_RELEASE_ALL_BEFORE = chrono::now();
+const ngs::chrono::time_point TIMEPOINT_TO_RELEASE_1 = TIMEPOINT_RELEASE_ALL_BEFORE - ngs::chrono::milliseconds(500);
+const ngs::chrono::time_point TIMEPOINT_TO_RELEASE_2 = TIMEPOINT_RELEASE_ALL_BEFORE - ngs::chrono::milliseconds(1000);
+const ngs::chrono::time_point TIMEPOINT_TO_RELEASE_3 = TIMEPOINT_RELEASE_ALL_BEFORE - ngs::chrono::milliseconds(2000);
+const ngs::chrono::time_point TIMEPOINT_NOT_TO_RELEASE_1 = TIMEPOINT_RELEASE_ALL_BEFORE + ngs::chrono::milliseconds(2000);
+const ngs::chrono::time_point TIMEPOINT_NOT_TO_RELEASE_2 = TIMEPOINT_RELEASE_ALL_BEFORE + ngs::chrono::milliseconds(1000);
+const ngs::chrono::time_point TIMEPOINT_NOT_TO_RELEASE_3 = TIMEPOINT_RELEASE_ALL_BEFORE + ngs::chrono::milliseconds(500);
+
+
+class ServerClientTimeoutTestSuite: public Test
+{
+public:
+
+  ServerClientTimeoutTestSuite()
+  : sut(new Server_client_timeout(TIMEPOINT_RELEASE_ALL_BEFORE)) {
+  }
+
+
... (truncated)
```
