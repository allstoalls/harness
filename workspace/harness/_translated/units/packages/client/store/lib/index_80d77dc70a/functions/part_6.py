# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from harness._translated._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _leave, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from harness._translated import _values as _storage
_linked_fn_packages_client_store_lib_index_js_t2p_f_f854efb356 = False
def fn_packages_client_store_lib_index_js_t2p_f_f854efb356(state, local_t2p_l320_011cf9de93_0, local_t2p_l321_fbd27d887b_1, local_t2p_l322_de35ee4485_2, local_t2p_l323_ed570822ba_3, local_t2p_l324_b4cf9a5979_4, _by_value=False):
    "Generated function: fn_packages_client_store_lib_index_js_t2p_f_f854efb356"
    if not _by_value:
        local_t2p_l320_011cf9de93_0 = local_t2p_l320_011cf9de93_0._value if not local_t2p_l320_011cf9de93_0._state else local_t2p_l320_011cf9de93_0.get()
        local_t2p_l321_fbd27d887b_1 = local_t2p_l321_fbd27d887b_1._value if not local_t2p_l321_fbd27d887b_1._state else local_t2p_l321_fbd27d887b_1.get()
    global _linked_fn_packages_client_store_lib_index_js_t2p_f_f854efb356, unit_51fda80c043a, unit_7b3fe7ddb961, unit_a28d0c353178, unit_ac2a4879f67a, unit_d79bc5f7d0bd
    if not _linked_fn_packages_client_store_lib_index_js_t2p_f_f854efb356:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_packages_client_store_lib_index_js_t2p_f_f854efb356 = True
    try:
        value_6 = local_t2p_l320_011cf9de93_0
        value_7 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_6, True)
        local_t2p_l325_70cef00322_7 = value_7
        value_9 = local_t2p_l325_70cef00322_7
        value_10 = "delete"
        value_11 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_10,))
        value_12 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_9, value_11, True)
        local_t2p_l326_c078a6d1d4_12 = value_12
        value_14 = local_t2p_l325_70cef00322_7
        value_15 = local_t2p_l326_c078a6d1d4_12
        value_16 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_14, value_15, True)
        local_t2p_l327_e6eb69a503_16 = value_16
        value_18 = local_t2p_l327_e6eb69a503_16
        value_19 = local_t2p_l325_70cef00322_7
        value_20 = local_t2p_l326_c078a6d1d4_12
        value_21 = local_t2p_l321_fbd27d887b_1
        value_22 = _Cell(value_21)
        value_23 = _Vector([value_22], 1)
        local_t2p_l328_670452ffce_23 = _Cell(value_23)
        value_25 = local_t2p_l328_670452ffce_23
        value_26 = value_25
        value_27 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_18, value_19, value_20, value_26, True)
        value_28 = value_27
        value_29 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_29
        return None
    except _Return as returned:
        return returned.value

_linked_fn_packages_client_store_lib_index_js_t2p_c_52f3edef52 = False
def fn_packages_client_store_lib_index_js_t2p_c_52f3edef52(state, local_t2p_l357_942e417ea2_0, local_t2p_l358_0a0b7adb78_1, local_t2p_l359_4d42653e51_2, local_t2p_l360_0fb3d2e78f_3, local_t2p_l361_5f6d7b4964_4, _by_value=False):
    "Generated function: fn_packages_client_store_lib_index_js_t2p_c_52f3edef52"
    if not _by_value:
        local_t2p_l357_942e417ea2_0 = local_t2p_l357_942e417ea2_0._value if not local_t2p_l357_942e417ea2_0._state else local_t2p_l357_942e417ea2_0.get()
        local_t2p_l358_0a0b7adb78_1 = local_t2p_l358_0a0b7adb78_1._value if not local_t2p_l358_0a0b7adb78_1._state else local_t2p_l358_0a0b7adb78_1.get()
        local_t2p_l359_4d42653e51_2 = local_t2p_l359_4d42653e51_2._value if not local_t2p_l359_4d42653e51_2._state else local_t2p_l359_4d42653e51_2.get()
        local_t2p_l361_5f6d7b4964_4 = local_t2p_l361_5f6d7b4964_4._value if not local_t2p_l361_5f6d7b4964_4._state else local_t2p_l361_5f6d7b4964_4.get()
    global _linked_fn_packages_client_store_lib_index_js_t2p_c_52f3edef52, unit_f6e44bf2cef1
    if not _linked_fn_packages_client_store_lib_index_js_t2p_c_52f3edef52:
        from harness._translated.units.packages.client.store.lib.index_80d77dc70a.functions import part_8 as unit_f6e44bf2cef1
        _linked_fn_packages_client_store_lib_index_js_t2p_c_52f3edef52 = True
    try:
        value_6 = local_t2p_l357_942e417ea2_0
        value_7 = local_t2p_l361_5f6d7b4964_4
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l358_0a0b7adb78_1
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l359_4d42653e51_2
        value_12 = _Cell(value_11)
        value_13 = unit_f6e44bf2cef1.fn_packages_client_store_lib_index_js_t2p_f_be88e0ca3c(state, value_6, value_8, value_10, value_12, True)
        return value_13
        return None
    except _Return as returned:
        return returned.value

