# Patch Context: SYZBOT-019072ad24ab1d94

## Section 1
- **Source**: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/commit/?id=dec1277875a5974413068bfb67df7e87e51a189b

### Commit Message
```
[PATCH] efivarfs: use I_MUTEX_CHILD nested lock to traverse variables
 on resume

syzbot warns about a potential deadlock, but this is a false positive
resulting from a missing lockdep annotation: iterate_dir() locks the
parent whereas the inode_lock() it warns about locks the child, which is
guaranteed to be a different lock.

So use inode_lock_nested() instead with the appropriate lock class.

Reported-by: syzbot+019072ad24ab1d948228@syzkaller.appspotmail.com
Suggested-by: Al Viro <viro@zeniv.linux.org.uk>
Signed-off-by: Ard Biesheuvel <ardb@kernel.org>
---
 fs/efivarfs/super.c | 2 +-
 1 file changed, 1 insertion(+), 1 deletion(-)
```

### File: `fs/efivarfs/super.c`

**Changed lines:**
```diff
-	inode_lock(inode);
+	inode_lock_nested(inode, I_MUTEX_CHILD);
```

## Section 2
- **Source**: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/commit/?id=1110ce6a1e34fe1fdc1bfe4ad52405f327d5083b

### Commit Message
```
[PATCH 01/33] Revert "selftests/mm: remove local __NR_* definitions"

This reverts commit a5c6bc590094a1a73cf6fa3f505e1945d2bf2461.

The general approach described in commit e076eaca5906 ("selftests: break
the dependency upon local header files") was taken one step too far here:
it should not have been extended to include the syscall numbers.  This is
because doing so would require per-arch support in tools/include/uapi, and
no such support exists.

This revert fixes two separate reports of test failures, from Dave
Hansen[1], and Li Wang[2].  An excerpt of Dave's report:

Before this commit (a5c6bc590094a1a73cf6fa3f505e1945d2bf2461) things are
fine.  But after, I get:

	running PKEY tests for unsupported CPU/OS

An excerpt of Li's report:

    I just found that mlock2_() return a wrong value in mlock2-test

[1] https://lore.kernel.org/dc585017-6740-4cab-a536-b12b37a7582d@intel.com
[2] https://lore.kernel.org/CAEemH2eW=UMu9+turT2jRie7+6ewUazXmA6kL+VBo3cGDGU6RA@mail.gmail.com

Link: https://lkml.kernel.org/r/20250214033850.235171-1-jhubbard@nvidia.com
Fixes: a5c6bc590094 ("selftests/mm: remove local __NR_* definitions")
Signed-off-by: John Hubbard <jhubbard@nvidia.com>
Cc: Dave Hansen <dave.hansen@intel.com>
Cc: Li Wang <liwang@redhat.com>
Cc: David Hildenbrand <david@redhat.com>
Cc: Jeff Xu <jeffxu@chromium.org>
Cc: Andrei Vagin <avagin@google.com>
Cc: Axel Rasmussen <axelrasmussen@google.com>
Cc: Christian Brauner <brauner@kernel.org>
Cc: Kees Cook <kees@kernel.org>
Cc: Kent Overstreet <kent.overstreet@linux.dev>
Cc: Liam R. Howlett <Liam.Howlett@oracle.com>
Cc: Muhammad Usama Anjum <usama.anjum@collabora.com>
Cc: Peter Xu <peterx@redhat.com>
Cc: Rich Felker <dalias@libc.org>
Cc: Shuah Khan <shuah@kernel.org>
Cc: <stable@vger.kernel.org>
Signed-off-by: Andrew Morton <akpm@linux-foundation.org>
---
 tools/testing/selftests/mm/hugepage-mremap.c      |  2 +-
 tools/testing/selftests/mm/ksm_functional_tests.c |  8 +++++++-
 tools/testing/selftests/mm/memfd_secret.c     
```

