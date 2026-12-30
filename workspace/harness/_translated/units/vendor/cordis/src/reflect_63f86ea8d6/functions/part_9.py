# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from harness._translated._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _leave, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from harness._translated import _values as _storage
_linked_fn_vendor_cordis_src_reflect_ts_createAcces_0e56cd7028 = False
def fn_vendor_cordis_src_reflect_ts_createAcces_0e56cd7028(state, local_t2p_l23_70c7383ef8_0, local_t2p_l24_80c640f929_1, local_t2p_l25_e68f9c066f_2, local_t2p_l26_3953cfda15_3, _by_value=False):
    "Generated function: fn_vendor_cordis_src_reflect_ts_createAcces_0e56cd7028"
    if not _by_value:
        local_t2p_l26_3953cfda15_3 = local_t2p_l26_3953cfda15_3._value if not local_t2p_l26_3953cfda15_3._state else local_t2p_l26_3953cfda15_3.get()
    global _linked_fn_vendor_cordis_src_reflect_ts_createAcces_0e56cd7028, unit_4d89f1d7a209, unit_51fda80c043a, unit_7b3fe7ddb961, unit_9cf40e83cb9a, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_d79bc5f7d0bd, unit_fa6768f26563
    if not _linked_fn_vendor_cordis_src_reflect_ts_createAcces_0e56cd7028:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_vendor_cordis_src_reflect_ts_createAcces_0e56cd7028 = True
    try:
        value_5 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "error", False, True)
        local_t2p_l27_bbe1d21ecf_5 = value_5
        value_7 = local_t2p_l27_bbe1d21ecf_5
        value_8 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "Object", True, True)
        local_t2p_l28_fa5f01525c_8 = value_8
        value_10 = local_t2p_l28_fa5f01525c_8
        value_11 = "create"
        value_12 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_11,))
        value_13 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_10, value_12, True)
        local_t2p_l29_4c5d1997b2_13 = value_13
        value_15 = local_t2p_l28_fa5f01525c_8
        value_16 = local_t2p_l29_4c5d1997b2_13
        value_17 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_15, value_16, True)
        local_t2p_l30_f4b3324412_17 = value_17
        value_19 = local_t2p_l30_f4b3324412_17
        value_20 = local_t2p_l28_fa5f01525c_8
        value_21 = local_t2p_l29_4c5d1997b2_13
        value_22 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "Error", True, True)
        value_23 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_22, "prototype", True)
        value_24 = _Cell(value_23)
        value_25 = _Vector([value_24], 1)
        local_t2p_l31_c45a39a612_25 = _Cell(value_25)
        value_27 = local_t2p_l31_c45a39a612_25
        value_28 = value_27
        value_29 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_19, value_20, value_21, value_28, True)
        value_30 = value_29
        value_31 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_7, value_30, True)
        value_32 = local_t2p_l27_bbe1d21ecf_5
        value_33 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_32, True)
        local_t2p_l32_adacdc6612_33 = value_33
        value_35 = "message"
        value_36 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_35,))
        local_t2p_l33_2273933e52_36 = value_36
        value_38 = local_t2p_l26_3953cfda15_3
        local_t2p_l34_ff37ecc8ca_38 = value_38
        value_40 = local_t2p_l32_adacdc6612_33
        value_41 = local_t2p_l33_2273933e52_36
        value_42 = local_t2p_l34_ff37ecc8ca_38
        value_43 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSetKeyMode_354490____2404afdcf5(state, value_40, value_41, value_42, True, True)
        value_44 = local_t2p_l34_ff37ecc8ca_38
        value_45 = value_44
        value_46 = value_45
        value_47 = local_t2p_l27_bbe1d21ecf_5
        value_48 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_47, True)
        return value_48
        value_49 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_49
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_cordis_src_reflect_ts_t2p_async_1_4f60f57ff8 = False
def fn_vendor_cordis_src_reflect_ts_t2p_async_1_4f60f57ff8(state, local_t2p_l383_c3ad26a57c_0, local_t2p_l384_0b8bfe78f7_1, local_t2p_l385_56d5c46ce1_2, local_t2p_l386_24bcf44e94_3, local_t2p_l387_4172b1a838_4, _by_value=False) -> None:
    "Generated function: fn_vendor_cordis_src_reflect_ts_t2p_async_1_4f60f57ff8"
    if not _by_value:
        local_t2p_l383_c3ad26a57c_0 = local_t2p_l383_c3ad26a57c_0._value if not local_t2p_l383_c3ad26a57c_0._state else local_t2p_l383_c3ad26a57c_0.get()
        local_t2p_l384_0b8bfe78f7_1 = local_t2p_l384_0b8bfe78f7_1._value if not local_t2p_l384_0b8bfe78f7_1._state else local_t2p_l384_0b8bfe78f7_1.get()
        local_t2p_l385_56d5c46ce1_2 = local_t2p_l385_56d5c46ce1_2._value if not local_t2p_l385_56d5c46ce1_2._state else local_t2p_l385_56d5c46ce1_2.get()
        local_t2p_l386_24bcf44e94_3 = local_t2p_l386_24bcf44e94_3._value if not local_t2p_l386_24bcf44e94_3._state else local_t2p_l386_24bcf44e94_3.get()
        local_t2p_l387_4172b1a838_4 = local_t2p_l387_4172b1a838_4._value if not local_t2p_l387_4172b1a838_4._state else local_t2p_l387_4172b1a838_4.get()
    global _linked_fn_vendor_cordis_src_reflect_ts_t2p_async_1_4f60f57ff8, unit_4d89f1d7a209, unit_9cf40e83cb9a, unit_a28d0c353178, unit_c99dae8318a7, unit_d79bc5f7d0bd
    if not _linked_fn_vendor_cordis_src_reflect_ts_t2p_async_1_4f60f57ff8:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from harness._translated.units.vendor.cordis.src.reflect_63f86ea8d6.functions import part_f as unit_c99dae8318a7
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_vendor_cordis_src_reflect_ts_t2p_async_1_4f60f57ff8 = True
    try:
        value_6 = local_t2p_l385_56d5c46ce1_2
        value_7 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_6, True)
        local_t2p_l388_6f31287587_7 = value_7
        value_9 = "release"
        value_10 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_9,))
        local_t2p_l389_3da7494dc8_10 = value_10
        value_12 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "undefined", True, True)
        local_t2p_l390_a7b6cdc305_12 = value_12
        value_14 = local_t2p_l388_6f31287587_7
        value_15 = local_t2p_l389_3da7494dc8_10
        value_16 = local_t2p_l390_a7b6cdc305_12
        value_17 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSetKeyMode_354490____2404afdcf5(state, value_14, value_15, value_16, True, True)
        value_18 = local_t2p_l390_a7b6cdc305_12
        value_19 = value_18
        value_20 = value_19
        value_21 = local_t2p_l387_4172b1a838_4
        value_22 = local_t2p_l383_c3ad26a57c_0
        value_23 = _Cell(value_22)
        value_24 = local_t2p_l384_0b8bfe78f7_1
        value_25 = _Cell(value_24)
        value_26 = local_t2p_l385_56d5c46ce1_2
        value_27 = _Cell(value_26)
        value_28 = local_t2p_l386_24bcf44e94_3
        value_29 = _Cell(value_28)
        def value_30(capture0, capture1, capture2, capture3):
            def invoke(argument4):
                return unit_c99dae8318a7.fn_vendor_cordis_src_reflect_ts_t2p_async_1_fbc1f1fa9e(state, capture0, capture1, capture2, capture3, _Cell(argument4))
            def clone():
                value_31 = capture0._value if not capture0._state else capture0.get()
                value_32 = _storage._copy_e18b50ad06c684(value_31, True)
                value_33 = _Cell(value_32)
                value_34 = capture1._value if not capture1._state else capture1.get()
                value_35 = _Cell(value_34)
                value_36 = capture2._value if not capture2._state else capture2.get()
                value_37 = _Cell(value_36)
                value_38 = capture3._value if not capture3._state else capture3.get()
                value_39 = _Cell(value_38)
                return value_30(value_33, value_35, value_37, value_39)
            return _Function(unit_c99dae8318a7.fn_vendor_cordis_src_reflect_ts_t2p_async_1_fbc1f1fa9e, invoke, clone, state._function_code(unit_c99dae8318a7.fn_vendor_cordis_src_reflect_ts_t2p_async_1_fbc1f1fa9e), (state, capture0, capture1, capture2, capture3,))
        value_40 = value_30(value_23, value_25, value_27, value_29)
        value_41 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_21, value_40, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_cordis_src_reflect_ts_t2p_call_17_ce0152d508 = False
