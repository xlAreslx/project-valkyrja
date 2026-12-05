"""
Project VALKYRJA v1.6 — Core Module 1: Active Deception, Barium Watermarking,
Protocol UNICORSE, Hardened Lymphatic DDoS Filter, Zero-Trust BYOD Airlock & Anti-Theft Guard.
Architect & Lead Developer: Dr Luis De la rosa (ARCHITECT_DR_LUIS_DE_LA_ROSA)
Architecture: Hexagonal Core (Domain-Agnostic Deception, Perimeter & Traffic Drainage Engine)
Compliance Target: EU NIS2 Directive / Sweden Cybersäkerhetslagen (SFS 2025:1506)
"""

import asyncio
import hashlib
import hmac
import json
import os
import time
from collections import OrderedDict
from datetime import datetime, timezone
from typing import AsyncGenerator, Dict, List, Optional, Set

ARCHITECT_ID: str = "ARCHITECT_DR_LUIS_DE_LA_ROSA"
ARCHITECT_DISPLAY_NAME: str = "Dr Luis De la rosa"

MASTER_SECRET_SEED: bytes = os.environ.get(
    "VALKYRJA_MASTER_SEED", "VALKYRJA_32BYTE_MASTER_SEED_2026"
).encode("utf-8")

ACTIVE_BRANCH_ID: str = "SE_STHLM_CLINIC_01"
ACTIVE_TERMINAL_ID: str = "ER_TRIAGE_TERM_04"
ACTIVE_STAFF_SESSION: str = "STAFF_HLA_884"