### File: `tools/testing/selftests/mm/hugepage-mremap.c`

**Changed lines:**
```diff
-#include <asm-generic/unistd.h>
+#include <unistd.h>
```

### File: `tools/testing/selftests/mm/ksm_functional_tests.c`

**Changed lines:**
```diff
-#include <asm-generic/unistd.h>
+#include <unistd.h>
+#ifdef __NR_userfaultfd
+#endif
+#ifdef __NR_userfaultfd
+#endif
+#ifdef __NR_userfaultfd
+#endif
```

### File: `tools/testing/selftests/mm/memfd_secret.c`

**Changed lines:**
```diff
-#include <asm-generic/unistd.h>
+#include <unistd.h>
+#ifdef __NR_memfd_secret
+
+
+#else /* __NR_memfd_secret */
+
+int main(int argc, char *argv[])
+{
+	printf("skip: skipping memfd_secret test (missing __NR_memfd_secret)\n");
+	return KSFT_SKIP;
+}
+
+#endif /* __NR_memfd_secret */
```

### File: `tools/testing/selftests/mm/mkdirty.c`

**Changed lines:**
```diff
-#include <asm-generic/unistd.h>
+#include <unistd.h>
+#ifdef __NR_userfaultfd
+#endif /* __NR_userfaultfd */
+#ifdef __NR_userfaultfd
+#endif /* __NR_userfaultfd */
+#ifdef __NR_userfaultfd
+#endif /* __NR_userfaultfd */
```

### File: `tools/testing/selftests/mm/mlock2.h`

**Changed lines:**
```diff
-#include <asm-generic/unistd.h>
```

### File: `tools/testing/selftests/mm/protection_keys.c`

**Changed lines:**
```diff
-#include <asm-generic/unistd.h>
+#include <unistd.h>
```

### File: `tools/testing/selftests/mm/uffd-common.c`

**Changed lines:**
```diff
+#ifdef __NR_userfaultfd
+#else
+	return -1;
+#endif
```

### File: `tools/testing/selftests/mm/uffd-stress.c`

**Changed lines:**
```diff
-#include <asm-generic/unistd.h>
+
+#ifdef __NR_userfaultfd
+
+#else /* __NR_userfaultfd */
+
+#warning "missing __NR_userfaultfd definition"
+
+int main(void)
+{
+	printf("skip: Skipping userfaultfd test (missing __NR_userfaultfd)\n");
+	return KSFT_SKIP;
+}
+
+#endif /* __NR_userfaultfd */
```

### File: `tools/testing/selftests/mm/uffd-unit-tests.c`

**Changed lines:**
```diff
-#include <asm-generic/unistd.h>
+#ifdef __NR_userfaultfd
+
+#else /* __NR_userfaultfd */
+
+#warning "missing __NR_userfaultfd definition"
+
+int main(void)
+{
+	printf("Skipping %s (missing __NR_userfaultfd)\n", __file__);
+	return KSFT_SKIP;
+}
+
+#endif /* __NR_userfaultfd */
```

### File: `tools/testing/selftests/damon/damos_quota_goal.py`

**Changed lines:**
```diff
+            # effective quota was already minimum that cannot be more reduced
+            if expect_increase is False and last_effective_bytes == 1:
+                continue
```

### File: `arch/m68k/include/asm/sun3_pgalloc.h`

**Changed lines:**
```diff
-	memcpy(new_pgd, swapper_pg_dir, PAGE_SIZE);
-	memset(new_pgd, 0, (PAGE_OFFSET >> PGDIR_SHIFT));
+	if (likely(new_pgd != NULL)) {
+		memcpy(new_pgd, swapper_pg_dir, PAGE_SIZE);
+		memset(new_pgd, 0, (PAGE_OFFSET >> PGDIR_SHIFT));
+	}
```

### File: `arch/arm/mm/fault-armv.c`