def fn_vendor_cordis_src_reflect_ts_t2p_call_17_ce0152d508(state, local_t2p_l684_6b13b4dad6_0, local_t2p_l685_bed57af6b0_1, local_t2p_l686_92366ffb5a_2, local_t2p_l687_bc56bf406b_3, local_t2p_l688_493fa9e565_4, local_t2p_l689_b1b645e8d3_5, local_t2p_l690_e5fb00f723_6, _by_value=False):
    "Generated function: fn_vendor_cordis_src_reflect_ts_t2p_call_17_ce0152d508"
    if not _by_value:
        local_t2p_l684_6b13b4dad6_0 = local_t2p_l684_6b13b4dad6_0._value if not local_t2p_l684_6b13b4dad6_0._state else local_t2p_l684_6b13b4dad6_0.get()
        local_t2p_l685_bed57af6b0_1 = local_t2p_l685_bed57af6b0_1._value if not local_t2p_l685_bed57af6b0_1._state else local_t2p_l685_bed57af6b0_1.get()
        local_t2p_l686_92366ffb5a_2 = local_t2p_l686_92366ffb5a_2._value if not local_t2p_l686_92366ffb5a_2._state else local_t2p_l686_92366ffb5a_2.get()
        local_t2p_l687_bc56bf406b_3 = local_t2p_l687_bc56bf406b_3._value if not local_t2p_l687_bc56bf406b_3._state else local_t2p_l687_bc56bf406b_3.get()
        local_t2p_l688_493fa9e565_4 = local_t2p_l688_493fa9e565_4._value if not local_t2p_l688_493fa9e565_4._state else local_t2p_l688_493fa9e565_4.get()
        local_t2p_l689_b1b645e8d3_5 = local_t2p_l689_b1b645e8d3_5._value if not local_t2p_l689_b1b645e8d3_5._state else local_t2p_l689_b1b645e8d3_5.get()
        local_t2p_l690_e5fb00f723_6 = local_t2p_l690_e5fb00f723_6._value if not local_t2p_l690_e5fb00f723_6._state else local_t2p_l690_e5fb00f723_6.get()
    global _linked_fn_vendor_cordis_src_reflect_ts_t2p_call_17_ce0152d508, unit_1e1d5992a89a
    if not _linked_fn_vendor_cordis_src_reflect_ts_t2p_call_17_ce0152d508:
        from harness._translated.units.vendor.cordis.src.reflect_63f86ea8d6.functions import part_8 as unit_1e1d5992a89a
        _linked_fn_vendor_cordis_src_reflect_ts_t2p_call_17_ce0152d508 = True
    try:
        value_8 = local_t2p_l684_6b13b4dad6_0
        value_9 = _Cell(value_8)
        value_10 = local_t2p_l685_bed57af6b0_1
        value_11 = local_t2p_l686_92366ffb5a_2
        value_12 = local_t2p_l690_e5fb00f723_6
        value_13 = _Cell(value_12)
        value_14 = local_t2p_l687_bc56bf406b_3
        value_15 = _Cell(value_14)
        value_16 = local_t2p_l688_493fa9e565_4
        value_17 = _Cell(value_16)
        value_18 = local_t2p_l689_b1b645e8d3_5
        value_19 = unit_1e1d5992a89a.fn_vendor_cordis_src_reflect_ts_t2p_fn_1734_4a889a3026(state, value_9, value_10, value_11, value_13, value_15, value_17, value_18, True)
        return value_19
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_cordis_src_reflect_ts_t2p_fn_1946_1ad2f2b37e = False
def fn_vendor_cordis_src_reflect_ts_t2p_fn_1946_1ad2f2b37e(state, local_t2p_l960_822107ecc4_0, local_t2p_l961_2d46d8b4ae_1, local_t2p_l962_0bd80b9ec5_2, local_t2p_l963_56f6105e34_3, local_t2p_l964_7a71a6f838_4, local_t2p_l965_1be1a4cd78_5, local_t2p_l966_8e3c83d514_6, local_t2p_l967_d5ebaad8cd_7, _by_value=False):
    "Generated function: fn_vendor_cordis_src_reflect_ts_t2p_fn_1946_1ad2f2b37e"
    if not _by_value:
        local_t2p_l960_822107ecc4_0 = local_t2p_l960_822107ecc4_0._value if not local_t2p_l960_822107ecc4_0._state else local_t2p_l960_822107ecc4_0.get()
        local_t2p_l961_2d46d8b4ae_1 = local_t2p_l961_2d46d8b4ae_1._value if not local_t2p_l961_2d46d8b4ae_1._state else local_t2p_l961_2d46d8b4ae_1.get()
        local_t2p_l965_1be1a4cd78_5 = local_t2p_l965_1be1a4cd78_5._value if not local_t2p_l965_1be1a4cd78_5._state else local_t2p_l965_1be1a4cd78_5.get()
        local_t2p_l966_8e3c83d514_6 = local_t2p_l966_8e3c83d514_6._value if not local_t2p_l966_8e3c83d514_6._state else local_t2p_l966_8e3c83d514_6.get()
        local_t2p_l967_d5ebaad8cd_7 = local_t2p_l967_d5ebaad8cd_7._value if not local_t2p_l967_d5ebaad8cd_7._state else local_t2p_l967_d5ebaad8cd_7.get()
    global _linked_fn_vendor_cordis_src_reflect_ts_t2p_fn_1946_1ad2f2b37e, unit_51fda80c043a, unit_633a2436f9b6, unit_7b3fe7ddb961, unit_9cf40e83cb9a, unit_ac2a4879f67a, unit_d79bc5f7d0bd
    if not _linked_fn_vendor_cordis_src_reflect_ts_t2p_fn_1946_1ad2f2b37e:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from harness._translated.units.vendor.cordis.src.reflect_63f86ea8d6.functions import part_b as unit_633a2436f9b6
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_vendor_cordis_src_reflect_ts_t2p_fn_1946_1ad2f2b37e = True
    try:
        value_9 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "Reflect", True, True)
        local_t2p_l968_65a52202e9_9 = value_9
        value_11 = local_t2p_l968_65a52202e9_9
        value_12 = "apply"
        value_13 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_12,))
        value_14 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_11, value_13, True)
        local_t2p_l969_1e297a988f_14 = value_14
        value_16 = local_t2p_l968_65a52202e9_9
        value_17 = local_t2p_l969_1e297a988f_14
        value_18 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_16, value_17, True)
        local_t2p_l970_28eefd140d_18 = value_18
        value_20 = local_t2p_l970_28eefd140d_18
        value_21 = local_t2p_l968_65a52202e9_9
        value_22 = local_t2p_l969_1e297a988f_14
        value_23 = local_t2p_l965_1be1a4cd78_5
        value_24 = _Cell(value_23)
        value_25 = local_t2p_l961_2d46d8b4ae_1
        local_t2p_l971_7d5ffef7e2_25 = value_25
        value_27 = local_t2p_l971_7d5ffef7e2_25
        value_28 = "trace"
        value_29 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_28,))
        value_30 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_27, value_29, True)
        local_t2p_l972_aad8dd7193_30 = value_30
        value_32 = local_t2p_l971_7d5ffef7e2_25
        value_33 = local_t2p_l972_aad8dd7193_30
        value_34 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_32, value_33, True)
        local_t2p_l973_88efa1536a_34 = value_34
        value_36 = local_t2p_l973_88efa1536a_34
        value_37 = local_t2p_l971_7d5ffef7e2_25
        value_38 = local_t2p_l972_aad8dd7193_30
        value_39 = local_t2p_l966_8e3c83d514_6
        value_40 = _Cell(value_39)
        value_41 = _Vector([value_40], 1)
        local_t2p_l974_6c445a6902_41 = _Cell(value_41)
        value_43 = local_t2p_l974_6c445a6902_41
        value_44 = value_43
        value_45 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_36, value_37, value_38, value_44, True)
        value_46 = value_45
        value_47 = _Cell(value_46)
        value_48 = local_t2p_l967_d5ebaad8cd_7
        local_t2p_l975_343ca477a0_48 = value_48
        value_50 = local_t2p_l975_343ca477a0_48
        value_51 = "map"
        value_52 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_51,))
        value_53 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_50, value_52, True)
        local_t2p_l976_f1addb610b_53 = value_53
        value_55 = local_t2p_l975_343ca477a0_48
        value_56 = local_t2p_l976_f1addb610b_53
        value_57 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_55, value_56, True)
        local_t2p_l977_5ddcbbd744_57 = value_57
        value_59 = local_t2p_l977_5ddcbbd744_57
        value_60 = local_t2p_l975_343ca477a0_48
        value_61 = local_t2p_l976_f1addb610b_53
        value_62 = local_t2p_l960_822107ecc4_0
        value_63 = _Cell(value_62)
        value_64 = local_t2p_l961_2d46d8b4ae_1
        value_65 = _Cell(value_64)
        def value_66(capture0, capture1):
            def invoke(argument2, argument3, argument4, argument5):
                return unit_633a2436f9b6.fn_vendor_cordis_src_reflect_ts_t2p_call_19_eb16243a5c(state, capture0, capture1, _Cell(argument2), _Cell(argument3), _Cell(argument4), _Cell(argument5))
            def clone():
                value_67 = capture0._value if not capture0._state else capture0.get()
                value_68 = _Cell(value_67)
                value_69 = capture1._value if not capture1._state else capture1.get()
                value_70 = _storage._copy_e18b50ad06c684(value_69, True)
                value_71 = _Cell(value_70)
                return value_66(value_68, value_71)
            return _Function(unit_633a2436f9b6.fn_vendor_cordis_src_reflect_ts_t2p_call_19_eb16243a5c, invoke, clone, state._function_code(unit_633a2436f9b6.fn_vendor_cordis_src_reflect_ts_t2p_call_19_eb16243a5c), (state, capture0, capture1,))
        value_72 = value_66(value_63, value_65)
        value_73 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, "", 1.0, "", False, True, value_72, True)
        value_74 = _Cell(value_73)
        value_75 = _Vector([value_74], 1)
        local_t2p_l978_83591d0c96_75 = _Cell(value_75)
        value_77 = local_t2p_l978_83591d0c96_75
        value_78 = value_77
        value_79 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_59, value_60, value_61, value_78, True)
        value_80 = value_79
        value_81 = _Cell(value_80)
        value_82 = _Vector([value_24, value_47, value_81], 3)
        local_t2p_l979_34bd622c05_82 = _Cell(value_82)
        value_84 = local_t2p_l979_34bd622c05_82
        value_85 = value_84
        value_86 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_20, value_21, value_22, value_85, True)
        value_87 = value_86
        return value_87
        value_88 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_88
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_cordis_src_reflect_ts_t2p_export__71742ad34c = False
def fn_vendor_cordis_src_reflect_ts_t2p_export__71742ad34c(state):
    "Generated function: fn_vendor_cordis_src_reflect_ts_t2p_export__71742ad34c"
    global _linked_fn_vendor_cordis_src_reflect_ts_t2p_export__71742ad34c, unit_b692c8740207
    if not _linked_fn_vendor_cordis_src_reflect_ts_t2p_export__71742ad34c:
        from harness._translated.units.vendor.cordis.src import reflect_63f86ea8d6 as unit_b692c8740207
        _linked_fn_vendor_cordis_src_reflect_ts_t2p_export__71742ad34c = True
    _leaf_result = None
    value_1 = state.global_vendor_cordis_src_reflect_ts_ReflectServ_4822bc7caa
    value_1 = value_1._value if not value_1._state else value_1.get()
    _leaf_result = value_1
    return _leaf_result