def generate_rolling_barium_token(
    branch_id: str = ACTIVE_BRANCH_ID,
    terminal_id: str = ACTIVE_TERMINAL_ID,
    staff_id: str = ACTIVE_STAFF_SESSION,
    time_window: Optional[int] = None,
) -> str:
    """Generates a 1-hour rolling HMAC-SHA256 watermark encoding [Branch + Terminal + Staff]."""
    if time_window is None:
        time_window = int(time.time() // 3600)

    payload = f"{branch_id}:{terminal_id}:{staff_id}:{time_window}".encode("utf-8")
    signature = hmac.new(MASTER_SECRET_SEED, payload, hashlib.sha256).hexdigest()[:16]
    return f"TRC-{time_window}-{signature.upper()}"


def verify_barium_watermark(
    leaked_token: str,
    known_branches: List[str],
    known_terminals: List[str],
    known_staff_ids: List[str],
) -> Optional[Dict[str, str]]:
    """Forensic Decoder: Reconstructs leak coordinates from a captured Barium token."""
    try:
        parts = leaked_token.split("-")
        if len(parts) != 3 or parts[0] != "TRC":
            return None
        time_window = int(parts[1])
    except ValueError:
        return None

    for branch in known_branches:
        for terminal in known_terminals:
            for staff in known_staff_ids:
                candidate = generate_rolling_barium_token(branch, terminal, staff, time_window)
                if hmac.compare_digest(candidate, leaked_token):
                    leak_ts = datetime.fromtimestamp(time_window * 3600, tz=timezone.utc).isoformat()
                    return {
                        "compromised_branch": branch,
                        "compromised_terminal": terminal,
                        "implicated_staff_session": staff,
                        "time_window_utc": leak_ts,
                        "forensic_confidence": "100% (HMAC-SHA256 Verified)",
                    }
    return None


# =====================================================================
# PROTOCOL U.N.I.C.O.R.S.E. — INFINITE PROCEDURAL MIRROR WALL LABYRINTH
# =====================================================================
class ProtocolUnicorseMirrorMaze:
    """
    PROTOCOL U.N.I.C.O.R.S.E.:
    Unending Nested Illusion & Cryptographic Obfuscation Reflective Sandbox Engine.
    """

    DECOY_DIR_PREFIXES = (
        "scandiatransplant_hla_archive",
        "karolinska_ecmo_telemetry",
        "lims_cystatin_c_batches",
        "cryo_ln2_stemcell_vault",
        "executive_board_shamir_keys",
        "nicu_incubator_firmware",
    )

    @classmethod
    def reflect_infinite_labyrinth_node(cls, attacker_path_or_cmd: str) -> Dict[str, object]:
        normalized_path = attacker_path_or_cmd.strip() or "/root"
        path_hash = hashlib.sha256(MASTER_SECRET_SEED + normalized_path.encode("utf-8")).hexdigest()
        barium_token = generate_rolling_barium_token()

        virtual_subdirs: List[str] = []
        for i in range(4):
            slice_hex = path_hash[i * 4 : (i + 1) * 4]
            prefix = cls.DECOY_DIR_PREFIXES[(int(slice_hex, 16)) % len(cls.DECOY_DIR_PREFIXES)]
            virtual_subdirs.append(f"{normalized_path.rstrip('/')}/{prefix}_{slice_hex}/")

        decoy_files = [
            {
                "filename": f"confidential_export_{path_hash[:6]}.sql.enc",
                "size_bytes": int(path_hash[6:12], 16),
                "embedded_barium_trace": barium_token,
            },
            {
                "filename": f"patient_hla_crossmatch_{path_hash[12:18]}.fhir.json",
                "size_bytes": int(path_hash[18:24], 16),
                "embedded_barium_trace": barium_token,
            },
        ]

        return {
            "active_defense_protocol": "PROTOCOL_UNICORSE_MIRROR_LABYRINTH",
            "reflected_virtual_path": normalized_path,
            "labyrinth_depth_limit": "INFINITE_PROCEDURAL_RAM",
            "synthesized_subdirectories": virtual_subdirs,
            "barium_seeded_decoy_files": decoy_files,
            "canary_token_injected": barium_token,
        }


# =====================================================================
# HARDENED LYMPHATIC DDoS SINKHOLE & SINGLE-USE JTI SELECTIN FILTER
# =====================================================================
class LymphaticDDoSSinkholeFilter:
    """
    Red-Team v1.2+ Hardened DDoS, Anti-Replay & Slowloris Filter:
    1. Bounded FIFO Memory Cache (OrderedDict capped at MAX_TRACKED_IPS).
    2. 60s Time-Bound + Single-Use Nonce (JTI) Selectin Token.
    3. Distributed Slowloris Tarpit Cap (MAX_TARPIT_CONCURRENCY = 256).
    """

    MIN_HUMAN_OR_IOMT_DELTA_SECONDS: float = 0.010
    MAX_TRACKED_IPS: int = 10000
    MAX_TRACKED_NONCES: int = 10000
    SELECTIN_WINDOW_SECONDS: int = 60
    MAX_TARPIT_CONCURRENCY: int = 256

    def __init__(self, max_tracked_ips: int = 10000, max_tarpit_slots: int = 256) -> None:
        self.max_tracked_ips = max_tracked_ips
        self.max_tarpit_slots = max_tarpit_slots
        self.active_tarpit_connections: int = 0
        self._tarpit_semaphore = asyncio.Semaphore(max_tarpit_slots)
        self._last_request_timestamp: OrderedDict[str, float] = OrderedDict()
        self._consumed_selectin_nonces: OrderedDict[str, float] = OrderedDict()
        self.sinkholed_drops_count: int = 0
        self.replay_blocks_count: int = 0

    def try_acquire_tarpit_slot(self) -> bool:
        if self.active_tarpit_connections >= self.max_tarpit_slots:
            self.sinkholed_drops_count += 1
            return False
        self.active_tarpit_connections += 1
        return True

    def release_tarpit_slot(self) -> None:
        if self.active_tarpit_connections > 0:
            self.active_tarpit_connections -= 1

    @classmethod
    def generate_valid_selectin_header(
        cls,
        branch_id: str = ACTIVE_BRANCH_ID,
        current_time: Optional[float] = None,
        nonce: Optional[str] = None,
    ) -> str:
        ts = time.time() if current_time is None else current_time
        window = int(ts // cls.SELECTIN_WINDOW_SECONDS)
        unique_nonce = nonce if nonce is not None else os.urandom(6).hex()
        payload = f"SELECTIN_VIP:{branch_id}:{window}:{unique_nonce}".encode("utf-8")
        sig = hmac.new(MASTER_SECRET_SEED, payload, hashlib.sha256).hexdigest()[:16]
        return f"SEL-{window}-{unique_nonce}-{sig}"

    def _verify_selectin_anti_replay(
        self, header_token: str, branch_id: str, check_time: float
    ) -> str:
        parts = header_token.split("-")
        if len(parts) != 4 or parts[0] != "SEL":
            return "INVALID"
        try:
            token_window = int(parts[1])
        except ValueError:
            return "INVALID"

        nonce = parts[2]
        provided_sig = parts[3]

        expected_payload = f"SELECTIN_VIP:{branch_id}:{token_window}:{nonce}".encode("utf-8")
        expected_sig = hmac.new(MASTER_SECRET_SEED, expected_payload, hashlib.sha256).hexdigest()[:16]
        if not hmac.compare_digest(provided_sig, expected_sig):
            return "INVALID"

        current_window = int(check_time // self.SELECTIN_WINDOW_SECONDS)
        wall_window = int(time.time() // self.SELECTIN_WINDOW_SECONDS)

        if not (abs(current_window - token_window) <= 1 or abs(wall_window - token_window) <= 1):
            return "EXPIRED_REPLAY"

        nonce_key = f"{token_window}:{nonce}"
        if nonce_key in self._consumed_selectin_nonces:
            return "DUPLICATE_NONCE_REPLAY"

        self._consumed_selectin_nonces[nonce_key] = check_time
        while len(self._consumed_selectin_nonces) > self.MAX_TRACKED_NONCES:
            self._consumed_selectin_nonces.popitem(last=False)

        return "VALID"

    def inspect_incoming_packet(
        self,
        source_ip: str,
        hla_selectin_header: Optional[str] = None,
        current_time: Optional[float] = None,
    ) -> Dict[str, object]:
        now = time.time() if current_time is None else current_time

        if hla_selectin_header:
            selectin_status = self._verify_selectin_anti_replay(
                hla_selectin_header, ACTIVE_BRANCH_ID, now
            )
            if selectin_status == "VALID":
                return {
                    "routing_decision": "ALLOW_EXPRESS_CLINICAL_LANE",
                    "reason": "Verified Single-Use Hospital HLA Selectin Token (Zero-Latency Bypass)",
                }
            if selectin_status in ("EXPIRED_REPLAY", "DUPLICATE_NONCE_REPLAY"):
                self.replay_blocks_count += 1
                return {
                    "routing_decision": "LYMPHATIC_BLACKHOLE_SINKHOLE_DROP",
                    "reason": f"REJECTED_SELECTIN_REPLAY_ATTACK: {selectin_status}",
                }

        last_ts = self._last_request_timestamp.get(source_ip)
        if source_ip in self._last_request_timestamp:
            self._last_request_timestamp.move_to_end(source_ip)
        self._last_request_timestamp[source_ip] = now

        while len(self._last_request_timestamp) > self.max_tracked_ips:
            self._last_request_timestamp.popitem(last=False)

        if last_ts is not None and (now - last_ts) < self.MIN_HUMAN_OR_IOMT_DELTA_SECONDS:
            self.sinkholed_drops_count += 1
            return {
                "routing_decision": "LYMPHATIC_BLACKHOLE_SINKHOLE_DROP",
                "delta_ms": round((now - last_ts) * 1000, 3),
                "reason": "Sub-10ms DDoS micro-burst detected; discarded in /dev/null sinkhole",
            }

        return {
            "routing_decision": "STANDARD_INSPECTION",
            "reason": "Normal physiological/human request cadence",
        }


# =====================================================================
# v1.6 ZERO-TRUST BYOD AIRLOCK (MUCOSAL IgA BARRIER & ANTI-EVIL-TWIN)
# =====================================================================
class ZeroTrustBYODAirlock:
    """
    Mucosal IgA Secretory Immunity for Personal Smartphones & Laptops (BYOD):
    1. 802.1X Physical Ethernet Port Lock: Electrically shuts down hospital wall RJ45 ports
       if an unauthorized personal laptop is plugged in.
    2. Blind Client-Isolation VLAN + Pixel-Streaming Viewer: Allows clinicians to inspect
       imaging/labs on personal devices with 0 bytes written to local disk (no download/USB/copy).
    3. Lateral Scan Quarantine: Instantly moves infected personal devices attempting East-West
       scans into a Sinkhole VLAN.
    4. Mutual AP Anti-Evil-Twin Verification: Validates cryptographic hospital AP beacons so
       clinicians and portable IoMT never connect to rogue parking-lot Wi-Fi antennas.
    """

    AP_BEACON_WINDOW_SECONDS: int = 60

    def __init__(self, branch_id: str = ACTIVE_BRANCH_ID) -> None:
        self.branch_id = branch_id
        self.quarantined_byod_macs: Set[str] = set()
        self.shutdown_ethernet_ports: Set[str] = set()

    def evaluate_ethernet_port_8021x(
        self,
        wall_port_id: str,
        device_mac: str,
        presented_hla_dev_token: Optional[str],
        authorized_hospital_tokens: Set[str],
    ) -> Dict[str, object]:
        """Blocks personal/rogue laptops plugged directly into hospital clinical RJ45 ports."""
        if presented_hla_dev_token and presented_hla_dev_token in authorized_hospital_tokens:
            return {
                "port_authorized": True,
                "wall_port_id": wall_port_id,
                "verdict": "AUTHORIZED_CLINICAL_ETHERNET_ASSET",
            }

        self.shutdown_ethernet_ports.add(wall_port_id)
        self.quarantined_byod_macs.add(device_mac.upper())
        return {
            "port_authorized": False,
            "wall_port_id": wall_port_id,
            "verdict": "PORT_ELECTRICALLY_SHUTDOWN_8021X_ROGUE_LAPTOP_BLOCKED",
            "blocked_mac": device_mac.upper(),
        }

    def create_pixel_streaming_session(
        self,
        staff_id: str,
        device_mac: str,
        device_type: str,  # "PERSONAL_SMARTPHONE" or "PERSONAL_LAPTOP"
        bound_hospital_ap_bssid: str,
    ) -> Dict[str, object]:
        """Creates a zero-residue Pixel Streaming viewing session bound to the hospital AP."""
        mac_norm = device_mac.upper()
        if mac_norm in self.quarantined_byod_macs:
            return {
                "session_granted": False,
                "verdict": "DENIED_DEVICE_IN_SINKHOLE_QUARANTINE_VLAN",
            }

        session_token = hmac.new(
            MASTER_SECRET_SEED,
            f"BYOD_STREAM:{self.branch_id}:{staff_id}:{mac_norm}:{bound_hospital_ap_bssid}".encode("utf-8"),
            hashlib.sha256,
        ).hexdigest()[:18].upper()

        return {
            "session_granted": True,
            "session_token": f"IGA-STREAM-{session_token}",
            "device_type": device_type,
            "vlan_isolation": "BLIND_CLIENT_ISOLATION_VLAN_NO_IOMT_VISIBILITY",
            "local_disk_footprint_bytes": 0,
            "dlp_hard_controls": {
                "file_download_allowed": False,
                "usb_export_allowed": False,
                "clipboard_copy_allowed": False,
                "local_printing_allowed": False,
            },
            "context_bound_ap_bssid": bound_hospital_ap_bssid,
        }

    def inspect_byod_lateral_behavior(
        self,
        device_mac: str,
        attempted_target_subnet: str,
        port_scan_detected: bool,
    ) -> Dict[str, object]:
        """Quarantines infected personal phones/laptops attempting East-West scanning."""
        mac_norm = device_mac.upper()
        protected_subnets = ("IOMT_ICU_VLAN", "OR_ANESTHESIA_VLAN", "LOCAL_BUNKER_SQLITE_VLAN", "CEYE_OT_VLAN")

        if port_scan_detected or attempted_target_subnet in protected_subnets:
            self.quarantined_byod_macs.add(mac_norm)
            return {
                "byod_clean": False,
                "action": "QUARANTINED_TO_SINKHOLE_VLAN_MAC_REVOKED",
                "quarantined_mac": mac_norm,
                "reason": f"Lateral intrusion or scan detected toward {attempted_target_subnet}",
            }

        return {
            "byod_clean": True,
            "action": "ALLOW_ISOLATED_PIXEL_STREAM_ONLY",
        }

    @classmethod
    def generate_authentic_ap_beacon(
        cls, ap_bssid: str, branch_id: str = ACTIVE_BRANCH_ID, current_time: Optional[float] = None
    ) -> str:
        """Generates a rolling 60s cryptographic Wi-Fi AP beacon to defeat Evil-Twin antennas."""
        ts = time.time() if current_time is None else current_time
        window = int(ts // cls.AP_BEACON_WINDOW_SECONDS)
        payload = f"AP_MUTUAL_AUTH:{branch_id}:{ap_bssid.upper()}:{window}".encode("utf-8")
        sig = hmac.new(MASTER_SECRET_SEED, payload, hashlib.sha256).hexdigest()[:16].upper()
        return f"AP-AUTH-{window}-{sig}"

    @classmethod
    def verify_mutual_ap_anti_evil_twin(
        cls,
        ap_bssid: str,
        presented_beacon: str,
        branch_id: str = ACTIVE_BRANCH_ID,
        current_time: Optional[float] = None,
    ) -> Dict[str, object]:
        """Ensures clinical tablets/IoMT never connect to a rogue Evil-Twin Wi-Fi access point."""
        ts = time.time() if current_time is None else current_time
        expected_now = cls.generate_authentic_ap_beacon(ap_bssid, branch_id, ts)
        expected_prev = cls.generate_authentic_ap_beacon(
            ap_bssid, branch_id, ts - cls.AP_BEACON_WINDOW_SECONDS
        )
        is_authentic = hmac.compare_digest(presented_beacon, expected_now) or hmac.compare_digest(
            presented_beacon, expected_prev
        )
        return {
            "ap_authentic": is_authentic,
            "verdict": (
                "AUTHENTIC_HOSPITAL_AP_MUTUAL_TLS_CLEARED"
                if is_authentic
                else "EVIL_TWIN_ROGUE_AP_DETECTED_CONNECTION_ABORTED"
            ),
        }


# =====================================================================
# v1.6 ANTI-THEFT PERIMETER HYPOXIA GUARD (DEAD-MAN'S HEARTBEAT 120s)
# =====================================================================
class DeadMansHeartbeatGuard:
    """
    Protects stolen institutional laptops, iPads, and portable medical gear (defibrillators,
    ECG carts, transport ventilators) during the critical first minutes before human reporting:
    - Requires a cryptographic hospital AP heartbeat every 60 seconds.
    - If heartbeat is lost > 120 seconds OR the device connects to an external/unknown SSID,
      triggers immediate local Subroutine C.O.L.E. (0x00 RAM cache wipe) and asset revocation.
    """

    HYPOXIA_WIPE_THRESHOLD_SECONDS: float = 120.0

    def __init__(self, authorized_ssid: str = "VALKYRJA_CLINICAL_SECURE_5G") -> None:
        self.authorized_ssid = authorized_ssid
        self._tracked_assets: Dict[str, Dict[str, object]] = {}

    def register_portable_asset(
        self, asset_id: str, asset_type: str, initial_cache_secret: bytes = b""
    ) -> None:
        cache_buf = bytearray(initial_cache_secret or os.urandom(64))
        self._tracked_assets[asset_id] = {
            "asset_type": asset_type,
            "cache_buffer": cache_buf,
            "status": "ONLINE_PERIMETER_LOCKED",
            "wiped": False,
        }

    def evaluate_asset_heartbeat(
        self,
        asset_id: str,
        detected_ssid: str,
        seconds_since_last_heartbeat: float,
    ) -> Dict[str, object]:
        """Wipes volatile cache in-place with 0x00 if stolen/removed from hospital Wi-Fi perimeter."""
        asset = self._tracked_assets.get(asset_id)
        if not asset:
            return {"asset_safe": False, "verdict": "UNREGISTERED_PORTABLE_ASSET"}

        ssid_mismatch = detected_ssid != self.authorized_ssid
        heartbeat_timeout = seconds_since_last_heartbeat > self.HYPOXIA_WIPE_THRESHOLD_SECONDS

        if ssid_mismatch or heartbeat_timeout:
            cache_buf = asset["cache_buffer"]
            assert isinstance(cache_buf, bytearray)
            with memoryview(cache_buf) as mv:
                mv[:] = b"\x00" * len(cache_buf)
            asset["wiped"] = True
            asset["status"] = "STOLEN_OR_OUT_OF_PERIMETER_WIPED_0X00"
            return {
                "asset_safe": False,
                "local_cole_wipe_executed": True,
                "verdict": "PERIMETER_HYPOXIA_TRIGGERED_CACHE_ZEROED_AND_REVOKED",
                "trigger_reason": (
                    f"EXTERNAL_SSID_DETECTED ({detected_ssid})"
                    if ssid_mismatch
                    else f"HEARTBEAT_LOST_{seconds_since_last_heartbeat}s_GT_120s"
                ),
            }

        return {
            "asset_safe": True,
            "local_cole_wipe_executed": False,
            "verdict": "HEARTBEAT_HEALTHY_INSIDE_HOSPITAL_PERIMETER",
        }


async def generate_barium_honey_data_stream(attacker_ip: str) -> AsyncGenerator[bytes, None]:
    """Streams synthetic records from RAM injected with the rolling Barium watermark."""
    rolling_token = generate_rolling_barium_token()
    record_id = 10000
    while True:
        synthetic_record = {
            "record_id": f"SYN-REC-{record_id}",
            "timestamp_utc": datetime.now(timezone.utc).isoformat(),
            "defense_layer": "PROTOCOL_UNICORSE_CHAFF_STREAM",
            "integrity_seal": rolling_token,
        }
        yield (json.dumps(synthetic_record) + "\n").encode("utf-8")
        record_id += 1
        await asyncio.sleep(0.05)


_ddos_filter = LymphaticDDoSSinkholeFilter()


async def handle_endothelial_breach(
    reader: asyncio.StreamReader, writer: asyncio.StreamWriter
) -> None:
    peer_info = writer.get_extra_info("peername")
    attacker_ip = peer_info[0] if peer_info else "UNKNOWN_IP"

    ddos_verdict = _ddos_filter.inspect_incoming_packet(source_ip=attacker_ip)
    if ddos_verdict["routing_decision"] == "LYMPHATIC_BLACKHOLE_SINKHOLE_DROP":
        writer.close()
        return

    try:
        request_bytes = await asyncio.wait_for(reader.read(1024), timeout=5.0)
        request_str = request_bytes.decode("utf-8", errors="ignore").strip()

        exfiltration_keywords = ("GET", "DOWNLOAD", "DUMP", "SELECT", "EXPORT")
        exploration_keywords = ("LS", "CD", "DIR", "TREE", "FIND", "CAT", "/")

        if any(k in request_str.upper() for k in exfiltration_keywords):
            writer.write(b"HTTP/1.1 200 OK\r\nContent-Type: application/x-ndjson\r\n\r\n")
            await writer.drain()
            async for chunk in generate_barium_honey_data_stream(attacker_ip):
                writer.write(chunk)
                await writer.drain()
        elif any(k in request_str.upper() for k in exploration_keywords):
            maze_node = ProtocolUnicorseMirrorMaze.reflect_infinite_labyrinth_node(request_str)
            writer.write((json.dumps(maze_node, indent=2) + "\n").encode("utf-8"))
            await writer.drain()
        else:
            if not _ddos_filter.try_acquire_tarpit_slot():
                writer.close()
                return
            try:
                writer.write(b"HTTP/1.1 100 Continue\r\n")
                await writer.drain()
                while True:
                    await asyncio.sleep(30)
                    writer.write(b"..\r\n")
                    await writer.drain()
            finally:
                _ddos_filter.release_tarpit_slot()
    except Exception:
        pass
    finally:
        writer.close()