**Changed lines:**
```diff
-		      unsigned long pfn, struct vm_fault *vmf)
+		      unsigned long pfn, bool need_lock)
-	/*
-	 * If we are using split PTE locks, then we need to take the page
-	 * lock here.  Otherwise we are using shared mm->page_table_lock
-	 * which is already locked, thus cannot take it.
-	 */
-	if (ptl != vmf->ptl) {
+	if (need_lock) {
+		/*
+		 * Use nested version here to indicate that we are already
+		 * holding one similar spinlock.
+		 */
-	if (ptl != vmf->ptl)
+	if (need_lock)
-	      unsigned long addr, pte_t *ptep, unsigned long pfn,
-	      struct vm_fault *vmf)
+	      unsigned long addr, pte_t *ptep, unsigned long pfn)
+	const unsigned long pmd_start_addr = ALIGN_DOWN(addr, PMD_SIZE);
+	const unsigned long pmd_end_addr = pmd_start_addr + PMD_SIZE;
+		/*
+		 * If we are using split PTE locks, then we need to take the pte
+		 * lock. Otherwise we are using shared mm->page_table_lock which
+		 * is already locked, thus cannot take it.
+		 */
+		bool need_lock = IS_ENABLED(CONFIG_SPLIT_PTE_PTLOCKS);
+		unsigned long mpnt_addr;
+
-		aliases += adjust_pte(mpnt, mpnt->vm_start + offset, pfn, vmf);
+		mpnt_addr = mpnt->vm_start + offset;
+
+		/* Avoid deadlocks by not grabbing the same PTE lock again. */
+		if (mpnt_addr >= pmd_start_addr && mpnt_addr < pmd_end_addr)
+			need_lock = false;
+		aliases += adjust_pte(mpnt, mpnt_addr, pfn, need_lock);
-			make_coherent(mapping, vma, addr, ptep, pfn, vmf);
+			make_coherent(mapping, vma, addr, ptep, pfn);
```

### File: `mm/internal.h`

**Changed lines:**
```diff
-void unmap_poisoned_folio(struct folio *folio, enum ttu_flags ttu);
+int unmap_poisoned_folio(struct folio *folio, unsigned long pfn, bool must_kill);
-static inline void unmap_poisoned_folio(struct folio *folio, enum ttu_flags ttu)
+static inline int unmap_poisoned_folio(struct folio *folio, unsigned long pfn, bool must_kill)
+	return -EBUSY;
```

### File: `mm/memory-failure.c`

**Changed lines:**
```diff
-void unmap_poisoned_folio(struct folio *folio, enum ttu_flags ttu)
+int unmap_poisoned_folio(struct folio *folio, unsigned long pfn, bool must_kill)
-	if (folio_test_hugetlb(folio) && !folio_test_anon(folio)) {
-		struct address_space *mapping;
+	enum ttu_flags ttu = TTU_IGNORE_MLOCK | TTU_SYNC | TTU_HWPOISON;
+	struct address_space *mapping;
+
+	if (folio_test_swapcache(folio)) {
+		pr_err("%#lx: keeping poisoned page in swap cache\n", pfn);
+		ttu &= ~TTU_HWPOISON;
+	}
+	/*
+	 * Propagate the dirty bit from PTEs to struct page first, because we
+	 * need this to decide if we should kill or just drop the page.
+	 * XXX: the dirty test could be racy: set_page_dirty() may not always
+	 * be called inside page lock (it's recommended but not enforced).
+	 */
+	mapping = folio_mapping(folio);
+	if (!must_kill && !folio_test_dirty(folio) && mapping &&
+	    mapping_can_writeback(mapping)) {
+		if (folio_mkclean(folio)) {
+			folio_set_dirty(folio);
+		} else {
+			ttu &= ~TTU_HWPOISON;
+			pr_info("%#lx: corrupted page was clean: dropped without side effects\n",
+				pfn);
+		}
+	}
+
+	if (folio_test_hugetlb(folio) && !folio_test_anon(folio)) {
-			return;
+			return -EBUSY;
+
+	return folio_mapped(folio) ? -EBUSY : 0;
-	enum ttu_flags ttu = TTU_IGNORE_MLOCK | TTU_SYNC | TTU_HWPOISON;
-	struct address_space *mapping;
-	if (folio_test_swapcache(folio)) {
-		pr_err("%#lx: keeping poisoned page in swap cache\n", pfn);
-		ttu &= ~TTU_HWPOISON;
-	}
-
-	/*
-	 * Propagate the dirty bit from PTEs to struct page first, because we
-	 * need this to decide if we should kill or just drop the page.
-	 * XXX: the dirty test could be racy: set_page_dirty() may not always
-	 * be called inside page lock (it's recommended but not enforced).
-	 */
-	mapping = folio_mapping(folio);
-	if (!(flags & MF_MUST_KILL) && !folio_test_dirty(folio) && mapping &&
-	    mapping_can_writeback(mapping)) {
... (truncated)
```

