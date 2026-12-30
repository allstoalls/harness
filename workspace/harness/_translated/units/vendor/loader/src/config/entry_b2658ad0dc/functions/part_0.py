# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from harness._translated._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _leave, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from harness._translated import _values as _storage
_linked_fn_vendor_loader_src_config_entry_ts_t2p_mo_1c208b5361 = False
def fn_vendor_loader_src_config_entry_ts_t2p_mo_1c208b5361(state):
    "Generated function: fn_vendor_loader_src_config_entry_ts_t2p_mo_1c208b5361"
    global _linked_fn_vendor_loader_src_config_entry_ts_t2p_mo_1c208b5361, unit_b6c9d80ab5be
    if not _linked_fn_vendor_loader_src_config_entry_ts_t2p_mo_1c208b5361:
        from harness._translated.units.vendor.loader.src.config import diff_7af47fbe1c as unit_b6c9d80ab5be
        _linked_fn_vendor_loader_src_config_entry_ts_t2p_mo_1c208b5361 = True
    _leaf_result = None
    value_1 = state.global_vendor_loader_src_config_diff_ts_t2p_mod_9a546c0f71
    value_1 = value_1._value if not value_1._state else value_1.get()
    _leaf_result = value_1
    return _leaf_result

_linked_fn_vendor_loader_src_config_entry_ts_t2p_me_e7ca8afa6e = False
def fn_vendor_loader_src_config_entry_ts_t2p_me_e7ca8afa6e(state, local_t2p_l148_6d4368a803_0, local_t2p_l149_a3697c3e83_1, local_t2p_l150_e87f8ce08f_2, _by_value=False):
    "Generated function: fn_vendor_loader_src_config_entry_ts_t2p_me_e7ca8afa6e"
    if not _by_value:
        local_t2p_l149_a3697c3e83_1 = local_t2p_l149_a3697c3e83_1._value if not local_t2p_l149_a3697c3e83_1._state else local_t2p_l149_a3697c3e83_1.get()
        local_t2p_l150_e87f8ce08f_2 = local_t2p_l150_e87f8ce08f_2._value if not local_t2p_l150_e87f8ce08f_2._state else local_t2p_l150_e87f8ce08f_2.get()
    global _linked_fn_vendor_loader_src_config_entry_ts_t2p_me_e7ca8afa6e, unit_51fda80c043a, unit_5f1acd6a945c, unit_7b3fe7ddb961, unit_978244ecfe9e, unit_9cf40e83cb9a, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_d79bc5f7d0bd, unit_f0ba9b9a908a
    if not _linked_fn_vendor_loader_src_config_entry_ts_t2p_me_e7ca8afa6e:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from harness._translated.units.vendor.loader.src.config import utils_f1a458bdbd as unit_f0ba9b9a908a
        _linked_fn_vendor_loader_src_config_entry_ts_t2p_me_e7ca8afa6e = True
    try:
        value_4 = state.global_vendor_loader_src_config_utils_ts_t2p_mo_a45689dff7
        value_4 = value_4._value if not value_4._state else value_4.get()
        value_5 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleReadImp_0de124bd2a(state, value_4, "isJsExpr", "isJsExpr", True)
        value_6 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_7 = local_t2p_l150_e87f8ce08f_2
        value_8 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_7, "disabled", True)
        value_9 = _Cell(value_8)
        value_10 = _Vector([value_9], 1)
        local_t2p_l151_9fc4f6207a_10 = _Cell(value_10)
        value_12 = local_t2p_l151_9fc4f6207a_10
        value_13 = value_12
        value_14 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_5, value_6, value_13, "isJsExpr", True, True)
        value_15 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_14, True)
        if value_15:
            value_17 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "Boolean", True, True)
            value_18 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
            value_19 = local_t2p_l149_a3697c3e83_1
            local_t2p_l152_3241db987f_19 = value_19
            value_21 = local_t2p_l152_3241db987f_19
            value_22 = "evaluate"
            value_23 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_22,))
            value_24 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_21, value_23, True)
            local_t2p_l153_32630c5be0_24 = value_24
            value_26 = local_t2p_l152_3241db987f_19
            value_27 = local_t2p_l153_32630c5be0_24
            value_28 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_26, value_27, True)
            local_t2p_l154_d6377fcd0c_28 = value_28
            value_30 = local_t2p_l154_d6377fcd0c_28
            value_31 = local_t2p_l152_3241db987f_19
            value_32 = local_t2p_l153_32630c5be0_24
            value_33 = local_t2p_l150_e87f8ce08f_2
            value_34 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_33, "disabled", True)
            value_35 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_34, "__jsExpr", True)
            value_36 = _Cell(value_35)
            value_37 = _Vector([value_36], 1)
            local_t2p_l155_a896252f35_37 = _Cell(value_37)
            value_39 = local_t2p_l155_a896252f35_37
            value_40 = value_39
            value_41 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_30, value_31, value_32, value_40, True)
            value_42 = value_41
            value_43 = _Cell(value_42)
            value_44 = _Vector([value_43], 1)
            local_t2p_l156_cfe87aebb9_44 = _Cell(value_44)
            value_46 = local_t2p_l156_cfe87aebb9_44
            value_47 = value_46
            value_48 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_17, value_18, value_47, "Boolean", True, True)
            value_16 = value_48
        else:
            value_49 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "Boolean", True, True)
            value_50 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
            value_51 = local_t2p_l150_e87f8ce08f_2
            value_52 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_51, "disabled", True)
            value_53 = _Cell(value_52)
            value_54 = _Vector([value_53], 1)
            local_t2p_l157_50fb04dc1b_54 = _Cell(value_54)
            value_56 = local_t2p_l157_50fb04dc1b_54
            value_57 = value_56
            value_58 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_49, value_50, value_57, "Boolean", True, True)
            value_16 = value_58
        return value_16
        value_59 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_59
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_loader_src_config_entry_ts_t2p_as_05b1dedf47 = False
def fn_vendor_loader_src_config_entry_ts_t2p_as_05b1dedf47(state, local_t2p_l348_5ae7dcd2e8_0, local_t2p_l349_5e2d6d5316_1, _by_value=False) -> None:
    "Generated function: fn_vendor_loader_src_config_entry_ts_t2p_as_05b1dedf47"
    if not _by_value:
        local_t2p_l348_5ae7dcd2e8_0 = local_t2p_l348_5ae7dcd2e8_0._value if not local_t2p_l348_5ae7dcd2e8_0._state else local_t2p_l348_5ae7dcd2e8_0.get()
        local_t2p_l349_5e2d6d5316_1 = local_t2p_l349_5e2d6d5316_1._value if not local_t2p_l349_5e2d6d5316_1._state else local_t2p_l349_5e2d6d5316_1.get()
    global _linked_fn_vendor_loader_src_config_entry_ts_t2p_as_05b1dedf47, unit_02bafc4f24fa, unit_4d89f1d7a209, unit_a28d0c353178, unit_a3f5c78ce292, unit_d79bc5f7d0bd
    if not _linked_fn_vendor_loader_src_config_entry_ts_t2p_as_05b1dedf47:
        from harness._translated.units.vendor.loader.src.config.entry_b2658ad0dc.functions import part_2 as unit_02bafc4f24fa
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_vendor_loader_src_config_entry_ts_t2p_as_05b1dedf47 = True
    try:
        value_3 = local_t2p_l349_5e2d6d5316_1
        value_4 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReceiver_4778____5b296403d9(state, value_3, True)
        value_5 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_4, "fiber", True)
        local_t2p_l350_8dda48208b_5 = value_5
        value_7 = "rawConfig"
        value_8 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_7,))
        local_t2p_l351_b2d5fd1391_8 = value_8
        value_10 = local_t2p_l349_5e2d6d5316_1
        value_11 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReceiver_4778____5b296403d9(state, value_10, True)
        value_12 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_11, "options", True)
        value_13 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_12, "config", True)
        local_t2p_l352_a99d0414e6_13 = value_13
        value_15 = local_t2p_l350_8dda48208b_5
        value_16 = local_t2p_l351_b2d5fd1391_8
        value_17 = local_t2p_l352_a99d0414e6_13
        value_18 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSetKeyMode_354490____2404afdcf5(state, value_15, value_16, value_17, True, True)
        value_19 = local_t2p_l352_a99d0414e6_13
        value_20 = value_19
        value_21 = value_20
        value_22 = local_t2p_l349_5e2d6d5316_1
        value_23 = local_t2p_l348_5ae7dcd2e8_0
        value_24 = _Cell(value_23)
        def value_25(capture0):
            def invoke(argument1):
                return unit_02bafc4f24fa.fn_vendor_loader_src_config_entry_ts_t2p_as_cbc54d2831(state, capture0, _Cell(argument1))
            def clone():
                value_26 = capture0._value if not capture0._state else capture0.get()
                value_27 = _Cell(value_26)
                return value_25(value_27)
            return _Function(unit_02bafc4f24fa.fn_vendor_loader_src_config_entry_ts_t2p_as_cbc54d2831, invoke, clone, state._function_code(unit_02bafc4f24fa.fn_vendor_loader_src_config_entry_ts_t2p_as_cbc54d2831), (state, capture0,))
        value_28 = value_25(value_24)
        value_29 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_22, value_28, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_loader_src_config_entry_ts_t2p_ca_9907d1199a = False
