# Patch Context: SYZBOT-9116ecc1978ca3a1

## Section 1
- **Source**: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/commit/?id=07c4b9e9f71aa4bc74009f710fc5a745e10981bf

### Commit Message
```
[PATCH 01/24] scsi: qla2xxx: Correctly retrieve and interpret active
 flash region

ISP27XX/28XX supports multiple flash regions. This patch fixes issue where
active flash region was not interpreted correctly during secure flash
update process.

[mkp: typo]

Fixes: 5fa8774c7f38c ("scsi: qla2xxx: Add 28xx flash primary/secondary status/image mechanism")
Cc: stable@vger.kernel.org
Link: https://lore.kernel.org/r/20191203223657.22109-2-hmadhani@marvell.com
Signed-off-by: Michael Hernandez <mhernandez@marvell.com>
Signed-off-by: Himanshu Madhani <hmadhani@marvell.com>
Signed-off-by: Martin K. Petersen <martin.petersen@oracle.com>
---
 drivers/scsi/qla2xxx/qla_attr.c | 1 +
 drivers/scsi/qla2xxx/qla_bsg.c  | 2 +-
 drivers/scsi/qla2xxx/qla_sup.c  | 6 +++---
 3 files changed, 5 insertions(+), 4 deletions(-)
```

### File: `drivers/scsi/qla2xxx/qla_attr.c`

**Changed lines:**
```diff
+		qla28xx_get_aux_images(vha, &active_regions);
```

### File: `drivers/scsi/qla2xxx/qla_bsg.c`

**Changed lines:**
```diff
-	qla28xx_get_aux_images(vha, &active_regions);
+	qla27xx_get_active_image(vha, &active_regions);
```

### File: `drivers/scsi/qla2xxx/qla_sup.c`

**Changed lines:**
```diff
-			if (IS_QLA27XX(ha) && !IS_QLA28XX(ha))
+			if (IS_QLA27XX(ha) || IS_QLA28XX(ha))
-			if (IS_QLA27XX(ha) && !IS_QLA28XX(ha))
+			if (IS_QLA27XX(ha) || IS_QLA28XX(ha))
-			if (IS_QLA27XX(ha) && !IS_QLA28XX(ha))
+			if (IS_QLA27XX(ha) || IS_QLA28XX(ha))
```

### File: `drivers/scsi/qla2xxx/qla_fw.h`

**Changed lines:**
```diff
+#define FLT_REG_MPI_PRI_28XX		0xD3
+#define FLT_REG_MPI_SEC_28XX		0xF0
+#define FLT_REG_PEP_PRI_28XX		0xD1
+#define FLT_REG_PEP_SEC_28XX		0xF1
```

### File: `drivers/scsi/qla2xxx/qla_sup.c`

**Changed lines:**
```diff
-		if (region.code == FLT_REG_FW ||
-		    region.code == FLT_REG_FW_SEC_27XX) {
+		switch (region.code) {
+		case FLT_REG_FW:
+		case FLT_REG_FW_SEC_27XX:
+		case FLT_REG_MPI_PRI_28XX:
+		case FLT_REG_MPI_SEC_28XX:
-		} else {
-			ql_log(ql_log_warn + ql_dbg_verbose, vha, 0xffff,
-			    "Secure region %x not supported\n",
+			break;
+
+		case FLT_REG_PEP_PRI_28XX:
+		case FLT_REG_PEP_SEC_28XX:
+			fw_array = dwptr;
+
+			/* 1st fw array */
+			risc_size = be32_to_cpu(fw_array[3]);
+			risc_attr = be32_to_cpu(fw_array[9]);
+
+			buf_size_without_sfub = risc_size;
+			fw_array += risc_size;
+			break;
+
+		default:
+			ql_log(ql_log_warn + ql_dbg_verbose, vha,
+			    0xffff, "Secure region %x not supported\n",
```

### File: `drivers/scsi/qla2xxx/qla_sup.c`

**Changed lines:**
```diff
-				sizeof(struct secure_flash_update_block));
+				sizeof(struct secure_flash_update_block) >> 2);
```

### File: `drivers/scsi/lpfc/lpfc_bsg.c`

**Changed lines:**
```diff
-	dd_data = kmalloc(sizeof(struct bsg_job_data), GFP_KERNEL);
-	if (!dd_data) {
-		rc = -ENOMEM;
-		goto job_error;
-	}
-
+
+		dd_data = kmalloc(sizeof(struct bsg_job_data), GFP_KERNEL);
+		if (!dd_data) {
+			rc = -ENOMEM;
+			goto job_error;
+		}
+
+	if (pmboxq)
+		mempool_free(pmboxq, phba->mbox_mem_pool);
```

### File: `drivers/scsi/qla2xxx/tcm_qla2xxx.c`