### File: `mm/memory_hotplug.c`

**Changed lines:**
```diff
-				unmap_poisoned_folio(folio, TTU_IGNORE_MLOCK);
+				unmap_poisoned_folio(folio, pfn, false);
+
```

### File: `mm/memory_hotplug.c`

**Changed lines:**
```diff
-		/*
-		 * HWPoison pages have elevated reference counts so the migration would
-		 * fail on them. It also doesn't make any sense to migrate them in the
-		 * first place. Still try to unmap such a page in case it is still mapped
-		 * (keep the unmap as the catch all safety net).
-		 */
+		if (!folio_try_get(folio))
+			continue;
+
+		if (unlikely(page_folio(page) != folio))
+			goto put_folio;
+
-			continue;
-		}
-
-		if (!folio_try_get(folio))
-			continue;
-
-		if (unlikely(page_folio(page) != folio))
+		}
```

### File: `mm/memory_hotplug.c`

**Changed lines:**
```diff
-			if (folio_mapped(folio))
+			if (folio_mapped(folio)) {
+				folio_lock(folio);
+				folio_unlock(folio);
+			}
```

### File: `lib/Kconfig.debug`

**Changed lines:**
```diff
-	  Documentation/dev-tools/fault-injection/fault-injection.rst
+	  Documentation/fault-injection/fault-injection.rst
```

### File: `mm/kmsan/hooks.c`

**Changed lines:**
```diff
+EXPORT_SYMBOL_GPL(kmsan_handle_dma);
```

### File: `mm/swapfile.c`

**Changed lines:**
```diff
+	if (WARN_ON_ONCE(!si)) {
+		pr_err("%s%08lx\n", Bad_file, entry.val);
+		return -EINVAL;
+	}
```

### File: `include/linux/hugetlb.h`

**Changed lines:**
```diff
+void wait_for_freed_hugetlb_folios(void);
+static inline void wait_for_freed_hugetlb_folios(void)
+{
+}
+
```

### File: `mm/hugetlb.c`

**Changed lines:**
```diff
+void wait_for_freed_hugetlb_folios(void)
+{
+	if (llist_empty(&hpage_freelist))
+		return;
+
+	flush_work(&free_hpage_work);
+}
+
```

### File: `mm/page_isolation.c`

**Changed lines:**
```diff
+	/*
+	 * Due to the deferred freeing of hugetlb folios, the hugepage folios may
+	 * not immediately release to the buddy system. This can cause PageBuddy()
+	 * to fail in __test_page_isolated_in_pageblock(). To ensure that the
+	 * hugetlb folios are properly released back to the buddy system, we
+	 * invoke the wait_for_freed_hugetlb_folios() function to wait for the
+	 * release to complete.
+	 */
+	wait_for_freed_hugetlb_folios();
+
```

