# Patch Context: SYZBOT-e62f8ba2b2af8dbd

## Section 1
- **Source**: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/commit/?id=26b471c7e2f7befd0f59c35b257749ca57e0ed70

### Commit Message
```
[PATCH] KVM: nVMX: Fix bad cleanup on error of get/set nested state
 IOCTLs

The handlers of IOCTLs in kvm_arch_vcpu_ioctl() are expected to set
their return value in "r" local var and break out of switch block
when they encounter some error.
This is because vcpu_load() is called before the switch block which
have a proper cleanup of vcpu_put() afterwards.

However, KVM_{GET,SET}_NESTED_STATE IOCTLs handlers just return
immediately on error without performing above mentioned cleanup.

Thus, change these handlers to behave as expected.

Fixes: 8fcc4b5923af ("kvm: nVMX: Introduce KVM_CAP_NESTED_STATE")

Reviewed-by: Mark Kanda <mark.kanda@oracle.com>
Reviewed-by: Patrick Colp <patrick.colp@oracle.com>
Signed-off-by: Liran Alon <liran.alon@oracle.com>
Signed-off-by: Paolo Bonzini <pbonzini@redhat.com>
---
 arch/x86/kvm/x86.c | 22 ++++++++++++++--------
 1 file changed, 14 insertions(+), 8 deletions(-)
```

### File: `arch/x86/kvm/x86.c`

**Changed lines:**
```diff
+		r = -EFAULT;
-			return -EFAULT;
+			break;
-			return r;
+			break;
-				return -EFAULT;
-			return -E2BIG;
+				r = -EFAULT;
+			else
+				r = -E2BIG;
+			break;
+
+		r = -EFAULT;
-			return -EFAULT;
+			break;
+		r = -EINVAL;
-			return -EINVAL;
+			break;
-			return -EINVAL;
+			break;
-			return -EINVAL;
+			break;
```