**Changed lines:**
```diff
+	if (!mcmd)
+		return;
```

### File: `drivers/scsi/qla2xxx/qla_def.h`

**Changed lines:**
```diff
+	unsigned int explicit_logout:1;
```

### File: `drivers/scsi/qla2xxx/qla_iocb.c`

**Changed lines:**
```diff
+	u16 control_flags = LCF_COMMAND_LOGO;
-	logio->control_flags =
-	    cpu_to_le16(LCF_COMMAND_LOGO|LCF_IMPL_LOGO);
-	if (!sp->fcport->keep_nport_handle)
-		logio->control_flags |= cpu_to_le16(LCF_FREE_NPORT);
+
+	if (sp->fcport->explicit_logout) {
+		control_flags |= LCF_EXPL_LOGO|LCF_FREE_NPORT;
+	} else {
+		control_flags |= LCF_IMPL_LOGO;
+
+		if (!sp->fcport->keep_nport_handle)
+			control_flags |= LCF_FREE_NPORT;
+	}
+
+	logio->control_flags = cpu_to_le16(control_flags);
```

### File: `drivers/scsi/qla2xxx/qla_target.c`

**Changed lines:**
```diff
+	sess->explicit_logout = 0;
```

### File: `drivers/scsi/qla2xxx/tcm_qla2xxx.c`

**Changed lines:**
```diff
+	sess->explicit_logout = 1;
```

### File: `drivers/scsi/qla2xxx/qla_init.c`

**Changed lines:**
```diff
+	INIT_WORK(&fcport->free_work, qlt_free_session_done);
```

### File: `drivers/scsi/qla2xxx/qla_target.c`

**Changed lines:**
```diff
-	INIT_WORK(&sess->free_work, qlt_free_session_done);
```

### File: `drivers/scsi/qla2xxx/qla_target.c`

**Changed lines:**
```diff
-	INIT_WORK(&sess->del_work, qla24xx_delete_sess_fn);
```

### File: `drivers/scsi/qla2xxx/qla_init.c`

**Changed lines:**
```diff
+	fcport->disc_state = DSC_LOGIN_PEND;
```

### File: `drivers/scsi/qla2xxx/qla_init.c`

**Changed lines:**
```diff
-	/* for pure Target Mode. Login will not be initiated */
-	if (vha->host->active_mode == MODE_TARGET)
+	/* Target won't initiate port login if fabric is present */
+	if (vha->host->active_mode == MODE_TARGET && !N2N_TOPO(vha->hw))
+	/* for pure Target Mode, PRLI will not be initiated */
+	if (vha->host->active_mode == MODE_TARGET)
+		return;
+
```

### File: `drivers/scsi/qla2xxx/qla_isr.c`

**Changed lines:**
```diff
-
-			qlt_async_event(mb[0], vha, mb);
-
-		qlt_async_event(mb[0], vha, mb);
```

### File: `drivers/scsi/qla2xxx/qla_iocb.c`

**Changed lines:**
```diff
-		    (uint8_t *)els_iocb, 0x70);
+		    (uint8_t *)els_iocb,
+		    sizeof(*els_iocb));
-	    (uint8_t *)elsio->u.els_plogi.els_plogi_pyld, 0x70);
+	    (uint8_t *)elsio->u.els_plogi.els_plogi_pyld,
+	    sizeof(*elsio->u.els_plogi.els_plogi_pyld));
```

### File: `drivers/scsi/qla2xxx/qla_init.c`

**Changed lines:**
```diff
-	} else if (ha->current_topology == ISP_CFG_N) {
-		clear_bit(RSCN_UPDATE, &flags);
-		if (qla_tgt_mode_enabled(vha)) {
-			/* allow the other side to start the login */
-			clear_bit(LOCAL_LOOP_UPDATE, &flags);
-			set_bit(RELOGIN_NEEDED, &vha->dpc_flags);
-		}
-	} else if (ha->current_topology == ISP_CFG_NL) {
+	} else if (ha->current_topology == ISP_CFG_NL ||
+		   ha->current_topology == ISP_CFG_N) {
```

### File: `drivers/scsi/qla2xxx/qla_target.c`

**Changed lines:**
```diff
+	case DSC_LOGIN_PEND:
```

### File: `drivers/scsi/qla2xxx/qla_init.c`

**Changed lines:**
```diff
-				set_bit(RELOGIN_NEEDED, &vha->dpc_flags);
```

### File: `drivers/scsi/qla2xxx/qla_mbx.c`

**Changed lines:**
```diff
+					ha->flags.n2n_ae = 0;
+					ha->flags.n2n_ae = 1;
-			ha->flags.n2n_ae = 1;
```

### File: `drivers/scsi/qla2xxx/qla_iocb.c`