_linked_fn_packages_client_store_lib_index_js_t2p_f_7c03a887f0 = False
def fn_packages_client_store_lib_index_js_t2p_f_7c03a887f0(state, local_t2p_l384_0b8bfe78f7_0, local_t2p_l385_56d5c46ce1_1, local_t2p_l386_24bcf44e94_2, local_t2p_l387_4172b1a838_3, local_t2p_l388_6f31287587_4, _by_value=False):
    "Generated function: fn_packages_client_store_lib_index_js_t2p_f_7c03a887f0"
    if not _by_value:
        local_t2p_l384_0b8bfe78f7_0 = local_t2p_l384_0b8bfe78f7_0._value if not local_t2p_l384_0b8bfe78f7_0._state else local_t2p_l384_0b8bfe78f7_0.get()
        local_t2p_l388_6f31287587_4 = local_t2p_l388_6f31287587_4._value if not local_t2p_l388_6f31287587_4._state else local_t2p_l388_6f31287587_4.get()
    global _linked_fn_packages_client_store_lib_index_js_t2p_f_7c03a887f0, unit_014911dcc996, unit_51fda80c043a, unit_59687d4ca41b, unit_5f1acd6a945c, unit_7b3fe7ddb961, unit_978244ecfe9e, unit_a28d0c353178, unit_ac2a4879f67a, unit_d79bc5f7d0bd
    if not _linked_fn_packages_client_store_lib_index_js_t2p_f_7c03a887f0:
        from pcc_npm_immer.units.dist import immer_de4d652390 as unit_014911dcc996
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from harness._translated.units.packages.client.store.lib.index_80d77dc70a.functions import part_0 as unit_59687d4ca41b
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_packages_client_store_lib_index_js_t2p_f_7c03a887f0 = True
    try:
        value_6 = local_t2p_l384_0b8bfe78f7_0
        value_7 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_6, True)
        local_t2p_l389_3da7494dc8_7 = value_7
        value_9 = local_t2p_l389_3da7494dc8_7
        value_10 = "setState"
        value_11 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_10,))
        value_12 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_9, value_11, True)
        local_t2p_l390_a7b6cdc305_12 = value_12
        value_14 = local_t2p_l389_3da7494dc8_7
        value_15 = local_t2p_l390_a7b6cdc305_12
        value_16 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_14, value_15, True)
        local_t2p_l391_0a6d4143c5_16 = value_16
        value_18 = local_t2p_l391_0a6d4143c5_16
        value_19 = local_t2p_l389_3da7494dc8_7
        value_20 = local_t2p_l390_a7b6cdc305_12
        value_21 = state.global____npm_cache_packages_77ff974cddf37ce0f2_7ecbc2fbd6
        value_21 = value_21._value if not value_21._state else value_21.get()
        value_22 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleReadImp_0de124bd2a(state, value_21, "produce", "produce", True)
        value_23 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_24 = local_t2p_l384_0b8bfe78f7_0
        value_25 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_24, True)
        local_t2p_l392_0156687b58_25 = value_25
        value_27 = local_t2p_l392_0156687b58_25
        value_28 = "getState"
        value_29 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_28,))
        value_30 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_27, value_29, True)
        local_t2p_l393_684f42a4bb_30 = value_30
        value_32 = local_t2p_l392_0156687b58_25
        value_33 = local_t2p_l393_684f42a4bb_30
        value_34 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_32, value_33, True)
        local_t2p_l394_ee865972b1_34 = value_34
        value_36 = local_t2p_l394_ee865972b1_34
        value_37 = local_t2p_l392_0156687b58_25
        value_38 = local_t2p_l393_684f42a4bb_30
        value_39 = _Vector([], 0)
        local_t2p_l395_a63f6b0a08_39 = _Cell(value_39)
        value_41 = local_t2p_l395_a63f6b0a08_39
        value_42 = value_41
        value_43 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_36, value_37, value_38, value_42, True)
        value_44 = value_43
        value_45 = _Cell(value_44)
        value_46 = local_t2p_l388_6f31287587_4
        value_47 = _Cell(value_46)
        def value_48(capture0):
            def invoke(argument1, argument2, argument3, argument4):
                return unit_59687d4ca41b.fn_packages_client_store_lib_index_js_t2p_c_f6c8de40b8(state, capture0, _Cell(argument1), _Cell(argument2), _Cell(argument3), _Cell(argument4))
            def clone():
                value_49 = capture0._value if not capture0._state else capture0.get()
                value_50 = _storage._copy_e18b50ad06c684(value_49, True)
                value_51 = _Cell(value_50)
                return value_48(value_51)
            return _Function(unit_59687d4ca41b.fn_packages_client_store_lib_index_js_t2p_c_f6c8de40b8, invoke, clone, state._function_code(unit_59687d4ca41b.fn_packages_client_store_lib_index_js_t2p_c_f6c8de40b8), (state, capture0,))
        value_52 = value_48(value_47)
        value_53 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, "", 1.0, "(draft) => {\n\t\t\t\tmutator(draft);\n\t\t\t}", False, True, value_52, True)
        value_54 = _Cell(value_53)
        value_55 = _Vector([value_45, value_54], 2)
        local_t2p_l396_9ca710b6bd_55 = _Cell(value_55)
        value_57 = local_t2p_l396_9ca710b6bd_55
        value_58 = value_57
        value_59 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_22, value_23, value_58, "produce", True, True)
        value_60 = _Cell(value_59)
        value_61 = True
        value_62 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_61,))
        value_63 = _Cell(value_62)
        value_64 = _Vector([value_60, value_63], 2)
        local_t2p_l397_42544d1d8d_64 = _Cell(value_64)
        value_66 = local_t2p_l397_42544d1d8d_64
        value_67 = value_66
        value_68 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_18, value_19, value_20, value_67, True)
        value_69 = value_68
        value_70 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_70
        return None
    except _Return as returned:
        return returned.value