def fn_vendor_loader_src_config_entry_ts_t2p_ca_9907d1199a(state, local_t2p_l378_4cbf8bf8ea_0, local_t2p_l379_bc5cb47596_1, local_t2p_l380_2a14d53fa9_2, local_t2p_l381_1f63369ed3_3, local_t2p_l382_eec980ca0d_4, local_t2p_l383_c3ad26a57c_5, local_t2p_l384_0b8bfe78f7_6, _by_value=False):
    "Generated function: fn_vendor_loader_src_config_entry_ts_t2p_ca_9907d1199a"
    if not _by_value:
        local_t2p_l378_4cbf8bf8ea_0 = local_t2p_l378_4cbf8bf8ea_0._value if not local_t2p_l378_4cbf8bf8ea_0._state else local_t2p_l378_4cbf8bf8ea_0.get()
        local_t2p_l379_bc5cb47596_1 = local_t2p_l379_bc5cb47596_1._value if not local_t2p_l379_bc5cb47596_1._state else local_t2p_l379_bc5cb47596_1.get()
        local_t2p_l380_2a14d53fa9_2 = local_t2p_l380_2a14d53fa9_2._value if not local_t2p_l380_2a14d53fa9_2._state else local_t2p_l380_2a14d53fa9_2.get()
        local_t2p_l381_1f63369ed3_3 = local_t2p_l381_1f63369ed3_3._value if not local_t2p_l381_1f63369ed3_3._state else local_t2p_l381_1f63369ed3_3.get()
        local_t2p_l382_eec980ca0d_4 = local_t2p_l382_eec980ca0d_4._value if not local_t2p_l382_eec980ca0d_4._state else local_t2p_l382_eec980ca0d_4.get()
        local_t2p_l384_0b8bfe78f7_6 = local_t2p_l384_0b8bfe78f7_6._value if not local_t2p_l384_0b8bfe78f7_6._state else local_t2p_l384_0b8bfe78f7_6.get()
    global _linked_fn_vendor_loader_src_config_entry_ts_t2p_ca_9907d1199a, unit_5050791fda55, unit_51fda80c043a
    if not _linked_fn_vendor_loader_src_config_entry_ts_t2p_ca_9907d1199a:
        from harness._translated.units.vendor.loader.src.config.entry_b2658ad0dc.functions import part_4 as unit_5050791fda55
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        _linked_fn_vendor_loader_src_config_entry_ts_t2p_ca_9907d1199a = True
    try:
        value_8 = local_t2p_l378_4cbf8bf8ea_0
        value_9 = _Cell(value_8)
        value_10 = local_t2p_l379_bc5cb47596_1
        value_11 = local_t2p_l380_2a14d53fa9_2
        value_12 = local_t2p_l384_0b8bfe78f7_6
        value_13 = _Cell(value_12)
        value_14 = local_t2p_l381_1f63369ed3_3
        value_15 = _Cell(value_14)
        value_16 = local_t2p_l382_eec980ca0d_4
        value_17 = _Cell(value_16)
        value_18 = local_t2p_l384_0b8bfe78f7_6
        value_19 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_18, 0.0, True)
        value_20 = unit_5050791fda55.fn_vendor_loader_src_config_entry_ts_t2p_fn_5a1e4d48bb(state, value_9, value_10, value_11, value_13, value_15, value_17, value_19, True)
        return value_20
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_loader_src_config_entry_ts_t2p_as_04d39048cd = False
def fn_vendor_loader_src_config_entry_ts_t2p_as_04d39048cd(state, local_t2p_l471_c83676c4ec_0, local_t2p_l472_0e053d156a_1, _by_value=False) -> None:
    "Generated function: fn_vendor_loader_src_config_entry_ts_t2p_as_04d39048cd"
    if not _by_value:
        local_t2p_l471_c83676c4ec_0 = local_t2p_l471_c83676c4ec_0._value if not local_t2p_l471_c83676c4ec_0._state else local_t2p_l471_c83676c4ec_0.get()
        local_t2p_l472_0e053d156a_1 = local_t2p_l472_0e053d156a_1._value if not local_t2p_l472_0e053d156a_1._state else local_t2p_l472_0e053d156a_1.get()
    global _linked_fn_vendor_loader_src_config_entry_ts_t2p_as_04d39048cd, unit_a28d0c353178, unit_f2de9e85d636
    if not _linked_fn_vendor_loader_src_config_entry_ts_t2p_as_04d39048cd:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from harness._translated.units.vendor.loader.src.config.entry_b2658ad0dc.functions import part_c as unit_f2de9e85d636
        _linked_fn_vendor_loader_src_config_entry_ts_t2p_as_04d39048cd = True
    try:
        value_3 = local_t2p_l472_0e053d156a_1
        value_4 = local_t2p_l472_0e053d156a_1
        value_5 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncValue_8697____add93f7c70(state, value_4, True)
        value_6 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncInitialize_6860___c134219cba(state, value_3, "create_4597", value_5, True)
        value_7 = local_t2p_l472_0e053d156a_1
        value_8 = local_t2p_l471_c83676c4ec_0
        value_9 = _Cell(value_8)
        def value_10(capture0):
            def invoke(argument1):
                return unit_f2de9e85d636.fn_vendor_loader_src_config_entry_ts_t2p_as_accff15084(state, capture0, _Cell(argument1))
            def clone():
                value_11 = capture0._value if not capture0._state else capture0.get()
                value_12 = _Cell(value_11)
                return value_10(value_12)
            return _Function(unit_f2de9e85d636.fn_vendor_loader_src_config_entry_ts_t2p_as_accff15084, invoke, clone, state._function_code(unit_f2de9e85d636.fn_vendor_loader_src_config_entry_ts_t2p_as_accff15084), (state, capture0,))
        value_13 = value_10(value_9)
        value_14 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_7, value_13, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_loader_src_config_entry_ts_t2p_ca_883b252076 = False