**Changed lines:**
```diff
+	ql_dbg(ql_dbg_disc + ql_dbg_buffer, vha, 0x3075, "LOGO buffer:");
+	ql_dump_buffer(ql_dbg_disc + ql_dbg_buffer, vha, 0x010a,
+		       elsio->u.els_logo.els_logo_pyld,
+		       sizeof(*elsio->u.els_logo.els_logo_pyld));
+		ql_dbg(ql_dbg_io + ql_dbg_buffer, vha, 0x3076,
+		       "LOGO ELS IOCB:");
+		ql_dump_buffer(ql_log_info, vha, 0x010b,
+			       els_iocb,
+			       sizeof(*els_iocb));
```

### File: `drivers/scsi/ufs/ufs_bsg.c`

**Changed lines:**
```diff
-	dev_set_name(bsg_dev, "ufs-bsg");
+	dev_set_name(bsg_dev, "ufs-bsg%u", shost->host_no);
```

### File: `drivers/scsi/qla4xxx/ql4_os.c`

**Changed lines:**
```diff
-	qla4xxx_mem_free(ha);
```

### File: `drivers/scsi/ufs/cdns-pltfrm.c`

**Changed lines:**
```diff
+	/*
+	 * Disabling Autohibern8 feature in cadence UFS
+	 * to mask unexpected interrupt trigger.
+	 */
+	hba->ahit = 0;
+
```

### File: `drivers/scsi/libsas/sas_discover.c`

**Changed lines:**
```diff
-	} else {
+	} else if (port->oob_mode == SAS_OOB_MODE) {
+	} else {
+		/* If the oob mode is OOB_NOT_CONNECTED, the port is
+		 * disconnected due to race with PHY down. We cannot
+		 * continue to discover this port
+		 */
+		sas_put_device(dev);
+		pr_warn("Port %016llx is disconnected when discovering\n",
+			SAS_ADDR(port->attached_sas_addr));
+		return -ENODEV;
```

### File: `Documentation/scsi/smartpqi.txt`

**Changed lines:**
```diff
-  /sys/class/scsi_host/host*/version
+  /sys/class/scsi_host/host*/driver_version
```

### File: `drivers/scsi/libiscsi.c`

**Changed lines:**
```diff
-	spin_lock(&session->frwd_lock);
+	spin_lock_bh(&session->frwd_lock);
-	spin_unlock(&session->frwd_lock);
+	spin_unlock_bh(&session->frwd_lock);
```

### File: `drivers/scsi/scsi_transport_iscsi.c`

**Changed lines:**
```diff
+#define ISCSI_SEND_MAX_ALLOWED  10
+
+		int retries = ISCSI_SEND_MAX_ALLOWED;
+			if (err == -EAGAIN && --retries < 0) {
+				printk(KERN_WARNING "Send reply failed, error %d\n", err);
+				break;
+			}
```

## Section 2
- **Source**: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/commit/?id=f8d1653daec02315e06d30246cff4af72e76e54e

### Commit Message
```
[PATCH] vt: defer kfree() of vc_screenbuf in vc_do_resize()

syzbot is reporting UAF bug in set_origin() from vc_do_resize() [1], for
vc_do_resize() calls kfree(vc->vc_screenbuf) before calling set_origin().

Unfortunately, in set_origin(), vc->vc_sw->con_set_origin() might access
vc->vc_pos when scroll is involved in order to manipulate cursor, but
vc->vc_pos refers already released vc->vc_screenbuf until vc->vc_pos gets
updated based on the result of vc->vc_sw->con_set_origin().

Preserving old buffer and tolerating outdated vc members until set_origin()
completes would be easier than preventing vc->vc_sw->con_set_origin() from
accessing outdated vc members.

[1] https://syzkaller.appspot.com/bug?id=6649da2081e2ebdc65c0642c214b27fe91099db3

Reported-by: syzbot <syzbot+9116ecc1978ca3a12f43@syzkaller.appspotmail.com>
Signed-off-by: Tetsuo Handa <penguin-kernel@I-love.SAKURA.ne.jp>
Cc: stable <stable@vger.kernel.org>
Link: https://lore.kernel.org/r/1596034621-4714-1-git-send-email-penguin-kernel@I-love.SAKURA.ne.jp
Signed-off-by: Greg Kroah-Hartman <gregkh@linuxfoundation.org>
---
 drivers/tty/vt/vt.c | 5 +++--
 1 file changed, 3 insertions(+), 2 deletions(-)
```

### File: `drivers/tty/vt/vt.c`

**Changed lines:**
```diff
-	unsigned short *newscreen;
+	unsigned short *oldscreen, *newscreen;
-	kfree(vc->vc_screenbuf);
+	oldscreen = vc->vc_screenbuf;
+	kfree(oldscreen);
```