_linked_fn_packages_client_store_lib_index_js_t2p_c_1a2d69fb7c = False
def fn_packages_client_store_lib_index_js_t2p_c_1a2d69fb7c(state, local_t2p_l398_6356d2a8f4_0, local_t2p_l399_3667e9a70a_1, local_t2p_l400_502dc902b0_2, local_t2p_l401_708029a851_3, local_t2p_l402_f15f260e94_4, _by_value=False):
    "Generated function: fn_packages_client_store_lib_index_js_t2p_c_1a2d69fb7c"
    if not _by_value:
        local_t2p_l398_6356d2a8f4_0 = local_t2p_l398_6356d2a8f4_0._value if not local_t2p_l398_6356d2a8f4_0._state else local_t2p_l398_6356d2a8f4_0.get()
        local_t2p_l399_3667e9a70a_1 = local_t2p_l399_3667e9a70a_1._value if not local_t2p_l399_3667e9a70a_1._state else local_t2p_l399_3667e9a70a_1.get()
        local_t2p_l400_502dc902b0_2 = local_t2p_l400_502dc902b0_2._value if not local_t2p_l400_502dc902b0_2._state else local_t2p_l400_502dc902b0_2.get()
        local_t2p_l402_f15f260e94_4 = local_t2p_l402_f15f260e94_4._value if not local_t2p_l402_f15f260e94_4._state else local_t2p_l402_f15f260e94_4.get()
    global _linked_fn_packages_client_store_lib_index_js_t2p_c_1a2d69fb7c, unit_51fda80c043a
    if not _linked_fn_packages_client_store_lib_index_js_t2p_c_1a2d69fb7c:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        _linked_fn_packages_client_store_lib_index_js_t2p_c_1a2d69fb7c = True
    try:
        value_6 = local_t2p_l398_6356d2a8f4_0
        value_7 = local_t2p_l402_f15f260e94_4
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l399_3667e9a70a_1
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l400_502dc902b0_2
        value_12 = _Cell(value_11)
        value_13 = local_t2p_l402_f15f260e94_4
        value_14 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_13, 0.0, True)
        value_15 = fn_packages_client_store_lib_index_js_t2p_f_7c03a887f0(state, value_6, value_8, value_10, value_12, value_14, True)
        return value_15
        return None
    except _Return as returned:
        return returned.value

