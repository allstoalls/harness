# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from harness._translated._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _leave, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from harness._translated import _values as _storage
_linked_fn_vendor_cordis_src_utils_ts_normalizeServ_070342c72e = False
def fn_vendor_cordis_src_utils_ts_normalizeServ_070342c72e(state, local_t2p_l259_a965fa378c_0, local_t2p_l260_14554628c3_1, local_t2p_l261_2cf8e99793_2, local_t2p_l262_1a84a42345_3, _by_value=False):
    "Generated function: fn_vendor_cordis_src_utils_ts_normalizeServ_070342c72e"
    if not _by_value:
        local_t2p_l262_1a84a42345_3 = local_t2p_l262_1a84a42345_3._value if not local_t2p_l262_1a84a42345_3._state else local_t2p_l262_1a84a42345_3.get()
    global _linked_fn_vendor_cordis_src_utils_ts_normalizeServ_070342c72e, unit_51fda80c043a, unit_7b3fe7ddb961, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_d79bc5f7d0bd
    if not _linked_fn_vendor_cordis_src_utils_ts_normalizeServ_070342c72e:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_vendor_cordis_src_utils_ts_normalizeServ_070342c72e = True
    try:
        value_5 = local_t2p_l262_1a84a42345_3
        local_t2p_l263_8a9df07565_5 = value_5
        value_7 = local_t2p_l263_8a9df07565_5
        value_8 = "includes"
        value_9 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_8,))
        value_10 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_7, value_9, True)
        local_t2p_l264_f5e4a8caf5_10 = value_10
        value_12 = local_t2p_l263_8a9df07565_5
        value_13 = local_t2p_l264_f5e4a8caf5_10
        value_14 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_12, value_13, True)
        local_t2p_l265_b22032509d_14 = value_14
        value_16 = local_t2p_l265_b22032509d_14
        value_17 = local_t2p_l263_8a9df07565_5
        value_18 = local_t2p_l264_f5e4a8caf5_10
        value_19 = "."
        value_20 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_19,))
        value_21 = _Cell(value_20)
        value_22 = _Vector([value_21], 1)
        local_t2p_l266_fee92970db_22 = _Cell(value_22)
        value_24 = local_t2p_l266_fee92970db_22
        value_25 = value_24
        value_26 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_16, value_17, value_18, value_25, True)
        value_27 = value_26
        value_28 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_27, True)
        if value_28:
            value_30 = local_t2p_l262_1a84a42345_3
            local_t2p_l267_652bd99482_30 = value_30
            value_32 = local_t2p_l267_652bd99482_30
            value_33 = "replaceAll"
            value_34 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_33,))
            value_35 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_32, value_34, True)
            local_t2p_l268_7121389634_35 = value_35
            value_37 = local_t2p_l267_652bd99482_30
            value_38 = local_t2p_l268_7121389634_35
            value_39 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_37, value_38, True)
            local_t2p_l269_2fffba3d24_39 = value_39
            value_41 = local_t2p_l269_2fffba3d24_39
            value_42 = local_t2p_l267_652bd99482_30
            value_43 = local_t2p_l268_7121389634_35
            value_44 = "."
            value_45 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_44,))
            value_46 = _Cell(value_45)
            value_47 = ":"
            value_48 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_47,))
            value_49 = _Cell(value_48)
            value_50 = _Vector([value_46, value_49], 2)
            local_t2p_l270_e75ef8568a_50 = _Cell(value_50)
            value_52 = local_t2p_l270_e75ef8568a_50
            value_53 = value_52
            value_54 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_41, value_42, value_43, value_53, True)
            value_55 = value_54
            value_29 = value_55
        else:
            value_56 = local_t2p_l262_1a84a42345_3
            value_29 = value_56
        return value_29
        value_57 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_57
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_cordis_src_utils_ts_t2p_call_vend_2be9d2ebce = False
def fn_vendor_cordis_src_utils_ts_t2p_call_vend_2be9d2ebce(state, local_t2p_l475_7e914a0058_0, local_t2p_l476_ffeb3cef7b_1, local_t2p_l477_c38470c0d3_2, local_t2p_l478_ae37251f97_3, _by_value=False):
    "Generated function: fn_vendor_cordis_src_utils_ts_t2p_call_vend_2be9d2ebce"
    if not _by_value:
        local_t2p_l475_7e914a0058_0 = local_t2p_l475_7e914a0058_0._value if not local_t2p_l475_7e914a0058_0._state else local_t2p_l475_7e914a0058_0.get()
        local_t2p_l476_ffeb3cef7b_1 = local_t2p_l476_ffeb3cef7b_1._value if not local_t2p_l476_ffeb3cef7b_1._state else local_t2p_l476_ffeb3cef7b_1.get()
        local_t2p_l478_ae37251f97_3 = local_t2p_l478_ae37251f97_3._value if not local_t2p_l478_ae37251f97_3._state else local_t2p_l478_ae37251f97_3.get()
    global _linked_fn_vendor_cordis_src_utils_ts_t2p_call_vend_2be9d2ebce, unit_2f7f16dcf2c4, unit_51fda80c043a
    if not _linked_fn_vendor_cordis_src_utils_ts_t2p_call_vend_2be9d2ebce:
        from harness._translated.units.vendor.cordis.src.utils_462e68b147.functions import part_b as unit_2f7f16dcf2c4
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        _linked_fn_vendor_cordis_src_utils_ts_t2p_call_vend_2be9d2ebce = True
    try:
        value_5 = local_t2p_l476_ffeb3cef7b_1
        value_6 = _Cell(value_5)
        value_7 = local_t2p_l478_ae37251f97_3
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l475_7e914a0058_0
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l478_ae37251f97_3
        value_12 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_11, 0.0, True)
        value_13 = local_t2p_l478_ae37251f97_3
        value_14 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_13, 1.0, True)
        value_15 = local_t2p_l478_ae37251f97_3
        value_16 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_15, 2.0, True)
        value_17 = unit_2f7f16dcf2c4.fn_vendor_cordis_src_utils_ts_createTraceab_b8562b8bb3(state, value_6, value_8, value_10, value_12, value_14, value_16, True)
        return value_17
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_cordis_src_utils_ts_t2p_call_9372_b3c60d8dd9 = False
def fn_vendor_cordis_src_utils_ts_t2p_call_9372_b3c60d8dd9(state, local_t2p_l696_cdc11a75b6_0, local_t2p_l697_7c5a81d2ed_1, local_t2p_l698_842daee19c_2, local_t2p_l699_7be156771c_3, local_t2p_l700_7aaa304b72_4, local_t2p_l701_5f794eb7c4_5, _by_value=False):
    "Generated function: fn_vendor_cordis_src_utils_ts_t2p_call_9372_b3c60d8dd9"
    if not _by_value:
        local_t2p_l696_cdc11a75b6_0 = local_t2p_l696_cdc11a75b6_0._value if not local_t2p_l696_cdc11a75b6_0._state else local_t2p_l696_cdc11a75b6_0.get()
        local_t2p_l697_7c5a81d2ed_1 = local_t2p_l697_7c5a81d2ed_1._value if not local_t2p_l697_7c5a81d2ed_1._state else local_t2p_l697_7c5a81d2ed_1.get()
        local_t2p_l698_842daee19c_2 = local_t2p_l698_842daee19c_2._value if not local_t2p_l698_842daee19c_2._state else local_t2p_l698_842daee19c_2.get()
        local_t2p_l699_7be156771c_3 = local_t2p_l699_7be156771c_3._value if not local_t2p_l699_7be156771c_3._state else local_t2p_l699_7be156771c_3.get()
        local_t2p_l700_7aaa304b72_4 = local_t2p_l700_7aaa304b72_4._value if not local_t2p_l700_7aaa304b72_4._state else local_t2p_l700_7aaa304b72_4.get()
        local_t2p_l701_5f794eb7c4_5 = local_t2p_l701_5f794eb7c4_5._value if not local_t2p_l701_5f794eb7c4_5._state else local_t2p_l701_5f794eb7c4_5.get()
    global _linked_fn_vendor_cordis_src_utils_ts_t2p_call_9372_b3c60d8dd9, unit_51fda80c043a, unit_b350aa6fa179
    if not _linked_fn_vendor_cordis_src_utils_ts_t2p_call_9372_b3c60d8dd9:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from harness._translated.units.vendor.cordis.src.utils_462e68b147.functions import part_5 as unit_b350aa6fa179
        _linked_fn_vendor_cordis_src_utils_ts_t2p_call_9372_b3c60d8dd9 = True
    try:
        value_7 = local_t2p_l696_cdc11a75b6_0
        value_8 = local_t2p_l697_7c5a81d2ed_1
        value_9 = local_t2p_l701_5f794eb7c4_5
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l698_842daee19c_2
        value_12 = _Cell(value_11)
        value_13 = local_t2p_l699_7be156771c_3
        value_14 = _Cell(value_13)
        value_15 = local_t2p_l700_7aaa304b72_4
        value_16 = local_t2p_l701_5f794eb7c4_5
        value_17 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArgsFrom_102281____0784c8bac6(state, value_16, 0.0, True)
        value_18 = unit_b350aa6fa179.fn_vendor_cordis_src_utils_ts_t2p_fn_9372___181feadc52(state, value_7, value_8, value_10, value_12, value_14, value_15, value_17, True)
        return value_18
        return None
    except _Return as returned:
        return returned.value