### File: `mm/vma.c`

**Changed lines:**
```diff
+	unsigned long start = vmg->start;
+	unsigned long end = vmg->end;
+	if (vmg_nomem(vmg))
+		return ERR_PTR(-ENOMEM);
-	if (vma->vm_start < vmg->start) {
-		int err = split_vma(vmg->vmi, vma, vmg->start, 1);
+	if (vma->vm_start < start) {
+		int err = split_vma(vmg->vmi, vma, start, 1);
-	if (vma->vm_end > vmg->end) {
-		int err = split_vma(vmg->vmi, vma, vmg->end, 0);
+	if (vma->vm_end > end) {
+		int err = split_vma(vmg->vmi, vma, end, 0);
```

### File: `mm/swapfile.c`

**Changed lines:**
```diff
+		/* in case no swap cache is reclaimed */
+		if (ci->flags == CLUSTER_FLAG_NONE)
+			relocate_cluster(si, ci);
+
```

### File: `mm/swapfile.c`

**Changed lines:**
```diff
-		offset += SWAPFILE_CLUSTER;
```

### File: `mm/swapfile.c`

**Changed lines:**
```diff
-		free_cluster(si, ci);
+		if (ci->flags != CLUSTER_FLAG_FREE)
+			free_cluster(si, ci);
```

### File: `fs/nfs/file.c`

**Changed lines:**
```diff
+#include <linux/compaction.h>
-		    current_is_kswapd())
+		    current_is_kswapd() || current_is_kcompactd())
```

### File: `include/linux/compaction.h`

**Changed lines:**
```diff
+static inline int current_is_kcompactd(void)
+{
+	return current->flags & PF_KCOMPACTD;
+}
+
```

### File: `include/linux/sched.h`

**Changed lines:**
```diff
-#define PF__HOLE__00010000	0x00010000
+#define PF_KCOMPACTD		0x00010000	/* I am kcompactd */
```

### File: `mm/compaction.c`

**Changed lines:**
```diff
+	current->flags |= PF_KCOMPACTD;
+	current->flags &= ~PF_KCOMPACTD;
+
```

### File: `include/linux/log2.h`

**Changed lines:**
```diff
-static inline __attribute__((const))
+static __always_inline __attribute__((const))
```

### File: `tools/testing/selftests/damon/damos_quota.py`

**Changed lines:**
```diff
+    nr_expected_quota_exceeds = 0
+        if wss == sz_quota:
+            nr_expected_quota_exceeds += 1
-    if nr_quota_exceeds < len(wss_collected):
-        print('quota is not always exceeded: %d > %d' %
-              (len(wss_collected), nr_quota_exceeds))
+    if nr_quota_exceeds < nr_expected_quota_exceeds:
+        print('quota is exceeded less than expected: %d < %d' %
+              (nr_quota_exceeds, nr_expected_quota_exceeds))
```

### File: `tools/testing/selftests/damon/damon_nr_regions.py`

**Changed lines:**
```diff
+    attrs.update_us = 100000
```

### File: `tools/testing/selftests/damon/damon_nr_regions.py`

**Changed lines:**
```diff
+    collected_nr_regions.sort()
- If the PTE entry is present, move_present_pte() handles folio
- If the PTE entry is a swap entry, move_swap_pte() simply copies
```

### File: `mm/userfaultfd.c`