_linked_fn_packages_client_store_lib_index_js_t2p_c_93aac8f7f0 = False
def fn_packages_client_store_lib_index_js_t2p_c_93aac8f7f0(state, local_t2p_l551_4aa9d21e64_0, local_t2p_l552_26016538c9_1, local_t2p_l553_2a47907632_2, local_t2p_l554_0f472eb6b2_3, local_t2p_l555_dfdcbc3755_4, _by_value=False):
    "Generated function: fn_packages_client_store_lib_index_js_t2p_c_93aac8f7f0"
    if not _by_value:
        local_t2p_l551_4aa9d21e64_0 = local_t2p_l551_4aa9d21e64_0._value if not local_t2p_l551_4aa9d21e64_0._state else local_t2p_l551_4aa9d21e64_0.get()
        local_t2p_l552_26016538c9_1 = local_t2p_l552_26016538c9_1._value if not local_t2p_l552_26016538c9_1._state else local_t2p_l552_26016538c9_1.get()
        local_t2p_l553_2a47907632_2 = local_t2p_l553_2a47907632_2._value if not local_t2p_l553_2a47907632_2._state else local_t2p_l553_2a47907632_2.get()
        local_t2p_l554_0f472eb6b2_3 = local_t2p_l554_0f472eb6b2_3._value if not local_t2p_l554_0f472eb6b2_3._state else local_t2p_l554_0f472eb6b2_3.get()
        local_t2p_l555_dfdcbc3755_4 = local_t2p_l555_dfdcbc3755_4._value if not local_t2p_l555_dfdcbc3755_4._state else local_t2p_l555_dfdcbc3755_4.get()
    global _linked_fn_packages_client_store_lib_index_js_t2p_c_93aac8f7f0, unit_51fda80c043a, unit_fef7d2b06412
    if not _linked_fn_packages_client_store_lib_index_js_t2p_c_93aac8f7f0:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from harness._translated.units.packages.client.store.lib.index_80d77dc70a.functions import part_2 as unit_fef7d2b06412
        _linked_fn_packages_client_store_lib_index_js_t2p_c_93aac8f7f0 = True
    try:
        value_6 = local_t2p_l551_4aa9d21e64_0
        value_7 = local_t2p_l555_dfdcbc3755_4
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l552_26016538c9_1
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l553_2a47907632_2
        value_12 = _Cell(value_11)
        value_13 = local_t2p_l554_0f472eb6b2_3
        value_14 = _Cell(value_13)
        value_15 = local_t2p_l555_dfdcbc3755_4
        value_16 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_15, 0.0, True)
        value_17 = unit_fef7d2b06412.fn_packages_client_store_lib_index_js_t2p_f_92fcba791f(state, value_6, value_8, value_10, value_12, value_14, value_16, True)
        return value_17
        return None
    except _Return as returned:
        return returned.value