def fn_vendor_loader_src_config_entry_ts_t2p_ca_883b252076(state, local_t2p_l541_21c83f85b0_0, local_t2p_l542_38d677de85_1, local_t2p_l543_2f6cc98940_2, local_t2p_l544_4bfd037262_3, local_t2p_l545_923cc8f8e1_4, local_t2p_l546_a6850d7b55_5, _by_value=False):
    "Generated function: fn_vendor_loader_src_config_entry_ts_t2p_ca_883b252076"
    if not _by_value:
        local_t2p_l541_21c83f85b0_0 = local_t2p_l541_21c83f85b0_0._value if not local_t2p_l541_21c83f85b0_0._state else local_t2p_l541_21c83f85b0_0.get()
        local_t2p_l542_38d677de85_1 = local_t2p_l542_38d677de85_1._value if not local_t2p_l542_38d677de85_1._state else local_t2p_l542_38d677de85_1.get()
        local_t2p_l543_2f6cc98940_2 = local_t2p_l543_2f6cc98940_2._value if not local_t2p_l543_2f6cc98940_2._state else local_t2p_l543_2f6cc98940_2.get()
        local_t2p_l544_4bfd037262_3 = local_t2p_l544_4bfd037262_3._value if not local_t2p_l544_4bfd037262_3._state else local_t2p_l544_4bfd037262_3.get()
        local_t2p_l546_a6850d7b55_5 = local_t2p_l546_a6850d7b55_5._value if not local_t2p_l546_a6850d7b55_5._state else local_t2p_l546_a6850d7b55_5.get()
    global _linked_fn_vendor_loader_src_config_entry_ts_t2p_ca_883b252076, unit_40369aa6799f, unit_51fda80c043a
    if not _linked_fn_vendor_loader_src_config_entry_ts_t2p_ca_883b252076:
        from harness._translated.units.vendor.loader.src.config.entry_b2658ad0dc.functions import part_f as unit_40369aa6799f
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        _linked_fn_vendor_loader_src_config_entry_ts_t2p_ca_883b252076 = True
    try:
        value_7 = local_t2p_l541_21c83f85b0_0
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l542_38d677de85_1
        value_10 = local_t2p_l546_a6850d7b55_5
        value_11 = _Cell(value_10)
        value_12 = local_t2p_l543_2f6cc98940_2
        value_13 = _Cell(value_12)
        value_14 = local_t2p_l544_4bfd037262_3
        value_15 = _Cell(value_14)
        value_16 = local_t2p_l546_a6850d7b55_5
        value_17 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_16, 0.0, True)
        value_18 = unit_40369aa6799f.fn_vendor_loader_src_config_entry_ts_t2p_fn_d9247363cf(state, value_8, value_9, value_11, value_13, value_15, value_17, True)
        return value_18
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_loader_src_config_entry_ts_t2p_ca_276ba570db = False
def fn_vendor_loader_src_config_entry_ts_t2p_ca_276ba570db(state, local_t2p_l639_d53044111a_0, local_t2p_l640_85f8367caa_1, local_t2p_l641_85da2fe7a1_2, local_t2p_l642_998f1173c8_3, local_t2p_l643_9b82357b6d_4, _by_value=False):
    "Generated function: fn_vendor_loader_src_config_entry_ts_t2p_ca_276ba570db"
    if not _by_value:
        local_t2p_l639_d53044111a_0 = local_t2p_l639_d53044111a_0._value if not local_t2p_l639_d53044111a_0._state else local_t2p_l639_d53044111a_0.get()
        local_t2p_l640_85f8367caa_1 = local_t2p_l640_85f8367caa_1._value if not local_t2p_l640_85f8367caa_1._state else local_t2p_l640_85f8367caa_1.get()
        local_t2p_l641_85da2fe7a1_2 = local_t2p_l641_85da2fe7a1_2._value if not local_t2p_l641_85da2fe7a1_2._state else local_t2p_l641_85da2fe7a1_2.get()
        local_t2p_l643_9b82357b6d_4 = local_t2p_l643_9b82357b6d_4._value if not local_t2p_l643_9b82357b6d_4._state else local_t2p_l643_9b82357b6d_4.get()
    global _linked_fn_vendor_loader_src_config_entry_ts_t2p_ca_276ba570db, unit_51fda80c043a, unit_f2de9e85d636
    if not _linked_fn_vendor_loader_src_config_entry_ts_t2p_ca_276ba570db:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from harness._translated.units.vendor.loader.src.config.entry_b2658ad0dc.functions import part_c as unit_f2de9e85d636
        _linked_fn_vendor_loader_src_config_entry_ts_t2p_ca_276ba570db = True
    try:
        value_6 = local_t2p_l639_d53044111a_0
        value_7 = _Cell(value_6)
        value_8 = local_t2p_l643_9b82357b6d_4
        value_9 = _Cell(value_8)
        value_10 = local_t2p_l640_85f8367caa_1
        value_11 = _Cell(value_10)
        value_12 = local_t2p_l641_85da2fe7a1_2
        value_13 = _Cell(value_12)
        value_14 = local_t2p_l643_9b82357b6d_4
        value_15 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_14, 0.0, True)
        value_16 = unit_f2de9e85d636.fn_vendor_loader_src_config_entry_ts_t2p_fn_242479cf8f(state, value_7, value_9, value_11, value_13, value_15, True)
        return value_16
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_loader_src_config_entry_ts_t2p_as_67fa368a30 = False
def fn_vendor_loader_src_config_entry_ts_t2p_as_67fa368a30(state, local_t2p_l768_78a200b398_0, local_t2p_l769_9461ad846f_1, _by_value=False) -> None:
    "Generated function: fn_vendor_loader_src_config_entry_ts_t2p_as_67fa368a30"
    if not _by_value:
        local_t2p_l768_78a200b398_0 = local_t2p_l768_78a200b398_0._value if not local_t2p_l768_78a200b398_0._state else local_t2p_l768_78a200b398_0.get()
        local_t2p_l769_9461ad846f_1 = local_t2p_l769_9461ad846f_1._value if not local_t2p_l769_9461ad846f_1._state else local_t2p_l769_9461ad846f_1.get()
    global _linked_fn_vendor_loader_src_config_entry_ts_t2p_as_67fa368a30, unit_a28d0c353178, unit_fab99a42d54c
    if not _linked_fn_vendor_loader_src_config_entry_ts_t2p_as_67fa368a30:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from harness._translated.units.vendor.loader.src.config.entry_b2658ad0dc.functions import part_7 as unit_fab99a42d54c
        _linked_fn_vendor_loader_src_config_entry_ts_t2p_as_67fa368a30 = True
    try:
        value_3 = local_t2p_l769_9461ad846f_1
        value_4 = local_t2p_l768_78a200b398_0
        value_5 = _Cell(value_4)
        def value_6(capture0):
            def invoke(argument1):
                return unit_fab99a42d54c.fn_vendor_loader_src_config_entry_ts_t2p_as_0716c3659a(state, capture0, _Cell(argument1))
            def clone():
                value_7 = capture0._value if not capture0._state else capture0.get()
                value_8 = _Cell(value_7)
                return value_6(value_8)
            return _Function(unit_fab99a42d54c.fn_vendor_loader_src_config_entry_ts_t2p_as_0716c3659a, invoke, clone, state._function_code(unit_fab99a42d54c.fn_vendor_loader_src_config_entry_ts_t2p_as_0716c3659a), (state, capture0,))
        value_9 = value_6(value_5)
        value_10 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncLeave_14039____2c311d4235(state, value_3, value_9, 0.0, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_loader_src_config_entry_ts_t2p_ex_cc0390d649 = False
def fn_vendor_loader_src_config_entry_ts_t2p_ex_cc0390d649(state):
    "Generated function: fn_vendor_loader_src_config_entry_ts_t2p_ex_cc0390d649"
    global _linked_fn_vendor_loader_src_config_entry_ts_t2p_ex_cc0390d649, unit_74c57addc6ff
    if not _linked_fn_vendor_loader_src_config_entry_ts_t2p_ex_cc0390d649:
        from harness._translated.units.vendor.loader.src.config import entry_b2658ad0dc as unit_74c57addc6ff
        _linked_fn_vendor_loader_src_config_entry_ts_t2p_ex_cc0390d649 = True
    _leaf_result = None
    value_1 = state.global_vendor_loader_src_config_entry_ts_Entry__e5ad9c4023
    value_1 = value_1._value if not value_1._state else value_1.get()
    _leaf_result = value_1
    return _leaf_result