**Changed lines:**
```diff
+#include "swap.h"
-static int move_swap_pte(struct mm_struct *mm,
+static int move_swap_pte(struct mm_struct *mm, struct vm_area_struct *dst_vma,
-			 spinlock_t *dst_ptl, spinlock_t *src_ptl)
+			 spinlock_t *dst_ptl, spinlock_t *src_ptl,
+			 struct folio *src_folio)
-	if (!pte_swp_exclusive(orig_src_pte))
-		return -EBUSY;
-
+	/*
+	 * The src_folio resides in the swapcache, requiring an update to its
+	 * index and mapping to align with the dst_vma, where a swap-in may
+	 * occur and hit the swapcache after moving the PTE.
+	 */
+	if (src_folio) {
+		folio_move_anon_rmap(src_folio, dst_vma);
+		src_folio->index = linear_page_index(dst_vma, dst_addr);
+	}
+
+	struct swap_info_struct *si = NULL;
+		struct folio *folio = NULL;
+
-		err = move_swap_pte(mm, dst_addr, src_addr, dst_pte, src_pte,
-				    orig_dst_pte, orig_src_pte, dst_pmd,
-				    dst_pmdval, dst_ptl, src_ptl);
+		if (!pte_swp_exclusive(orig_src_pte)) {
+			err = -EBUSY;
+			goto out;
+		}
+
+		si = get_swap_device(entry);
+		if (unlikely(!si)) {
+			err = -EAGAIN;
+			goto out;
+		}
+		/*
+		 * Verify the existence of the swapcache. If present, the folio's
+		 * index and mapping must be updated even when the PTE is a swap
+		 * entry. The anon_vma lock is not taken during this process since
+		 * the folio has already been unmapped, and the swap entry is
+		 * exclusive, preventing rmap walks.
+		 *
+		 * For large folios, return -EBUSY immediately, as split_folio()
+		 * also returns -EBUSY when attempting to split unmapped large
+		 * folios in the swapcache. This issue needs to be resolved
+		 * separately to allow proper handling.
+		 */
+		if (!src_folio)
+			folio = filemap_get_folio(swap_address_space(entry),
+					swap_cache_index(entry));
... (truncated)
```

### File: `mm/shmem.c`

**Changed lines:**
```diff
-	int error, nr_pages;
+	int error, nr_pages, order, split_order;
+	order = xa_get_order(&mapping->i_pages, index);
-		int order = xa_get_order(&mapping->i_pages, index);
-		int split_order;
+	} else if (order != folio_order(folio)) {
+		/*
+		 * Swap readahead may swap in order 0 folios into swapcache
+		 * asynchronously, while the shmem mapping can still stores
+		 * large swap entries. In such cases, we should split the
+		 * large swap entry to prevent possible data corruption.
+		 */
+		split_order = shmem_split_large_entry(inode, index, swap, gfp);
+		if (split_order < 0) {
+			error = split_order;
+			goto failed;
+		}
+
+		/*
+		 * If the large swap entry has already been split, it is
+		 * necessary to recalculate the new swap entry based on
+		 * the old order alignment.
+		 */
+		if (split_order > 0) {
+			pgoff_t offset = index - round_down(index, 1 << split_order);
+
+			swap = swp_entry(swp_type(swap), swp_offset(swap) + offset);
+		}
-	    !shmem_confirm_swap(mapping, index, swap)) {
+	    !shmem_confirm_swap(mapping, index, swap) ||
+	    xa_get_order(&mapping->i_pages, index) != folio_order(folio)) {
```

### File: `mm/zswap.c`

**Changed lines:**
```diff
-atomic_long_t zswap_stored_pages = ATOMIC_INIT(0);
+atomic_long_t zswap_stored_pages = ATOMIC_LONG_INIT(0);
```

### File: `mm/userfaultfd.c`

**Changed lines:**
```diff
+			bool locked;
+			locked = folio_trylock(folio);
+			/*
+			 * We avoid waiting for folio lock with a raised
+			 * refcount for large folios because extra refcounts
+			 * will result in split_folio() failing later and
+			 * retrying.  If multiple tasks are trying to move a
+			 * large folio we can end up livelocking.
+			 */
+			if (!locked && folio_test_large(folio)) {
+				spin_unlock(src_ptl);
+				err = -EAGAIN;
+				goto out;
+			}
+
-			if (!folio_trylock(src_folio)) {
+			if (!locked) {
```

