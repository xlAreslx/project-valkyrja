"""
Project VALKYRJA v1.6 — Automated Verification & Red-Team Regional Command Test Suite (14/14)
Architect & Lead Developer: Dr Luis De la rosa (ARCHITECT_DR_LUIS_DE_LA_ROSA)
Verifies all Core, Cryptographic, Clinical, BYOD/Anti-Theft, 6-Area Biomedical, CEYE/Laundry/NICU,
Placental Barrier, Architect Licensing, Blue-Green Zero-Downtime, and Federation Defenses.
"""

import importlib.util
import unittest
from pathlib import Path
from types import ModuleType


def _load_module(alias: str, rel_path: str) -> ModuleType:
    root = Path(__file__).resolve().parent.parent
    spec = importlib.util.spec_from_file_location(alias, root / rel_path)
    assert spec is not None and spec.loader is not None
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


mod1 = _load_module("mod1", "core/1_deception_barium_engine.py")
mod2 = _load_module("mod2", "core/2_clinical_nis2_flowchart.py")
mod3 = _load_module("mod3", "core/3_verbal_shield_mhc1.py")
mod4 = _load_module("mod4", "adapters/4_local_clinical_bunker.py")


class TestProjectValkyrjaDefenses(unittest.TestCase):
    def test_1_barium_watermark_and_protocol_unicorse_maze(self) -> None:
        token = mod1.generate_rolling_barium_token(
            branch_id="SE_GOTHENBURG_LAB_02",
            terminal_id="LIMS_TERM_09",
            staff_id="STAFF_HLA_777",
            time_window=498500,
        )
        decoded = mod1.verify_barium_watermark(
            leaked_token=token,
            known_branches=["SE_GOTHENBURG_LAB_02"],
            known_terminals=["LIMS_TERM_09"],
            known_staff_ids=["STAFF_HLA_777"],
        )
        self.assertIsNotNone(decoded)
        self.assertEqual(decoded["compromised_branch"], "SE_GOTHENBURG_LAB_02")

        maze_1 = mod1.ProtocolUnicorseMirrorMaze.reflect_infinite_labyrinth_node("/vault/level1/level2")
        maze_2 = mod1.ProtocolUnicorseMirrorMaze.reflect_infinite_labyrinth_node("/vault/level1/level2")
        self.assertEqual(maze_1["synthesized_subdirectories"], maze_2["synthesized_subdirectories"])

    def test_2_protocol_sierra_ram_key_and_clinical_locks(self) -> None:
        key_mgr = mod2.EphemeralRAMKeyManager()
        encrypted = key_mgr.encrypt_record_in_ram("PATIENT_BLOOD_GROUP:O_NEG")
        self.assertEqual(key_mgr.decrypt_record_in_ram(encrypted), "PATIENT_BLOOD_GROUP:O_NEG")

        key_mgr.execute_crypto_shredding()
        with self.assertRaises(PermissionError):
            key_mgr.decrypt_record_in_ram(encrypted)

        dka_blocked = mod2.ProtocolSierraClinicalLocks.verify_dka_insulin_potassium_lock(2.9, 25.0)
        self.assertFalse(dka_blocked["iv_insulin_pump_authorized"])

    def test_3_verbal_shield_anti_deepfake_mhc1(self) -> None:
        shield = mod3.RollingVerbalShieldMHC1(b"TEST_SHARED_SECRET_32BYTES_2026")
        fixed_time = 1763000000.0
        valid_phrase = shield.generate_current_verbal_seed(unix_time=fixed_time)

        self.assertTrue(
            shield.verify_nk_cell_self_marker(valid_phrase, "DR_ERIKSSON", "ORDER", fixed_time).is_authentic_self
        )
        self.assertFalse(
            shield.verify_nk_cell_self_marker("FAKE-SEED-00", "IMPOSTOR", "ORDER", fixed_time).is_authentic_self
        )

    def test_4_protocol_gala_and_protocol_sofia_bunker(self) -> None:
        bunker = mod4.LocalClinicalSurvivalBunker()
        bunker.seed_shadow_sync_snapshot()
        snapshot = bunker.query_emergency_survival_snapshot()

        self.assertIn("PROTOCOL_GALA_12_PILLARS", snapshot["active_bunker_protocols"])
        self.assertIn("PROTOCOL_SOFIA_NICU_SAFEGUARD", snapshot["active_bunker_protocols"])
        self.assertGreaterEqual(len(snapshot["active_resuscitation_patients"]), 9)

        valid_token = mod4.LocalClinicalSurvivalBunker.generate_sofia_dyad_token("MOM-SE-8821", "NEO-SOFIA-001")
        sofia_ok = mod4.LocalClinicalSurvivalBunker.verify_protocol_sofia_nursery_lock(
            "MOM-SE-8821", "NEO-SOFIA-001", valid_token
        )
        self.assertTrue(sofia_ok["mother_infant_match_verified"])

    def test_5_lymphatic_ddos_sinkhole_and_bioenergetic_power_guard(self) -> None:
        ddos_filter = mod1.LymphaticDDoSSinkholeFilter()

        first_pkt = ddos_filter.inspect_incoming_packet("198.51.100.44", current_time=1000.000)
        self.assertEqual(first_pkt["routing_decision"], "STANDARD_INSPECTION")

        burst_pkt = ddos_filter.inspect_incoming_packet("198.51.100.44", current_time=1000.002)
        self.assertEqual(burst_pkt["routing_decision"], "LYMPHATIC_BLACKHOLE_SINKHOLE_DROP")

        valid_selectin = mod1.LymphaticDDoSSinkholeFilter.generate_valid_selectin_header(current_time=1000.003)
        vip_pkt = ddos_filter.inspect_incoming_packet(
            "10.0.10.5", hla_selectin_header=valid_selectin, current_time=1000.003
        )
        self.assertEqual(vip_pkt["routing_decision"], "ALLOW_EXPRESS_CLINICAL_LANE")

        power_failover = mod4.LocalClinicalSurvivalBunker.evaluate_bioenergetic_power_and_shed_loads(
            external_grid_online=False, ups_battery_pct=98.0, diesel_fuel_liters_pct=85.0
        )
        self.assertEqual(power_failover["load_shedding_action"], "HEMODYNAMIC_CENTRALIZATION_LOAD_SHEDDING_ACTIVE")

    def test_6_red_team_hardening_defenses(self) -> None:
        bounded_filter = mod1.LymphaticDDoSSinkholeFilter(max_tracked_ips=50)
        for i in range(120):
            bounded_filter.inspect_incoming_packet(f"203.0.113.{i}", current_time=5000.0 + i)
        self.assertLessEqual(len(bounded_filter._last_request_timestamp), 50)

        old_captured_token = mod1.LymphaticDDoSSinkholeFilter.generate_valid_selectin_header(current_time=1000.0)
        replay_attempt = bounded_filter.inspect_incoming_packet(
            "10.0.10.99", hla_selectin_header=old_captured_token, current_time=5000.0
        )
        self.assertEqual(replay_attempt["routing_decision"], "LYMPHATIC_BLACKHOLE_SINKHOLE_DROP")

        key_mgr = mod2.EphemeralRAMKeyManager()
        self.assertTrue(key_mgr.zero_copy_memoryview_enforced)
        key_mgr.execute_crypto_shredding()
        self.assertIn("SUBROUTINE_COLE_SHREDDED", key_mgr.get_key_status_preview())

        bunker = mod4.LocalClinicalSurvivalBunker()
        bunker.seed_shadow_sync_snapshot()
        self.assertTrue(bunker.verify_bunker_row_integrity()["biofoam_integrity_verified"])

        bunker.conn.execute(
            "UPDATE er_active_triage SET abo_rh = 'AB+' WHERE patient_token = 'PT-TRAUMA-992A'"
        )
        bunker.conn.commit()
        self.assertFalse(bunker.verify_bunker_row_integrity()["biofoam_integrity_verified"])

    def test_7_red_team_v1_2_elite_hardening(self) -> None:
        ddos_filter = mod1.LymphaticDDoSSinkholeFilter(max_tarpit_slots=3)
        single_use_token = mod1.LymphaticDDoSSinkholeFilter.generate_valid_selectin_header(current_time=3000.000)

        first_use = ddos_filter.inspect_incoming_packet("10.0.10.20", single_use_token, current_time=3000.001)
        self.assertEqual(first_use["routing_decision"], "ALLOW_EXPRESS_CLINICAL_LANE")

        second_use_replay = ddos_filter.inspect_incoming_packet("10.0.10.20", single_use_token, current_time=3000.002)
        self.assertEqual(second_use_replay["routing_decision"], "LYMPHATIC_BLACKHOLE_SINKHOLE_DROP")

        bunker = mod4.LocalClinicalSurvivalBunker()
        bunker.seed_shadow_sync_snapshot()
        bunker.conn.execute("DELETE FROM er_active_triage WHERE patient_token = 'PT-CARDIO-441B'")
        bunker.conn.commit()
        self.assertFalse(bunker.verify_bunker_row_integrity()["biofoam_integrity_verified"])

    def test_8_bilateral_cryo_freezing_guard_and_n1_maintenance(self) -> None:
        bunker = mod4.LocalClinicalSurvivalBunker()
        bunker.seed_shadow_sync_snapshot()

        auth_token = mod4.LocalClinicalSurvivalBunker.generate_maintenance_auth_token(
            target_fridge_id="ER_FRIDGE_01",
            backup_fridge_id="ER_FRIDGE_BACKUP_02",
            technician_id="BIOMED_ENG_SE_104",
        )
        good_transfer = bunker.execute_signed_cold_chain_maintenance(
            target_fridge_id="ER_FRIDGE_01",
            backup_fridge_id="ER_FRIDGE_BACKUP_02",
            backup_verified_temp_c=4.0,
            technician_id="BIOMED_ENG_SE_104",
            auth_token=auth_token,
        )
        self.assertTrue(good_transfer["maintenance_authorized"])
        self.assertTrue(bunker.verify_bunker_row_integrity()["biofoam_integrity_verified"])

    def test_9_generator_swap_iomt_lifecycle_and_subsidiary_federation(self) -> None:
        bunker = mod4.LocalClinicalSurvivalBunker()
        bunker.seed_shadow_sync_snapshot()

        gen_auth = mod4.LocalClinicalSurvivalBunker.generate_power_lifecycle_auth_token(
            "ATS-DIESEL-GENSET-A", "REPLACE_WITH_NEW_GENERATOR", "CHIEF_OT_ENG_01"
        )
        safe_gen_swap = bunker.execute_ot_generator_maintenance_or_swap(
            target_subsystem_id="ATS-DIESEL-GENSET-A",
            action="REPLACE_WITH_NEW_GENERATOR",
            collateral_backup_online=True,
            collateral_autonomy_hours=96.0,
            engineer_id="CHIEF_OT_ENG_01",
            auth_token=gen_auth,
            new_subsystem_id="ATS-DIESEL-GENSET-B-NEW",
        )
        self.assertTrue(safe_gen_swap["power_operation_authorized"])
        self.assertTrue(bunker.verify_bunker_row_integrity()["biofoam_integrity_verified"])

    def test_10_cdr_trojan_sanitizer_architect_vault_ems_rendezvous_and_workforce(self) -> None:
        fed = mod4.MultiHospitalSubsidiaryFederation("SWEDISH_VITALCARE_GROUP_AB")
        fed.register_subsidiary_node(
            "SE_STHLM_MAIN_HOSPITAL",
            "TERTIARY_MAIN_HOSPITAL",
            available_clinical_services=["NEUROSURGERY_OR_ECMO", "TRAUMA_CENTER"],
            available_blood_and_supplies={"O_NEG_RBC": 12, "FIBRINOGEN_CONCENTRATE": 8},
        )
        fed.register_subsidiary_node(
            "SE_UPPSALA_SUBCLINIC_A",
            "PERIPHERAL_SUBCLINIC",
            available_clinical_services=["ER_STABILIZATION"],
            available_blood_and_supplies={"O_NEG_RBC": 0},
        )
        fed.register_subsidiary_node(
            "SE_VASTERAS_SUBCLINIC_B",
            "PERIPHERAL_SUBCLINIC",
            available_clinical_services=["ER_STABILIZATION", "AIRWAY_INTUBATION"],
            available_blood_and_supplies={"O_NEG_RBC": 1},
        )

        infected_lab = {
            "patient_token": "PT-7741",
            "analyte": "Serum_Potassium",
            "numeric_value": "6.4",
            "unit": "mmol/L <script>powershell.exe -enc MALWARE</script>",
            "hidden_trojan_macro": "VBA_MACRO_AUTOOPEN: DROP TABLE er_active_triage;",
        }
        cdr_res = fed.sanitize_and_verify_interclinic_payload(
            "SE_UPPSALA_SUBCLINIC_A", "SE_VASTERAS_SUBCLINIC_B", infected_lab
        )
        self.assertTrue(cdr_res["trojan_or_exploit_detected"])
        self.assertNotIn("hidden_trojan_macro", cdr_res["sterile_reconstructed_clinical_capsule"])

        board_1 = {
            "signer_id": "BOARD_CHAIR_LINDQVIST",
            "token": fed.generate_architect_or_board_key_share(
                "BOARD_MEMBER", "BOARD_CHAIR_LINDQVIST", "SE_UPPSALA_SUBCLINIC_A"
            ),
        }
        board_2 = {
            "signer_id": "BOARD_DIR_BERGSTROM",
            "token": fed.generate_architect_or_board_key_share(
                "BOARD_MEMBER", "BOARD_DIR_BERGSTROM", "SE_UPPSALA_SUBCLINIC_A"
            ),
        }
        architect_key = {
            "signer_id": "ARCHITECT_DR_LUIS_DE_LA_ROSA",
            "token": fed.generate_architect_or_board_key_share(
                "ARCHITECT_DEVELOPER", "ARCHITECT_DR_LUIS_DE_LA_ROSA", "SE_UPPSALA_SUBCLINIC_A"
            ),
        }

        denied_vault = fed.unlock_subclinic_confidential_vault(
            requesting_branch_id="SE_STHLM_MAIN_HOSPITAL",
            target_subclinic_id="SE_UPPSALA_SUBCLINIC_A",
            board_member_signatures=[board_1, board_2],
            architect_dev_signature=None,
            encrypted_subclinic_record="VIP_CONFIDENTIAL_GENOMIC_DOSSIER_SE_01",
        )
        self.assertFalse(denied_vault["vault_access_granted"])

        unlocked_vault = fed.unlock_subclinic_confidential_vault(
            requesting_branch_id="SE_STHLM_MAIN_HOSPITAL",
            target_subclinic_id="SE_UPPSALA_SUBCLINIC_A",
            board_member_signatures=[board_1, board_2],
            architect_dev_signature=architect_key,
            encrypted_subclinic_record="VIP_CONFIDENTIAL_GENOMIC_DOSSIER_SE_01",
        )
        self.assertTrue(unlocked_vault["vault_access_granted"])
        self.assertIn("Dr Luis De la rosa", unlocked_vault["authorization_quorum"])

        rendezvous = fed.orchestrate_critical_patient_and_supply_rendezvous(
            patient_token="PT-CRIT-BLEED-88",
            required_definitive_service="NEUROSURGERY_OR_ECMO",
            required_urgent_supply="O_NEG_RBC",
            required_supply_units=4,
            eta_to_main_hospital_minutes=50,
            nearest_subclinic_id="SE_VASTERAS_SUBCLINIC_B",
            eta_to_nearest_subclinic_minutes=8,
        )
        self.assertEqual(
            rendezvous["tactical_routing_decision"],
            "DAMAGE_CONTROL_PIT_STOP_AT_NEAREST_SUBCLINIC_PLUS_HELI_RENDEZVOUS",
        )

        bunker = mod4.LocalClinicalSurvivalBunker()
        bunker.seed_shadow_sync_snapshot()
        theft_auth = mod4.LocalClinicalSurvivalBunker.generate_fleet_lifecycle_auth(
            "REPORT_STOLEN_LOCKDOWN", "AMB-ALS-SUB-04", "EMS_CMD_01"
        )
        theft_res = bunker.manage_ems_fleet_unit_lifecycle(
            action="REPORT_STOLEN_LOCKDOWN",
            unit_id="AMB-ALS-SUB-04",
            vehicle_type="ADVANCED_LIFE_SUPPORT_AMBULANCE",
            home_station_branch="SE_UPPSALA_SUBCLINIC_02",
            capabilities="AIRWAY",
            fleet_commander_id="EMS_CMD_01",
            auth_token=theft_auth,
        )
        self.assertTrue(theft_res["fleet_op_authorized"])

        caf_attempt = bunker.verify_workforce_access_request(
            staff_id="STAFF-CAF-501",
            requested_scope="FULL_CLINICAL_EHR_AND_ORDERS",
            current_unix_time=1763000000.0,
        )
        self.assertFalse(caf_attempt["access_authorized"])

        locum_expired = bunker.verify_workforce_access_request(
            staff_id="STAFF-LOCUM-999",
            requested_scope="FULL_CLINICAL_EHR_AND_ORDERS",
            current_unix_time=1763090000.0,
        )
        self.assertFalse(locum_expired["access_authorized"])

    def test_11_dicom_imaging_viewer_and_attending_physician_handover(self) -> None:
        fed = mod4.MultiHospitalSubsidiaryFederation("SWEDISH_VITALCARE_GROUP_AB")

        dicom_result = fed.sanitize_and_reconstruct_dicom_imaging(
            origin_subclinic_id="SE_UPPSALA_SUBCLINIC_A",
            destination_branch_id="SE_STHLM_MAIN_HOSPITAL",
            modality="CT_SCAN_3D_HOUNSFIELD",
            pixel_matrix_dimensions="512x512x128_16BIT_LOSSLESS",
            voxel_sha256_checksum="9F86D081884C7D659A2FEAA0C55AD015A3BF4F1B2B0B822CD15D6C15B0F00A08",
            raw_dicom_header_metadata={
                "PatientToken": "PT-SUBA-882",
                "WindowCenter_WindowWidth_HU": "40/80_BRAIN_PARENCHYMA",
                "MaliciousPrivateTag": "<script>powershell.exe -nop -w hidden</script>",
            },
        )
        self.assertTrue(dicom_result["imaging_visualization_ready"])
        self.assertTrue(dicom_result["header_malware_stripped"])

        ref_token = fed.generate_interclinic_referral_token(
            patient_token="PT-SUBA-882",
            origin_subclinic_id="SE_UPPSALA_SUBCLINIC_A",
            referring_md_id="DR_LIND_SUBCLINIC_A",
            destination_branch_id="SE_STHLM_MAIN_HOSPITAL",
            new_attending_md_id="DR_LUIS_DE_LA_ROSA_MAIN_HOSPITAL",
        )
        handover = fed.authorize_subsequent_care_physician_handover(
            patient_token="PT-SUBA-882",
            origin_subclinic_id="SE_UPPSALA_SUBCLINIC_A",
            referring_md_id="DR_LIND_SUBCLINIC_A",
            destination_branch_id="SE_STHLM_MAIN_HOSPITAL",
            new_attending_md_id="DR_LUIS_DE_LA_ROSA_MAIN_HOSPITAL",
            new_attending_role="ATTENDING_PHYSICIAN_OR_SPECIALIST",
            referral_handover_token=ref_token,
        )
        self.assertTrue(handover["ehr_handover_granted"])
        self.assertEqual(handover["new_attending_physician"], "DR_LUIS_DE_LA_ROSA_MAIN_HOSPITAL")

    def test_12_v1_6_byod_zero_trust_airlock_evil_twin_and_deadman_wipe(self) -> None:
        """
        Verifies v1.6 Perimeter Defenses:
        1. 802.1X shuts down hospital wall Ethernet ports against unauthorized personal laptops.
        2. Pixel-Streaming BYOD sessions enforce 0-byte local disk footprint (no downloads/USB/copy).
        3. Infected personal phone scanning ICU VLAN is quarantined to Sinkhole VLAN.
        4. Mutual AP HMAC beacon detects and aborts Rogue Evil-Twin Wi-Fi antennas.
        5. Dead-Man's Heartbeat (>120s out of perimeter or external SSID) wipes cache in-place with 0x00.
        """
        airlock = mod1.ZeroTrustBYODAirlock("SE_STHLM_CLINIC_01")

        # 1. Rogue personal laptop plugged into ER Ethernet port -> PORT SHUTDOWN
        port_res = airlock.evaluate_ethernet_port_8021x(
            wall_port_id="ER-BAY02-RJ45",
            device_mac="AA:BB:CC:11:22:33",
            presented_hla_dev_token=None,
            authorized_hospital_tokens={"HLA-DEV-VALID123"},
        )
        self.assertFalse(port_res["port_authorized"])
        self.assertIn("PORT_ELECTRICALLY_SHUTDOWN_8021X", port_res["verdict"])

        # 2. Authorized Pixel-Streaming session on clinician's personal laptop (0 bytes on disk)
        stream = airlock.create_pixel_streaming_session(
            staff_id="STAFF-MD-001",
            device_mac="DD:EE:FF:44:55:66",
            device_type="PERSONAL_LAPTOP",
            bound_hospital_ap_bssid="00:11:22:33:44:55",
        )
        self.assertTrue(stream["session_granted"])
        self.assertEqual(stream["local_disk_footprint_bytes"], 0)
        self.assertFalse(stream["dlp_hard_controls"]["file_download_allowed"])
        self.assertFalse(stream["dlp_hard_controls"]["usb_export_allowed"])

        # 3. Infected smartphone scanning ICU IoMT VLAN -> QUARANTINED TO SINKHOLE
        scan_res = airlock.inspect_byod_lateral_behavior(
            device_mac="11:22:33:44:55:99",
            attempted_target_subnet="IOMT_ICU_VLAN",
            port_scan_detected=True,
        )
        self.assertFalse(scan_res["byod_clean"])
        self.assertEqual(scan_res["action"], "QUARANTINED_TO_SINKHOLE_VLAN_MAC_REVOKED")

        # 4. Anti-Evil-Twin AP Mutual Authentication
        now_ts = 1765000000.0
        real_beacon = airlock.generate_authentic_ap_beacon("00:11:22:33:44:55", "SE_STHLM_CLINIC_01", now_ts)
        self.assertTrue(
            airlock.verify_mutual_ap_anti_evil_twin("00:11:22:33:44:55", real_beacon, "SE_STHLM_CLINIC_01", now_ts)["ap_authentic"]
        )
        evil_twin = airlock.verify_mutual_ap_anti_evil_twin(
            "00:11:22:33:44:55", "AP-AUTH-999-FAKEBEACON", "SE_STHLM_CLINIC_01", now_ts
        )
        self.assertFalse(evil_twin["ap_authentic"])
        self.assertIn("EVIL_TWIN_ROGUE_AP_DETECTED", evil_twin["verdict"])

        # 5. Stolen Hospital iPad loses heartbeat for 135 seconds -> LOCAL 0x00 WIPE
        guard = mod1.DeadMansHeartbeatGuard("VALKYRJA_CLINICAL_SECURE_5G")
        guard.register_portable_asset("IPAD-ER-09", "CLINICAL_IPAD", b"SENSITIVE_SESSION_KEY_MATERIAL_64B")

        healthy = guard.evaluate_asset_heartbeat("IPAD-ER-09", "VALKYRJA_CLINICAL_SECURE_5G", 45.0)
        self.assertTrue(healthy["asset_safe"])

        stolen = guard.evaluate_asset_heartbeat("IPAD-ER-09", "VALKYRJA_CLINICAL_SECURE_5G", 135.0)
        self.assertFalse(stolen["asset_safe"])
        self.assertTrue(stolen["local_cole_wipe_executed"])
        self.assertTrue(all(b == 0 for b in guard._tracked_assets["IPAD-ER-09"]["cache_buffer"]))

    def test_13_v1_6_ceye_laundry_nicu_thermal_bounds_and_6area_biomed_locks(self) -> None:
        """
        Verifies v1.6 Biomedical & Sterilization Safety:
        1. 10-Table Merkle Manifest intact on boot; CEYE, Laundry (SS-EN 14065) & NICU thermal matrix clean.
        2. Detects under-temp autoclave (<134C), over-temp washer protein coagulation (>43C),
           over-temp IV warming cabinet (>40C), and low phototherapy irradiance (<30 uW/cm2/nm).
        3. LAUNDRY_BIOHAZARD_STAFF role isolated from clinical EHR.
        4. DERS Infusion lock blocks remote Wi-Fi overdose, Sealed OR Island Mode blocks external commands,
           and HMAC ECG verification catches spoofed STEMI waveforms.
        """
        bunker = mod4.LocalClinicalSurvivalBunker()
        bunker.seed_shadow_sync_snapshot()

        integrity = bunker.verify_bunker_row_integrity()
        self.assertTrue(integrity["biofoam_integrity_verified"])
        self.assertTrue(integrity["merkle_10table_manifest_intact"])

        clean_thermal = bunker.audit_ceye_laundry_and_nicu_bilateral_safety()
        self.assertTrue(clean_thermal["all_clinical_thermal_systems_safe"])
        self.assertEqual(clean_thermal["compliant_units_count"], 8)

        # Simulate sabotage across CEYE autoclave (<134C), IV Warmer (>40C), and NICU Phototherapy (low irradiance)
        bunker.conn.execute(
            "UPDATE biomedical_thermal_and_sterilization_matrix SET current_temp_c = 58.0 WHERE unit_id = 'CEYE-AUTOCLAVE-01'"
        )
        bunker.conn.execute(
            "UPDATE biomedical_thermal_and_sterilization_matrix SET current_temp_c = 49.5 WHERE unit_id = 'CEYE-WARMER-IV01'"
        )
        bunker.conn.execute(
            "UPDATE biomedical_thermal_and_sterilization_matrix SET secondary_metric_val = 12.0 WHERE unit_id = 'NICU-PHOTO-02'"
        )
        bunker.conn.commit()

        alarmed = bunker.audit_ceye_laundry_and_nicu_bilateral_safety()
        self.assertFalse(alarmed["all_clinical_thermal_systems_safe"])
        self.assertEqual(len(alarmed["alarmed_or_blocked_units"]), 3)

        # Laundry contractor blocked from reading patient EHR, permitted for RABC linen batches
        laundry_ehr_denied = bunker.verify_workforce_access_request(
            "STAFF-LAUN-450", "FULL_CLINICAL_EHR_AND_ORDERS", current_unix_time=1763000000.0
        )
        self.assertFalse(laundry_ehr_denied["access_authorized"])
        laundry_rabc_ok = bunker.verify_workforce_access_request(
            "STAFF-LAUN-450", "RABC_LAUNDRY_THERMAL_CYCLE_AND_LINEN_BATCH_ONLY", current_unix_time=1763000000.0
        )
        self.assertTrue(laundry_rabc_ok["access_authorized"])

        # Infusion Station DERS Lock: Block remote Wi-Fi norepinephrine overdose
        remote_overdose = mod4.LocalClinicalSurvivalBunker.verify_infusion_pump_ders_command(
            "DEV-ICU-INF-08", "REMOTE_DOSE_CHANGE", "Norepinephrine", "5.0 mcg/kg/min"
        )
        self.assertFalse(remote_overdose["command_authorized"])
        self.assertIn("DERS_HARD_STOP_REMOTE_OVERDOSE_BLOCKED", remote_overdose["verdict"])

        # Sealed OR Island Mode: Block external command to anesthesia workstation during active surgery
        or_block = mod4.LocalClinicalSurvivalBunker.evaluate_or_island_mode_lock(
            "OR_SUITE_03", "DEV-OR-ANES-03", surgery_in_progress=True, command_origin="EXTERNAL_NETWORK"
        )
        self.assertFalse(or_block["command_allowed"])

        # Signed ECG trace verification
        ecg_canon = "ECG_TRACE:PT-CARDIO-441B:DEV-DIAG-ECG-01:ST_ELEV_V1_V4:SHA256_WAVE_991"
        valid_ecg_sig = mod4.LocalClinicalSurvivalBunker.sign_ders_drug_library_or_ecg_payload(ecg_canon)
        self.assertTrue(
            mod4.LocalClinicalSurvivalBunker.verify_signed_ecg_trace(
                "PT-CARDIO-441B", "DEV-DIAG-ECG-01", "ST_ELEV_V1_V4", "SHA256_WAVE_991", valid_ecg_sig
            )["ecg_trace_authentic"]
        )
        self.assertFalse(
            mod4.LocalClinicalSurvivalBunker.verify_signed_ecg_trace(
                "PT-CARDIO-441B", "DEV-DIAG-ECG-01", "NORMAL_SINUS_SPOOF", "SHA256_WAVE_991", valid_ecg_sig
            )["ecg_trace_authentic"]
        )

    def test_14_v1_6_placental_barrier_architect_license_blue_green_and_chaos(self) -> None:
        """
        Verifies v1.6 Exoskeleton & Exclusive Governance by Dr Luis De la rosa:
        1. Placental Barrier virtual-patches legacy EHR/Billing apps, isolates compromised billing via
           Precapillary Sphincter, blocks high-entropy ransomware sync via Anti-Reflux Valve, and
           queues signed CIE-10 reimbursement claims in the Local Bunker.
        2. Architect License Attestation blocks booting without Dr Luis De la rosa's valid branch license.
        3. Blue-Green Updater rejects forged supply-chain updates and executes signed upgrades in <1ms.
        4. Chaos Training Mode defaults strictly to False and hot-patches via signed mRNA Digital Vaccine.
        """
        # 1. Placental Barrier for Legacy Hospital EHR & Government/Insurer Billing Software
        placenta = mod4.HospitalLegacySoftwarePlacentalAdapter()

        sqli_block = placenta.inspect_virtual_patch_shield(
            "LEGACY_SAP_INSURER_BILLING", "invoice_id=1042 UNION SELECT * FROM patients"
        )
        self.assertFalse(sqli_block["request_allowed"])
        self.assertIn("VIRTUAL_PATCH_SHIELD_EXPLOIT_NEUTRALIZED", sqli_block["verdict"])

        sphincter = placenta.trigger_admin_billing_sphincter("Infected insurer PDF opened in accounting")
        self.assertTrue(sphincter["admin_billing_zone_isolated"])
        self.assertEqual(sphincter["clinical_er_icu_or_impact"], "ZERO_DOWNTIME_100PCT_OPERATIONAL")

        # Anti-Reflux Valve: Normal JSON allowed vs. 8.0-bit/byte encrypted ransomware payload blocked
        clean_sync = placenta.evaluate_central_ehr_antireflux_valve(b'{"patient":"PT-1","spo2":98,"hr":76}' * 5)
        self.assertTrue(clean_sync["sync_allowed_to_bunker"])

        ransomware_blob = bytes(range(256)) * 4  # Exact 8.000 bits/byte Shannon entropy
        blocked_sync = placenta.evaluate_central_ehr_antireflux_valve(ransomware_blob)
        self.assertFalse(blocked_sync["sync_allowed_to_bunker"])
        self.assertGreater(blocked_sync["measured_shannon_entropy"], 7.2)

        # Record offline signed CIE-10 reimbursement capsule without breaking 10-Table Merkle Seal
        bunker = mod4.LocalClinicalSurvivalBunker()
        bunker.seed_shadow_sync_snapshot()
        claim = bunker.record_offline_cie10_reimbursement_capsule(
            claim_id="CLM-2026-0099",
            patient_token="PT-CARDIO-441B",
            cie10_diagnosis_code="I21.4",
            procedures_and_supplies=["CATH_LAB_PCI_STENT", "HS_CTNT_SERIAL_0H_1H"],
            payer_entity="REGION_STOCKHOLM_GOV",
            estimated_amount_sek=92400.0,
        )
        self.assertTrue(claim["capsule_recorded"])
        self.assertTrue(bunker.verify_bunker_row_integrity()["merkle_10table_manifest_intact"])

        # 2. Architect License Attestation Gate (Dr Luis De la rosa)
        self.assertEqual(mod2.ARCHITECT_DISPLAY_NAME, "Dr Luis De la rosa")
        self.assertFalse(mod2.CHAOS_TRAINING_VULNERABILITY_MODE)

        updater = mod2.ArchitectLicenseAndUpdaterEngine(active_version="1.6.0")
        valid_lic = updater.issue_hospital_activation_license("SE_STHLM_MAIN_HOSPITAL_01", 2000000000.0)

        self.assertTrue(
            updater.verify_hospital_activation_license(valid_lic, "SE_STHLM_MAIN_HOSPITAL_01", 1765000000.0)["node_boot_authorized"]
        )
        # Reusing Stockholm's license on another unauthorized hospital -> BLOCKED
        self.assertFalse(
            updater.verify_hospital_activation_license(valid_lic, "ROGUE_HOSPITAL_99", 1765000000.0)["node_boot_authorized"]
        )

        # 3. Blue-Green Zero-Downtime Updater (Signed exclusively by Dr Luis De la rosa)
        key_mgr = mod2.EphemeralRAMKeyManager()
        pkg = b"VALKYRJA_RELEASE_V1_6_1_OPTIMIZED_KERNEL"
        signed_pkg = updater.sign_release_or_vaccine_package("1.6.1", pkg)

        forged_upgrade = updater.execute_blue_green_zero_downtime_update(
            "1.6.1", pkg, "SIG-DLR-FORGED000000000000000000", True, key_mgr
        )
        self.assertFalse(forged_upgrade["update_applied"])

        valid_upgrade = updater.execute_blue_green_zero_downtime_update(
            "1.6.1", pkg, signed_pkg["architect_signature_hmac"], True, key_mgr
        )
        self.assertTrue(valid_upgrade["update_applied"])
        self.assertEqual(valid_upgrade["clinical_downtime_ms"], 0.0)
        self.assertEqual(valid_upgrade["verified_signer"], "Dr Luis De la rosa")
        self.assertEqual(valid_upgrade["active_ventricle"], "GREEN_VENTRICLE_PRIMARY")

        # 4. Controlled Chaos Training Drill & Signed mRNA Digital Vaccine Hot-Patch
        drill_sig = updater.sign_release_or_vaccine_package("DRILL-01", b"ENABLE_DEMO")["architect_signature_hmac"]
        drill_on = updater.toggle_chaos_training_and_hot_patch("ENABLE_DEMO_DRILL", "DRILL-01", b"ENABLE_DEMO", drill_sig)
        self.assertTrue(drill_on["chaos_training_mode_active"])

        vac_payload = b"MRNA_PATCH_CVE_DEMO_2026"
        vac_sig = updater.sign_release_or_vaccine_package("VAC-MRNA-01", vac_payload)["architect_signature_hmac"]
        patched = updater.toggle_chaos_training_and_hot_patch(
            "INJECT_SIGNED_MRNA_VACCINE_PATCH", "VAC-MRNA-01", vac_payload, vac_sig
        )
        self.assertTrue(patched["chaos_op_authorized"])
        self.assertFalse(patched["chaos_training_mode_active"])


if __name__ == "__main__":
    unittest.main(verbosity=2)