### File: `mm/userfaultfd.c`

**Changed lines:**
```diff
-				pte_unmap(&orig_src_pte);
-				pte_unmap(&orig_dst_pte);
+				pte_unmap(src_pte);
+				pte_unmap(dst_pte);
-			pte_unmap(&orig_src_pte);
-			pte_unmap(&orig_dst_pte);
+			pte_unmap(src_pte);
+			pte_unmap(dst_pte);
-				pte_unmap(&orig_src_pte);
-				pte_unmap(&orig_dst_pte);
+				pte_unmap(src_pte);
+				pte_unmap(dst_pte);
-				pte_unmap(&orig_src_pte);
-				pte_unmap(&orig_dst_pte);
+				pte_unmap(src_pte);
+				pte_unmap(dst_pte);
-				pte_unmap(&orig_src_pte);
-				pte_unmap(&orig_dst_pte);
+				pte_unmap(src_pte);
+				pte_unmap(dst_pte);
```

### File: `mm/shmem.c`

**Changed lines:**
```diff
-	if (WARN_ON_ONCE((info->flags & VM_LOCKED) || sbinfo->noswap))
+	if ((info->flags & VM_LOCKED) || sbinfo->noswap)
```

### File: `mm/memory.c`

**Changed lines:**
```diff
-		if (WARN_ON_ONCE(pgd_leaf(*pgd)))
-			return -EINVAL;
+		if (WARN_ON_ONCE(pgd_leaf(*pgd))) {
+			err = -EINVAL;
+			break;
+		}
```

### File: `mm/vmalloc.c`

**Changed lines:**
```diff
-			return err;
+			break;
-	return 0;
+	return err;
```

### File: `mm/memory.c`

**Changed lines:**
```diff
-	unsigned long addr = vmf->address;
+	unsigned long addr;
+	bool needs_fallback = false;
+
+fallback:
+	addr = vmf->address;
-	if (!vma_is_anon_shmem(vma) || unlikely(userfaultfd_armed(vma))) {
+	if (!vma_is_anon_shmem(vma) || unlikely(userfaultfd_armed(vma)) ||
+	    unlikely(needs_fallback)) {
-		update_mmu_tlb_range(vma, addr, vmf->pte, nr_pages);
-		ret = VM_FAULT_NOPAGE;
-		goto unlock;
+		needs_fallback = true;
+		pte_unmap_unlock(vmf->pte, vmf->ptl);
+		goto fallback;
->lowmem_reserve[] for empty zone") removes the protection of lower zones
```

### File: `mm/page_alloc.c`

**Changed lines:**
```diff
-				bool empty = !zone_managed_pages(upper_zone);
-				if (clear || empty)
+				if (clear)
```

### File: `.mailmap`

**Changed lines:**
```diff
+Sumit Garg <sumit.garg@kernel.org> <sumit.garg@linaro.org>
```

### File: `MAINTAINERS`

**Changed lines:**
```diff
-M:	Sumit Garg <sumit.garg@linaro.org>
+M:	Sumit Garg <sumit.garg@kernel.org>
-M:	Sumit Garg <sumit.garg@linaro.org>
+M:	Sumit Garg <sumit.garg@kernel.org>
-R:	Sumit Garg <sumit.garg@linaro.org>
+R:	Sumit Garg <sumit.garg@kernel.org>
```

### File: `drivers/rapidio/devices/rio_mport_cdev.c`

**Changed lines:**
```diff
-			kfree(net);
+			put_device(&net->dev);
+			mport->net = NULL;
```

### File: `drivers/rapidio/rio-scan.c`

**Changed lines:**
```diff
-		rio_add_net(net);
+		if (rio_add_net(net)) {
+			put_device(&net->dev);
+			net = NULL;
+		}
```

### File: `mm/page_alloc.c`

**Changed lines:**
```diff
+	compact_result = COMPACT_SKIPPED;
```
