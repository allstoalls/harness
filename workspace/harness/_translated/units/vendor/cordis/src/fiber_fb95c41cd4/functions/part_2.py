# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from harness._translated._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _leave, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from harness._translated import _values as _storage
_linked_fn_vendor_cordis_src_fiber_ts_t2p_async_158_f0048b09c1 = False
def fn_vendor_cordis_src_fiber_ts_t2p_async_158_f0048b09c1(state, local_t2p_l377_3c3776ac74_0, local_t2p_l378_4cbf8bf8ea_1, local_t2p_l379_bc5cb47596_2, local_t2p_l380_2a14d53fa9_3, local_t2p_l381_1f63369ed3_4, local_t2p_l382_eec980ca0d_5, local_t2p_l383_c3ad26a57c_6, _by_value=False) -> None:
    "Generated function: fn_vendor_cordis_src_fiber_ts_t2p_async_158_f0048b09c1"
    if not _by_value:
        local_t2p_l383_c3ad26a57c_6 = local_t2p_l383_c3ad26a57c_6._value if not local_t2p_l383_c3ad26a57c_6._state else local_t2p_l383_c3ad26a57c_6.get()
    global _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_158_f0048b09c1, unit_a28d0c353178, unit_d79bc5f7d0bd
    if not _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_158_f0048b09c1:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_158_f0048b09c1 = True
    try:
        value_8 = local_t2p_l383_c3ad26a57c_6
        value_9 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_10 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReturn_13797____5118ba0995(state, value_8, value_9, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_cordis_src_fiber_ts_t2p_async_158_c0c8abb275 = False
def fn_vendor_cordis_src_fiber_ts_t2p_async_158_c0c8abb275(state, local_t2p_l491_126243e8fb_0, local_t2p_l492_e3178678e3_1, local_t2p_l493_fa8f39ed4f_2, local_t2p_l494_ab787e6efb_3, local_t2p_l495_67f356c5ec_4, local_t2p_l496_5b2a6fdfe1_5, local_t2p_l497_ae6655a79d_6, _by_value=False) -> None:
    "Generated function: fn_vendor_cordis_src_fiber_ts_t2p_async_158_c0c8abb275"
    if not _by_value:
        local_t2p_l491_126243e8fb_0 = local_t2p_l491_126243e8fb_0._value if not local_t2p_l491_126243e8fb_0._state else local_t2p_l491_126243e8fb_0.get()
        local_t2p_l492_e3178678e3_1 = local_t2p_l492_e3178678e3_1._value if not local_t2p_l492_e3178678e3_1._state else local_t2p_l492_e3178678e3_1.get()
        local_t2p_l493_fa8f39ed4f_2 = local_t2p_l493_fa8f39ed4f_2._value if not local_t2p_l493_fa8f39ed4f_2._state else local_t2p_l493_fa8f39ed4f_2.get()
        local_t2p_l494_ab787e6efb_3 = local_t2p_l494_ab787e6efb_3._value if not local_t2p_l494_ab787e6efb_3._state else local_t2p_l494_ab787e6efb_3.get()
        local_t2p_l495_67f356c5ec_4 = local_t2p_l495_67f356c5ec_4._value if not local_t2p_l495_67f356c5ec_4._state else local_t2p_l495_67f356c5ec_4.get()
        local_t2p_l496_5b2a6fdfe1_5 = local_t2p_l496_5b2a6fdfe1_5._value if not local_t2p_l496_5b2a6fdfe1_5._state else local_t2p_l496_5b2a6fdfe1_5.get()
        local_t2p_l497_ae6655a79d_6 = local_t2p_l497_ae6655a79d_6._value if not local_t2p_l497_ae6655a79d_6._state else local_t2p_l497_ae6655a79d_6.get()
    global _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_158_c0c8abb275, unit_5bbac5f8a3a6, unit_a28d0c353178
    if not _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_158_c0c8abb275:
        from harness._translated.units.vendor.cordis.src.fiber_fb95c41cd4.functions import part_a as unit_5bbac5f8a3a6
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_158_c0c8abb275 = True
    try:
        value_8 = local_t2p_l497_ae6655a79d_6
        value_9 = local_t2p_l497_ae6655a79d_6
        value_10 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncValue_8697____add93f7c70(state, value_9, True)
        value_11 = local_t2p_l491_126243e8fb_0
        value_12 = _Cell(value_11)
        value_13 = local_t2p_l492_e3178678e3_1
        value_14 = _Cell(value_13)
        value_15 = local_t2p_l493_fa8f39ed4f_2
        value_16 = _Cell(value_15)
        value_17 = local_t2p_l494_ab787e6efb_3
        value_18 = _Cell(value_17)
        value_19 = local_t2p_l495_67f356c5ec_4
        value_20 = _Cell(value_19)
        value_21 = local_t2p_l496_5b2a6fdfe1_5
        value_22 = _Cell(value_21)
        def value_23(capture0, capture1, capture2, capture3, capture4, capture5):
            def invoke(argument6):
                return unit_5bbac5f8a3a6.fn_vendor_cordis_src_fiber_ts_t2p_async_158_6003cfc35c(state, capture0, capture1, capture2, capture3, capture4, capture5, _Cell(argument6))
            def clone():
                value_24 = capture0._value if not capture0._state else capture0.get()
                value_25 = _storage._copy_e18b50ad06c684(value_24, True)
                value_26 = _Cell(value_25)
                value_27 = capture1._value if not capture1._state else capture1.get()
                value_28 = _Cell(value_27)
                value_29 = capture2._value if not capture2._state else capture2.get()
                value_30 = _storage._copy_e18b50ad06c684(value_29, True)
                value_31 = _Cell(value_30)
                value_32 = capture3._value if not capture3._state else capture3.get()
                value_33 = _Cell(value_32)
                value_34 = capture4._value if not capture4._state else capture4.get()
                value_35 = _Cell(value_34)
                value_36 = capture5._value if not capture5._state else capture5.get()
                value_37 = _Cell(value_36)
                return value_23(value_26, value_28, value_31, value_33, value_35, value_37)
            return _Function(unit_5bbac5f8a3a6.fn_vendor_cordis_src_fiber_ts_t2p_async_158_6003cfc35c, invoke, clone, state._function_code(unit_5bbac5f8a3a6.fn_vendor_cordis_src_fiber_ts_t2p_async_158_6003cfc35c), (state, capture0, capture1, capture2, capture3, capture4, capture5,))
        value_38 = value_23(value_12, value_14, value_16, value_18, value_20, value_22)
        value_39 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncAwait_22052____83b990f849(state, value_8, value_10, value_38, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_cordis_src_fiber_ts_t2p_call_vend_66ecf02c5a = False
def fn_vendor_cordis_src_fiber_ts_t2p_call_vend_66ecf02c5a(state, local_t2p_l590_c8a82b8591_0, local_t2p_l591_f4ccb114d8_1, local_t2p_l592_8741627745_2, local_t2p_l593_49880a0aff_3, _by_value=False):
    "Generated function: fn_vendor_cordis_src_fiber_ts_t2p_call_vend_66ecf02c5a"
    if not _by_value:
        local_t2p_l590_c8a82b8591_0 = local_t2p_l590_c8a82b8591_0._value if not local_t2p_l590_c8a82b8591_0._state else local_t2p_l590_c8a82b8591_0.get()
        local_t2p_l591_f4ccb114d8_1 = local_t2p_l591_f4ccb114d8_1._value if not local_t2p_l591_f4ccb114d8_1._state else local_t2p_l591_f4ccb114d8_1.get()
        local_t2p_l593_49880a0aff_3 = local_t2p_l593_49880a0aff_3._value if not local_t2p_l593_49880a0aff_3._state else local_t2p_l593_49880a0aff_3.get()
    global _linked_fn_vendor_cordis_src_fiber_ts_t2p_call_vend_66ecf02c5a, unit_514c3ba0a3be, unit_51fda80c043a
    if not _linked_fn_vendor_cordis_src_fiber_ts_t2p_call_vend_66ecf02c5a:
        from harness._translated.units.vendor.cordis.src.fiber_fb95c41cd4.functions import part_8 as unit_514c3ba0a3be
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        _linked_fn_vendor_cordis_src_fiber_ts_t2p_call_vend_66ecf02c5a = True
    try:
        value_5 = local_t2p_l591_f4ccb114d8_1
        value_6 = _Cell(value_5)
        value_7 = local_t2p_l593_49880a0aff_3
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l590_c8a82b8591_0
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l593_49880a0aff_3
        value_12 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_11, 0.0, True)
        value_13 = unit_514c3ba0a3be.fn_vendor_cordis_src_fiber_ts_runDisposable_91451b51e5(state, value_6, value_8, value_10, value_12, True)
        return value_13
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_cordis_src_fiber_ts_t2p_fn_19387__7440126226 = False
def fn_vendor_cordis_src_fiber_ts_t2p_fn_19387__7440126226(state, local_t2p_l782_9fb05ece17_0, local_t2p_l783_2669cbf378_1, local_t2p_l784_c1f4f6aa18_2, local_t2p_l785_e1d90031cb_3, local_t2p_l786_6ad99cade3_4, local_t2p_l787_046bc2e8f1_5, local_t2p_l788_cc7389185a_6, _by_value=False):
    "Generated function: fn_vendor_cordis_src_fiber_ts_t2p_fn_19387__7440126226"
    if not _by_value:
        local_t2p_l783_2669cbf378_1 = local_t2p_l783_2669cbf378_1._value if not local_t2p_l783_2669cbf378_1._state else local_t2p_l783_2669cbf378_1.get()
        local_t2p_l784_c1f4f6aa18_2 = local_t2p_l784_c1f4f6aa18_2._value if not local_t2p_l784_c1f4f6aa18_2._state else local_t2p_l784_c1f4f6aa18_2.get()
        local_t2p_l785_e1d90031cb_3 = local_t2p_l785_e1d90031cb_3._value if not local_t2p_l785_e1d90031cb_3._state else local_t2p_l785_e1d90031cb_3.get()
    global _linked_fn_vendor_cordis_src_fiber_ts_t2p_fn_19387__7440126226, unit_978244ecfe9e, unit_9cf40e83cb9a, unit_a28d0c353178, unit_a3f5c78ce292, unit_c5fed1039dd5, unit_d79bc5f7d0bd
    if not _linked_fn_vendor_cordis_src_fiber_ts_t2p_fn_19387__7440126226:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_vendor_cordis_src_fiber_ts_t2p_fn_19387__7440126226 = True
    try:
        value_8 = local_t2p_l784_c1f4f6aa18_2
        value_9 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_8, True)
        value_10 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_11 = _Vector([], 0)
        local_t2p_l789_b9b5eeef75_11 = _Cell(value_11)
        value_13 = local_t2p_l789_b9b5eeef75_11
        value_14 = value_13
        value_15 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_9, value_10, value_14, "removeWrapper", True, True)
        value_16 = local_t2p_l783_2669cbf378_1
        value_17 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_16, True)
        value_18 = local_t2p_l785_e1d90031cb_3
        value_19 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_18, True)
        value_20 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_17, value_19, True)
        value_21 = value_20
        value_22 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_21,))
        value_23 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_22, True)
        if value_23:
            value_24 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "undefined", True, True)
            local_t2p_l790_c854a6275b_24 = value_24
            value_26 = local_t2p_l783_2669cbf378_1
            value_27 = local_t2p_l790_c854a6275b_24
            value_28 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_26, value_27, True)
            value_29 = local_t2p_l790_c854a6275b_24
            value_30 = value_29
            value_31 = value_30
        else:
            pass
        value_32 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_32
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_cordis_src_fiber_ts_t2p_method_22_32d6306cb7 = False
def fn_vendor_cordis_src_fiber_ts_t2p_method_22_32d6306cb7(state, local_t2p_l1145_410750a4d8_0, local_t2p_l1146_cfff42b6f7_1, local_t2p_l1147_0f0441cc3f_2, _by_value=False):
    "Generated function: fn_vendor_cordis_src_fiber_ts_t2p_method_22_32d6306cb7"
    if not _by_value:
        local_t2p_l1146_cfff42b6f7_1 = local_t2p_l1146_cfff42b6f7_1._value if not local_t2p_l1146_cfff42b6f7_1._state else local_t2p_l1146_cfff42b6f7_1.get()
        local_t2p_l1147_0f0441cc3f_2 = local_t2p_l1147_0f0441cc3f_2._value if not local_t2p_l1147_0f0441cc3f_2._state else local_t2p_l1147_0f0441cc3f_2.get()
    global _linked_fn_vendor_cordis_src_fiber_ts_t2p_method_22_32d6306cb7, unit_3d0c4d3b503e, unit_4d89f1d7a209, unit_51fda80c043a, unit_7b3fe7ddb961, unit_978244ecfe9e, unit_9cf40e83cb9a, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_c5fed1039dd5, unit_d79bc5f7d0bd, unit_fa6768f26563
    if not _linked_fn_vendor_cordis_src_fiber_ts_t2p_method_22_32d6306cb7:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_vendor_cordis_src_fiber_ts_t2p_method_22_32d6306cb7 = True
    try:
        value_4 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "oldState", False, True)
        local_t2p_l1148_47a2de92d5_4 = value_4
        value_6 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "wasReady", False, True)
        local_t2p_l1149_9821e3a5c3_6 = value_6
        value_8 = local_t2p_l1148_47a2de92d5_4
        value_9 = local_t2p_l1146_cfff42b6f7_1
        value_10 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_9, "state", True)
        value_11 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_8, value_10, True)
        value_12 = local_t2p_l1149_9821e3a5c3_6
        value_13 = local_t2p_l1146_cfff42b6f7_1
        value_14 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_13, "isReady", True)
        value_15 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_12, value_14, True)
        value_16 = local_t2p_l1146_cfff42b6f7_1
        local_t2p_l1150_5c304d2740_16 = value_16
        value_18 = "state"
        value_19 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_18,))
        local_t2p_l1151_df4acaaa09_19 = value_19
        value_21 = local_t2p_l1147_0f0441cc3f_2
        value_22 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_23 = _Vector([], 0)
        local_t2p_l1152_98e9b8f484_23 = _Cell(value_23)
        value_25 = local_t2p_l1152_98e9b8f484_23
        value_26 = value_25
        value_27 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_21, value_22, value_26, "callback", True, True)
        local_t2p_l1153_6cd3bb7472_27 = value_27
        value_29 = local_t2p_l1153_6cd3bb7472_27
        value_30 = value_29.tag
        value_31 = value_30 == 0
        value_32 = value_31
        if not value_31:
            value_33 = local_t2p_l1153_6cd3bb7472_27
            value_34 = value_33.tag
            value_35 = value_34 == 1
            value_32 = value_35
        if value_32:
            value_37 = local_t2p_l1146_cfff42b6f7_1
            local_t2p_l1154_e0e91b4285_37 = value_37
            value_39 = local_t2p_l1154_e0e91b4285_37
            value_40 = "_getState"
            value_41 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_40,))
            value_42 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_39, value_41, True)
            local_t2p_l1155_4e1c5f6b6a_42 = value_42
            value_44 = local_t2p_l1154_e0e91b4285_37
            value_45 = local_t2p_l1155_4e1c5f6b6a_42
            value_46 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_44, value_45, True)
            local_t2p_l1156_b2736ff5fa_46 = value_46
            value_48 = local_t2p_l1156_b2736ff5fa_46
            value_49 = local_t2p_l1154_e0e91b4285_37
            value_50 = local_t2p_l1155_4e1c5f6b6a_42
            def value_51():
                nonlocal local_t2p_l1146_cfff42b6f7_1, local_t2p_l1147_0f0441cc3f_2
                value_52 = _Vector([], 0)
                local_t2p_l1157_6c11c070c5_52 = _Cell(value_52)
                value_54 = local_t2p_l1157_6c11c070c5_52
                value_55 = value_54
                return value_55
            value_56 = value_51()
            value_57 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_48, value_49, value_50, value_56, True)
            value_58 = value_57
            value_36 = value_58
        else:
            value_59 = local_t2p_l1153_6cd3bb7472_27
            value_36 = value_59
        value_60 = value_36
        local_t2p_l1158_8d21511e14_60 = value_60
        value_62 = local_t2p_l1150_5c304d2740_16
        value_63 = local_t2p_l1151_df4acaaa09_19
        value_64 = local_t2p_l1158_8d21511e14_60
        value_65 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSetKeyMode_354490____2404afdcf5(state, value_62, value_63, value_64, True, True)
        value_66 = local_t2p_l1158_8d21511e14_60
        value_67 = value_66
        value_68 = value_67
        value_69 = local_t2p_l1148_47a2de92d5_4
        value_70 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_69, True)
        value_71 = local_t2p_l1146_cfff42b6f7_1
        value_72 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_71, "state", True)
        value_73 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_70, value_72, True)
        value_74 = value_73
        value_75 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_74,))
        value_76 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_75, True)
        if value_76:
            value_77 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
            raise _Return(value_77)
        else:
            pass
        value_78 = local_t2p_l1146_cfff42b6f7_1
        value_79 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_78, "state", True)
        value_80 = 5.0
        value_81 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_80,))
        value_82 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_79, value_81, True)
        value_83 = value_82
        value_84 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_83,))
        value_85 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_84, True)
        if value_85:
            value_86 = local_t2p_l1146_cfff42b6f7_1
            value_87 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_86, "_execution", True)
            local_t2p_l1159_12f04476ea_87 = value_87
            value_89 = local_t2p_l1159_12f04476ea_87
            value_90 = value_89.tag
            value_91 = value_90 == 0
            value_92 = value_91
            if not value_91:
                value_93 = local_t2p_l1159_12f04476ea_87
                value_94 = value_93.tag
                value_95 = value_94 == 1
                value_92 = value_95
            if value_92:
                value_97 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                value_96 = value_97
            else:
                value_98 = local_t2p_l1159_12f04476ea_87
                value_99 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_98, "controller", True)
                local_t2p_l1160_6c8c034605_99 = value_99
                value_101 = local_t2p_l1160_6c8c034605_99
                value_102 = value_101.tag
                value_103 = value_102 == 0
                value_104 = value_103
                if not value_103:
                    value_105 = local_t2p_l1160_6c8c034605_99
                    value_106 = value_105.tag
                    value_107 = value_106 == 1
                    value_104 = value_107
                if value_104:
                    value_109 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                    value_108 = value_109
                else:
                    def value_110():
                        nonlocal local_t2p_l1146_cfff42b6f7_1, local_t2p_l1147_0f0441cc3f_2
                        value_111 = local_t2p_l1160_6c8c034605_99
                        local_t2p_l1161_eed74e8b28_111 = value_111
                        value_113 = local_t2p_l1161_eed74e8b28_111
                        value_114 = "abort"
                        value_115 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_114,))
                        value_116 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_113, value_115, True)
                        local_t2p_l1162_e6a8369cc0_116 = value_116
                        value_118 = local_t2p_l1161_eed74e8b28_111
                        value_119 = local_t2p_l1162_e6a8369cc0_116
                        value_120 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_118, value_119, True)
                        local_t2p_l1163_0385e4fdb4_120 = value_120
                        value_122 = local_t2p_l1163_0385e4fdb4_120
                        value_123 = local_t2p_l1161_eed74e8b28_111
                        value_124 = local_t2p_l1162_e6a8369cc0_116
                        value_125 = _Vector([], 0)
                        local_t2p_l1164_4b9bf41520_125 = _Cell(value_125)
                        value_127 = local_t2p_l1164_4b9bf41520_125
                        value_128 = value_127
                        value_129 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_122, value_123, value_124, value_128, True)
                        value_130 = value_129
                        return value_130
                    value_131 = value_110()
                    value_108 = value_131
                value_132 = value_108
                value_96 = value_132
            value_133 = value_96
        else:
            pass
        value_134 = local_t2p_l1146_cfff42b6f7_1
        value_135 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_134, "context", True)
        local_t2p_l1165_8bd52573a1_135 = value_135
        value_137 = local_t2p_l1165_8bd52573a1_135
        value_138 = "emit"
        value_139 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_138,))
        value_140 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_137, value_139, True)
        local_t2p_l1166_b1b476dc6f_140 = value_140
        value_142 = local_t2p_l1165_8bd52573a1_135
        value_143 = local_t2p_l1166_b1b476dc6f_140
        value_144 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_142, value_143, True)
        local_t2p_l1167_fd2efa5cf4_144 = value_144
        value_146 = local_t2p_l1167_fd2efa5cf4_144
        value_147 = local_t2p_l1165_8bd52573a1_135
        value_148 = local_t2p_l1166_b1b476dc6f_140
        value_149 = "internal/status"
        value_150 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_149,))
        value_151 = _Cell(value_150)
        value_152 = local_t2p_l1146_cfff42b6f7_1
        value_153 = _Cell(value_152)
        value_154 = local_t2p_l1148_47a2de92d5_4
        value_155 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_154, True)
        value_156 = _Cell(value_155)
        value_157 = _Vector([value_151, value_153, value_156], 3)
        local_t2p_l1168_3f78e27409_157 = _Cell(value_157)
        value_159 = local_t2p_l1168_3f78e27409_157
        value_160 = value_159
        value_161 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_146, value_147, value_148, value_160, True)
        value_162 = value_161
        value_163 = local_t2p_l1149_9821e3a5c3_6
        value_164 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_163, True)
        value_165 = local_t2p_l1146_cfff42b6f7_1
        value_166 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_165, "isReady", True)
        value_167 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_164, value_166, True)
        value_168 = value_167
        value_169 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_168,))
        value_170 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_169, True)
        if value_170:
            value_171 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
            raise _Return(value_171)
        else:
            pass
        value_172 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "Reflect", True, True)
        local_t2p_l1169_09211bbcc4_172 = value_172
        value_174 = local_t2p_l1169_09211bbcc4_172
        value_175 = "ownKeys"
        value_176 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_175,))
        value_177 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_174, value_176, True)
        local_t2p_l1170_35fe6f9258_177 = value_177
        value_179 = local_t2p_l1169_09211bbcc4_172
        value_180 = local_t2p_l1170_35fe6f9258_177
        value_181 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_179, value_180, True)
        local_t2p_l1171_ea6239606a_181 = value_181
        value_183 = local_t2p_l1171_ea6239606a_181
        value_184 = local_t2p_l1169_09211bbcc4_172
        value_185 = local_t2p_l1170_35fe6f9258_177
        value_186 = local_t2p_l1146_cfff42b6f7_1
        value_187 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_186, "ctx", True)
        value_188 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_187, "reflect", True)
        value_189 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_188, "store", True)
        value_190 = _Cell(value_189)
        value_191 = _Vector([value_190], 1)
        local_t2p_l1172_1d2f792765_191 = _Cell(value_191)
        value_193 = local_t2p_l1172_1d2f792765_191
        value_194 = value_193
        value_195 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_183, value_184, value_185, value_194, True)
        value_196 = value_195
        value_197 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsForOfStart_284206____aeeee07127(state, value_196, True)
        local_t2p_l1173_1088a66643_197 = value_197
        value_199 = local_t2p_l1173_1088a66643_197
        value_200 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsForOfNext_287520____888bf17603(state, value_199, 0.0, True)
        local_t2p_l1174_300cd6e339_200 = value_200
        value_202 = None
        try:
            try:
                while True:
                    value_204 = local_t2p_l1174_300cd6e339_200
                    value_205 = value_204 >= 0.0
                    value_206 = value_205
                    if not value_206:
                        break
                    try:
                        def value_207():
                            nonlocal local_t2p_l1146_cfff42b6f7_1, local_t2p_l1147_0f0441cc3f_2, local_t2p_l1174_300cd6e339_200
                            value_208 = local_t2p_l1173_1088a66643_197
                            value_209 = local_t2p_l1174_300cd6e339_200
                            value_210 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsForOfAt_289047____56f5fc81da(state, value_208, value_209, True)
                            local_t2p_l1175_28e549dce9_210 = value_210
                            value_212 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "impl", False, True)
                            local_t2p_l1176_0132ea759c_212 = value_212
                            value_214 = local_t2p_l1176_0132ea759c_212
                            value_215 = local_t2p_l1146_cfff42b6f7_1
                            value_216 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_215, "ctx", True)
                            value_217 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_216, "reflect", True)
                            value_218 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_217, "store", True)
                            value_219 = local_t2p_l1175_28e549dce9_210
                            value_220 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsGetKey_358758____d3e7ff3efc(state, value_218, value_219, True)
                            value_221 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_214, value_220, True)
                            value_222 = local_t2p_l1176_0132ea759c_212
                            value_223 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_222, True)
                            value_224 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_223, "ctx", True)
                            value_225 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_224, "fiber", True)
                            value_226 = local_t2p_l1146_cfff42b6f7_1
                            value_227 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_225, value_226, True)
                            value_228 = not (value_227)
                            value_229 = value_228
                            value_230 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_229,))
                            value_231 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_230, True)
                            if value_231:
                                raise _Continue()
                            else:
                                pass
                            value_232 = local_t2p_l1146_cfff42b6f7_1
                            value_233 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_232, "ctx", True)
                            local_t2p_l1177_430b8f22ad_233 = value_233
                            value_235 = local_t2p_l1177_430b8f22ad_233
                            value_236 = "isolate"
                            value_237 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_236,))
                            value_238 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_235, value_237, True)
                            local_t2p_l1178_c094519707_238 = value_238
                            value_240 = local_t2p_l1177_430b8f22ad_233
                            value_241 = local_t2p_l1178_c094519707_238
                            value_242 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_240, value_241, True)
                            local_t2p_l1179_e093c216ba_242 = value_242
                            value_244 = local_t2p_l1179_e093c216ba_242
                            value_245 = local_t2p_l1177_430b8f22ad_233
                            value_246 = local_t2p_l1178_c094519707_238
                            value_247 = local_t2p_l1176_0132ea759c_212
                            value_248 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_247, True)
                            value_249 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_248, "name", True)
                            value_250 = _Cell(value_249)
                            value_251 = local_t2p_l1176_0132ea759c_212
                            value_252 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_251, True)
                            value_253 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_252, "isolate", True)
                            value_254 = _Cell(value_253)
                            value_255 = _Vector([value_250, value_254], 2)
                            local_t2p_l1180_69ee3a64e9_255 = _Cell(value_255)
                            value_257 = local_t2p_l1180_69ee3a64e9_255
                            value_258 = value_257
                            value_259 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_244, value_245, value_246, value_258, True)
                            value_260 = value_259
                            value_261 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_260, "reflect", True)
                            local_t2p_l1181_a60fc97425_261 = value_261
                            value_263 = local_t2p_l1181_a60fc97425_261
                            value_264 = "notify"
                            value_265 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_264,))
                            value_266 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_263, value_265, True)
                            local_t2p_l1182_251035fd7c_266 = value_266
                            value_268 = local_t2p_l1181_a60fc97425_261
                            value_269 = local_t2p_l1182_251035fd7c_266
                            value_270 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_268, value_269, True)
                            local_t2p_l1183_8fe28f77ba_270 = value_270
                            value_272 = local_t2p_l1183_8fe28f77ba_270
                            value_273 = local_t2p_l1181_a60fc97425_261
                            value_274 = local_t2p_l1182_251035fd7c_266
                            value_275 = local_t2p_l1176_0132ea759c_212
                            value_276 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_275, True)
                            value_277 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_276, "name", True)
                            value_278 = _Cell(value_277)
                            value_279 = _Vector([value_278], 1)
                            local_t2p_l1184_b10d0301a2_279 = _Cell(value_279)
                            value_281 = local_t2p_l1184_b10d0301a2_279
                            value_282 = value_281
                            value_283 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArrayNew_64670____2ea65cc3ef(state, value_282, True)
                            value_284 = _Cell(value_283)
                            value_285 = _Vector([value_284], 1)
                            local_t2p_l1185_7b73861719_285 = _Cell(value_285)
                            value_287 = local_t2p_l1185_7b73861719_285
                            value_288 = value_287
                            value_289 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_272, value_273, value_274, value_288, True)
                            value_290 = value_289
                        value_207()
                    except _Continue:
                        pass
                    except _Break:
                        break
                    try:
                        def value_291():
                            nonlocal local_t2p_l1146_cfff42b6f7_1, local_t2p_l1147_0f0441cc3f_2, local_t2p_l1174_300cd6e339_200
                            value_292 = local_t2p_l1173_1088a66643_197
                            value_293 = local_t2p_l1174_300cd6e339_200
                            value_294 = value_293 + 1.0
                            value_295 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsForOfNext_287520____888bf17603(state, value_292, value_294, True)
                            local_t2p_l1174_300cd6e339_200 = value_295
                        value_291()
                    except _Continue:
                        continue
                    except _Break:
                        break
            except _Thrown as value_203:
                if value_203.type_key == "_exception_e18b50ad06c684":
                    local_t2p_l1186_950a6d2e5f_295 = _Cell(value_203.value)
                    value_297 = None
                    try:
                        try:
                            def value_299():
                                nonlocal local_t2p_l1146_cfff42b6f7_1, local_t2p_l1147_0f0441cc3f_2, local_t2p_l1174_300cd6e339_200
                                value_300 = local_t2p_l1173_1088a66643_197
                                value_301 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsForOfClose_286668____964b5bc6b7(state, value_300, True)
                            value_299()
                        except _Thrown as value_298:
                            if value_298.type_key == "_exception_e18b50ad06c684":
                                local_t2p_l1187_2a81d63ded_301 = _Cell(value_298.value)
                            else:
                                raise
                    except BaseException as value_298:
                        value_297 = value_298
                    if not isinstance(value_297, (_Exit, _Abort)):
                        try:
                            with _Unwinding(state, value_297):
                                pass
                        except BaseException as value_298:
                            value_297 = value_298
                    if value_297 is not None:
                        raise value_297
                    value_303 = local_t2p_l1186_950a6d2e5f_295._value if not local_t2p_l1186_950a6d2e5f_295._state else local_t2p_l1186_950a6d2e5f_295.get()
                    raise _Thrown("_exception_e18b50ad06c684", value_303, True)
                else:
                    raise
        except BaseException as value_203:
            value_202 = value_203
        if not isinstance(value_202, (_Exit, _Abort)):
            try:
                with _Unwinding(state, value_202):
                    value_304 = local_t2p_l1173_1088a66643_197
                    value_305 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsForOfClose_286668____964b5bc6b7(state, value_304, True)
            except BaseException as value_203:
                value_202 = value_203
        if value_202 is not None:
            raise value_202
        value_306 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        raise _Return(value_306)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_cordis_src_fiber_ts_t2p_method_25_9140cfb1fd = False
def fn_vendor_cordis_src_fiber_ts_t2p_method_25_9140cfb1fd(state, local_t2p_l1317_65ba9e4b78_0, local_t2p_l1318_7602cd944c_1, local_t2p_l1319_8e6c12d567_2, _by_value=False):
    "Generated function: fn_vendor_cordis_src_fiber_ts_t2p_method_25_9140cfb1fd"
    if not _by_value:
        local_t2p_l1317_65ba9e4b78_0 = local_t2p_l1317_65ba9e4b78_0._value if not local_t2p_l1317_65ba9e4b78_0._state else local_t2p_l1317_65ba9e4b78_0.get()
        local_t2p_l1318_7602cd944c_1 = local_t2p_l1318_7602cd944c_1._value if not local_t2p_l1318_7602cd944c_1._state else local_t2p_l1318_7602cd944c_1.get()
        local_t2p_l1319_8e6c12d567_2 = local_t2p_l1319_8e6c12d567_2._value if not local_t2p_l1319_8e6c12d567_2._state else local_t2p_l1319_8e6c12d567_2.get()
    global _linked_fn_vendor_cordis_src_fiber_ts_t2p_method_25_9140cfb1fd, unit_51fda80c043a, unit_7b3fe7ddb961, unit_a28d0c353178, unit_a3f5c78ce292, unit_ab73eb7c742f, unit_ac2a4879f67a, unit_d79bc5f7d0bd, unit_fa6768f26563
    if not _linked_fn_vendor_cordis_src_fiber_ts_t2p_method_25_9140cfb1fd:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from harness._translated.units.vendor.cordis.src.fiber_fb95c41cd4.functions import part_0 as unit_ab73eb7c742f
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_vendor_cordis_src_fiber_ts_t2p_method_25_9140cfb1fd = True
    try:
        value_4 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "fiber", False, True)
        local_t2p_l1320_0e63055124_4 = value_4
        value_6 = local_t2p_l1320_0e63055124_4
        value_7 = local_t2p_l1318_7602cd944c_1
        value_8 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_7, "ctx", True)
        value_9 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_8, "fiber", True)
        value_10 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_6, value_9, True)
        value_11 = local_t2p_l1320_0e63055124_4
        value_12 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_11, True)
        value_13 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_12, "context", True)
        local_t2p_l1321_25514f801d_13 = value_13
        value_15 = local_t2p_l1321_25514f801d_13
        value_16 = "waterfall"
        value_17 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_16,))
        value_18 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_15, value_17, True)
        local_t2p_l1322_756a391089_18 = value_18
        value_20 = local_t2p_l1321_25514f801d_13
        value_21 = local_t2p_l1322_756a391089_18
        value_22 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_20, value_21, True)
        local_t2p_l1323_d093f98300_22 = value_22
        value_24 = local_t2p_l1323_d093f98300_22
        value_25 = local_t2p_l1321_25514f801d_13
        value_26 = local_t2p_l1322_756a391089_18
        value_27 = "internal/config"
        value_28 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_27,))
        value_29 = _Cell(value_28)
        value_30 = local_t2p_l1320_0e63055124_4
        value_31 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_30, True)
        value_32 = _Cell(value_31)
        value_33 = local_t2p_l1317_65ba9e4b78_0
        value_34 = _Cell(value_33)
        value_35 = local_t2p_l1319_8e6c12d567_2
        value_36 = _Cell(value_35)
        def value_37(capture0, capture1):
            def invoke(argument2, argument3, argument4, argument5):
                return unit_ab73eb7c742f.fn_vendor_cordis_src_fiber_ts_t2p_call_2556_49767eae24(state, capture0, capture1, _Cell(argument2), _Cell(argument3), _Cell(argument4), _Cell(argument5))
            def clone():
                value_38 = capture0._value if not capture0._state else capture0.get()
                value_39 = _Cell(value_38)
                value_40 = capture1._value if not capture1._state else capture1.get()
                value_41 = _storage._copy_e18b50ad06c684(value_40, True)
                value_42 = _Cell(value_41)
                return value_37(value_39, value_42)
            return _Function(unit_ab73eb7c742f.fn_vendor_cordis_src_fiber_ts_t2p_call_2556_49767eae24, invoke, clone, state._function_code(unit_ab73eb7c742f.fn_vendor_cordis_src_fiber_ts_t2p_call_2556_49767eae24), (state, capture0, capture1,))
        value_43 = value_37(value_34, value_36)
        value_44 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, "", 0.0, "", False, True, value_43, True)
        value_45 = _Cell(value_44)
        value_46 = _Vector([value_29, value_32, value_45], 3)
        local_t2p_l1324_4e4b2a8f03_46 = _Cell(value_46)
        value_48 = local_t2p_l1324_4e4b2a8f03_46
        value_49 = value_48
        value_50 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_24, value_25, value_26, value_49, True)
        value_51 = value_50
        return value_51
        value_52 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_52
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_cordis_src_fiber_ts_t2p_async_255_f53eae8086 = False
def fn_vendor_cordis_src_fiber_ts_t2p_async_255_f53eae8086(state, local_t2p_l1353_bd557e7b70_0, local_t2p_l1354_a2d2b0bb8e_1, _by_value=False) -> None:
    "Generated function: fn_vendor_cordis_src_fiber_ts_t2p_async_255_f53eae8086"
    if not _by_value:
        local_t2p_l1353_bd557e7b70_0 = local_t2p_l1353_bd557e7b70_0._value if not local_t2p_l1353_bd557e7b70_0._state else local_t2p_l1353_bd557e7b70_0.get()
        local_t2p_l1354_a2d2b0bb8e_1 = local_t2p_l1354_a2d2b0bb8e_1._value if not local_t2p_l1354_a2d2b0bb8e_1._state else local_t2p_l1354_a2d2b0bb8e_1.get()
    global _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_255_f53eae8086, unit_51fda80c043a, unit_7b3fe7ddb961, unit_a0a667bbea49, unit_a28d0c353178, unit_ac2a4879f67a, unit_d79bc5f7d0bd, unit_dcd72f028c34
    if not _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_255_f53eae8086:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from harness._translated.units.vendor.cordis.src.fiber_fb95c41cd4.functions import part_d as unit_a0a667bbea49
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from harness._translated.units.vendor.cordis.src.fiber_fb95c41cd4.functions import part_9 as unit_dcd72f028c34
        _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_255_f53eae8086 = True
    try:
        value_3 = local_t2p_l1354_a2d2b0bb8e_1
        value_4 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReceiver_4778____5b296403d9(state, value_3, True)
        local_t2p_l1355_cc238665f7_4 = value_4
        value_6 = local_t2p_l1355_cc238665f7_4
        value_7 = "_updateState"
        value_8 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_7,))
        value_9 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_6, value_8, True)
        local_t2p_l1356_f950d85c5f_9 = value_9
        value_11 = local_t2p_l1355_cc238665f7_4
        value_12 = local_t2p_l1356_f950d85c5f_9
        value_13 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_11, value_12, True)
        local_t2p_l1357_64ca0be185_13 = value_13
        value_15 = local_t2p_l1357_64ca0be185_13
        value_16 = local_t2p_l1355_cc238665f7_4
        value_17 = local_t2p_l1356_f950d85c5f_9
        value_18 = local_t2p_l1353_bd557e7b70_0
        value_19 = _Cell(value_18)
        value_20 = local_t2p_l1354_a2d2b0bb8e_1
        value_21 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReceiver_4778____5b296403d9(state, value_20, True)
        value_22 = _Cell(value_21)
        value_23 = local_t2p_l1354_a2d2b0bb8e_1
        value_24 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncCell_4869____fdabf40607(state, value_23, "oldEpoch_25798", True)
        value_25 = _Cell(value_24)
        def value_26(capture0, capture1, capture2):
            def invoke(argument3, argument4, argument5, argument6):
                return unit_dcd72f028c34.fn_vendor_cordis_src_fiber_ts_t2p_call_2630_8393b35385(state, capture0, capture1, capture2, _Cell(argument3), _Cell(argument4), _Cell(argument5), _Cell(argument6))
            def clone():
                value_27 = capture0._value if not capture0._state else capture0.get()
                value_28 = _Cell(value_27)
                value_29 = capture1._value if not capture1._state else capture1.get()
                value_30 = _storage._copy_e18b50ad06c684(value_29, True)
                value_31 = _Cell(value_30)
                value_32 = capture2._value if not capture2._state else capture2.get()
                value_33 = _Cell(value_32)
                return value_26(value_28, value_31, value_33)
            return _Function(unit_dcd72f028c34.fn_vendor_cordis_src_fiber_ts_t2p_call_2630_8393b35385, invoke, clone, state._function_code(unit_dcd72f028c34.fn_vendor_cordis_src_fiber_ts_t2p_call_2630_8393b35385), (state, capture0, capture1, capture2,))
        value_34 = value_26(value_19, value_22, value_25)
        value_35 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, "", 0.0, "", False, True, value_34, True)
        value_36 = _Cell(value_35)
        value_37 = _Vector([value_36], 1)
        local_t2p_l1358_38189c236d_37 = _Cell(value_37)
        value_39 = local_t2p_l1358_38189c236d_37
        value_40 = value_39
        value_41 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_15, value_16, value_17, value_40, True)
        value_42 = value_41
        value_43 = local_t2p_l1354_a2d2b0bb8e_1
        value_44 = local_t2p_l1353_bd557e7b70_0
        value_45 = _Cell(value_44)
        def value_46(capture0):
            def invoke(argument1):
                return unit_a0a667bbea49.fn_vendor_cordis_src_fiber_ts_t2p_async_255_64dbb38ab9(state, capture0, _Cell(argument1))
            def clone():
                value_47 = capture0._value if not capture0._state else capture0.get()
                value_48 = _Cell(value_47)
                return value_46(value_48)
            return _Function(unit_a0a667bbea49.fn_vendor_cordis_src_fiber_ts_t2p_async_255_64dbb38ab9, invoke, clone, state._function_code(unit_a0a667bbea49.fn_vendor_cordis_src_fiber_ts_t2p_async_255_64dbb38ab9), (state, capture0,))
        value_49 = value_46(value_45)
        value_50 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_43, value_49, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_cordis_src_fiber_ts_t2p_async_255_890a4af314 = False
def fn_vendor_cordis_src_fiber_ts_t2p_async_255_890a4af314(state, local_t2p_l1391_81777cf70c_0, local_t2p_l1392_2607ed0ebc_1, _by_value=False) -> None:
    "Generated function: fn_vendor_cordis_src_fiber_ts_t2p_async_255_890a4af314"
    if not _by_value:
        local_t2p_l1391_81777cf70c_0 = local_t2p_l1391_81777cf70c_0._value if not local_t2p_l1391_81777cf70c_0._state else local_t2p_l1391_81777cf70c_0.get()
        local_t2p_l1392_2607ed0ebc_1 = local_t2p_l1392_2607ed0ebc_1._value if not local_t2p_l1392_2607ed0ebc_1._state else local_t2p_l1392_2607ed0ebc_1.get()
    global _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_255_890a4af314, unit_51fda80c043a, unit_7b3fe7ddb961, unit_7d0fb497d195, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_d79bc5f7d0bd
    if not _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_255_890a4af314:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from harness._translated.units.vendor.cordis.src.fiber_fb95c41cd4.functions import part_c as unit_7d0fb497d195
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_255_890a4af314 = True
    try:
        value_3 = local_t2p_l1392_2607ed0ebc_1
        value_4 = local_t2p_l1392_2607ed0ebc_1
        value_5 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReceiver_4778____5b296403d9(state, value_4, True)
        local_t2p_l1393_f40d76a80a_5 = value_5
        value_7 = local_t2p_l1393_f40d76a80a_5
        value_8 = "_execute"
        value_9 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_8,))
        value_10 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_7, value_9, True)
        local_t2p_l1394_5457be2611_10 = value_10
        value_12 = local_t2p_l1393_f40d76a80a_5
        value_13 = local_t2p_l1394_5457be2611_10
        value_14 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_12, value_13, True)
        local_t2p_l1395_1bd7a035ca_14 = value_14
        value_16 = local_t2p_l1395_1bd7a035ca_14
        value_17 = local_t2p_l1393_f40d76a80a_5
        value_18 = local_t2p_l1394_5457be2611_10
        value_19 = local_t2p_l1392_2607ed0ebc_1
        value_20 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReceiver_4778____5b296403d9(state, value_19, True)
        value_21 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_20, "_runner", True)
        value_22 = _Cell(value_21)
        value_23 = _Vector([value_22], 1)
        local_t2p_l1396_0bf571c5f2_23 = _Cell(value_23)
        value_25 = local_t2p_l1396_0bf571c5f2_23
        value_26 = value_25
        value_27 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_16, value_17, value_18, value_26, True)
        value_28 = value_27
        value_29 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncSetValue_8875____c00cfb70de(state, value_3, value_28, True)
        value_30 = local_t2p_l1392_2607ed0ebc_1
        value_31 = local_t2p_l1391_81777cf70c_0
        value_32 = _Cell(value_31)
        def value_33(capture0):
            def invoke(argument1):
                return unit_7d0fb497d195.fn_vendor_cordis_src_fiber_ts_t2p_async_255_846de09ad1(state, capture0, _Cell(argument1))
            def clone():
                value_34 = capture0._value if not capture0._state else capture0.get()
                value_35 = _Cell(value_34)
                return value_33(value_35)
            return _Function(unit_7d0fb497d195.fn_vendor_cordis_src_fiber_ts_t2p_async_255_846de09ad1, invoke, clone, state._function_code(unit_7d0fb497d195.fn_vendor_cordis_src_fiber_ts_t2p_async_255_846de09ad1), (state, capture0,))
        value_36 = value_33(value_32)
        value_37 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_30, value_36, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_cordis_src_fiber_ts_t2p_async_255_b36c21f4da = False
def fn_vendor_cordis_src_fiber_ts_t2p_async_255_b36c21f4da(state, local_t2p_l1405_b7bec9590d_0, local_t2p_l1406_76b3f97177_1, _by_value=False) -> None:
    "Generated function: fn_vendor_cordis_src_fiber_ts_t2p_async_255_b36c21f4da"
    if not _by_value:
        local_t2p_l1405_b7bec9590d_0 = local_t2p_l1405_b7bec9590d_0._value if not local_t2p_l1405_b7bec9590d_0._state else local_t2p_l1405_b7bec9590d_0.get()
        local_t2p_l1406_76b3f97177_1 = local_t2p_l1406_76b3f97177_1._value if not local_t2p_l1406_76b3f97177_1._state else local_t2p_l1406_76b3f97177_1.get()
    global _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_255_b36c21f4da, unit_51fda80c043a, unit_7b3fe7ddb961, unit_9cf40e83cb9a, unit_a28d0c353178, unit_ac2a4879f67a, unit_d79bc5f7d0bd, unit_f12dc68dab1e
    if not _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_255_b36c21f4da:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from harness._translated.units.vendor.cordis.src.fiber_fb95c41cd4.functions import part_7 as unit_f12dc68dab1e
        _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_255_b36c21f4da = True
    try:
        value_3 = local_t2p_l1406_76b3f97177_1
        value_4 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "Promise", True, True)
        local_t2p_l1407_8ae3dcc2cb_4 = value_4
        value_6 = local_t2p_l1407_8ae3dcc2cb_4
        value_7 = "resolve"
        value_8 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_7,))
        value_9 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_6, value_8, True)
        local_t2p_l1408_9f7670c680_9 = value_9
        value_11 = local_t2p_l1407_8ae3dcc2cb_4
        value_12 = local_t2p_l1408_9f7670c680_9
        value_13 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_11, value_12, True)
        local_t2p_l1409_8ad94046d1_13 = value_13
        value_15 = local_t2p_l1409_8ad94046d1_13
        value_16 = local_t2p_l1407_8ae3dcc2cb_4
        value_17 = local_t2p_l1408_9f7670c680_9
        value_18 = _Vector([], 0)
        local_t2p_l1410_94bf5acd57_18 = _Cell(value_18)
        value_20 = local_t2p_l1410_94bf5acd57_18
        value_21 = value_20
        value_22 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_15, value_16, value_17, value_21, True)
        value_23 = value_22
        value_24 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncSetValue_8875____c00cfb70de(state, value_3, value_23, True)
        value_25 = local_t2p_l1406_76b3f97177_1
        value_26 = local_t2p_l1405_b7bec9590d_0
        value_27 = _Cell(value_26)
        def value_28(capture0):
            def invoke(argument1):
                return unit_f12dc68dab1e.fn_vendor_cordis_src_fiber_ts_t2p_async_255_109052e58d(state, capture0, _Cell(argument1))
            def clone():
                value_29 = capture0._value if not capture0._state else capture0.get()
                value_30 = _Cell(value_29)
                return value_28(value_30)
            return _Function(unit_f12dc68dab1e.fn_vendor_cordis_src_fiber_ts_t2p_async_255_109052e58d, invoke, clone, state._function_code(unit_f12dc68dab1e.fn_vendor_cordis_src_fiber_ts_t2p_async_255_109052e58d), (state, capture0,))
        value_31 = value_28(value_27)
        value_32 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_25, value_31, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_cordis_src_fiber_ts_t2p_async_285_e11e321fda = False
def fn_vendor_cordis_src_fiber_ts_t2p_async_285_e11e321fda(state, local_t2p_l1737_c8d83a8490_0, local_t2p_l1738_b927b68822_1, _by_value=False) -> None:
    "Generated function: fn_vendor_cordis_src_fiber_ts_t2p_async_285_e11e321fda"
    if not _by_value:
        local_t2p_l1737_c8d83a8490_0 = local_t2p_l1737_c8d83a8490_0._value if not local_t2p_l1737_c8d83a8490_0._state else local_t2p_l1737_c8d83a8490_0.get()
        local_t2p_l1738_b927b68822_1 = local_t2p_l1738_b927b68822_1._value if not local_t2p_l1738_b927b68822_1._state else local_t2p_l1738_b927b68822_1.get()
    global _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_285_e11e321fda, unit_5af20307eeeb, unit_a28d0c353178
    if not _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_285_e11e321fda:
        from harness._translated.units.vendor.cordis.src.fiber_fb95c41cd4.functions import part_6 as unit_5af20307eeeb
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_285_e11e321fda = True
    try:
        value_3 = local_t2p_l1738_b927b68822_1
        value_4 = local_t2p_l1738_b927b68822_1
        value_5 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReceiver_4778____5b296403d9(state, value_4, True)
        value_6 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncSetValue_8875____c00cfb70de(state, value_3, value_5, True)
        value_7 = local_t2p_l1738_b927b68822_1
        value_8 = local_t2p_l1737_c8d83a8490_0
        value_9 = _Cell(value_8)
        def value_10(capture0):
            def invoke(argument1):
                return unit_5af20307eeeb.fn_vendor_cordis_src_fiber_ts_t2p_async_285_252c745323(state, capture0, _Cell(argument1))
            def clone():
                value_11 = capture0._value if not capture0._state else capture0.get()
                value_12 = _Cell(value_11)
                return value_10(value_12)
            return _Function(unit_5af20307eeeb.fn_vendor_cordis_src_fiber_ts_t2p_async_285_252c745323, invoke, clone, state._function_code(unit_5af20307eeeb.fn_vendor_cordis_src_fiber_ts_t2p_async_285_252c745323), (state, capture0,))
        value_13 = value_10(value_9)
        value_14 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_7, value_13, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_cordis_src_fiber_ts_t2p_async_288_356ccc3d09 = False
def fn_vendor_cordis_src_fiber_ts_t2p_async_288_356ccc3d09(state, local_t2p_l1793_b2f3ee854f_0, local_t2p_l1794_f965f68674_1, _by_value=False) -> None:
    "Generated function: fn_vendor_cordis_src_fiber_ts_t2p_async_288_356ccc3d09"
    if not _by_value:
        local_t2p_l1793_b2f3ee854f_0 = local_t2p_l1793_b2f3ee854f_0._value if not local_t2p_l1793_b2f3ee854f_0._state else local_t2p_l1793_b2f3ee854f_0.get()
        local_t2p_l1794_f965f68674_1 = local_t2p_l1794_f965f68674_1._value if not local_t2p_l1794_f965f68674_1._state else local_t2p_l1794_f965f68674_1.get()
    global _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_288_356ccc3d09, unit_a28d0c353178, unit_a3f5c78ce292, unit_ce1b27041777
    if not _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_288_356ccc3d09:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from harness._translated.units.vendor.cordis.src.fiber_fb95c41cd4.functions import part_1 as unit_ce1b27041777
        _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_288_356ccc3d09 = True
    try:
        value_3 = local_t2p_l1794_f965f68674_1
        value_4 = local_t2p_l1794_f965f68674_1
        value_5 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_7238____71252ce387(state, value_4, "fiber_28889", True)
        value_6 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_5, "isDisposed", True)
        value_7 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncSetValue_8875____c00cfb70de(state, value_3, value_6, True)
        value_8 = local_t2p_l1794_f965f68674_1
        value_9 = local_t2p_l1793_b2f3ee854f_0
        value_10 = _Cell(value_9)
        def value_11(capture0):
            def invoke(argument1):
                return unit_ce1b27041777.fn_vendor_cordis_src_fiber_ts_t2p_async_288_e5e57c4ff5(state, capture0, _Cell(argument1))
            def clone():
                value_12 = capture0._value if not capture0._state else capture0.get()
                value_13 = _Cell(value_12)
                return value_11(value_13)
            return _Function(unit_ce1b27041777.fn_vendor_cordis_src_fiber_ts_t2p_async_288_e5e57c4ff5, invoke, clone, state._function_code(unit_ce1b27041777.fn_vendor_cordis_src_fiber_ts_t2p_async_288_e5e57c4ff5), (state, capture0,))
        value_14 = value_11(value_10)
        value_15 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_8, value_14, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_cordis_src_fiber_ts_t2p_async_103_e973cbc1cf = False
def fn_vendor_cordis_src_fiber_ts_t2p_async_103_e973cbc1cf(state, local_t2p_l1993_5c4acc44af_0, local_t2p_l1994_71b75ba5a0_1, local_t2p_l1995_68253e7ea1_2, local_t2p_l1996_356c446084_3, _by_value=False) -> None:
    "Generated function: fn_vendor_cordis_src_fiber_ts_t2p_async_103_e973cbc1cf"
    if not _by_value:
        local_t2p_l1993_5c4acc44af_0 = local_t2p_l1993_5c4acc44af_0._value if not local_t2p_l1993_5c4acc44af_0._state else local_t2p_l1993_5c4acc44af_0.get()
        local_t2p_l1994_71b75ba5a0_1 = local_t2p_l1994_71b75ba5a0_1._value if not local_t2p_l1994_71b75ba5a0_1._state else local_t2p_l1994_71b75ba5a0_1.get()
        local_t2p_l1995_68253e7ea1_2 = local_t2p_l1995_68253e7ea1_2._value if not local_t2p_l1995_68253e7ea1_2._state else local_t2p_l1995_68253e7ea1_2.get()
        local_t2p_l1996_356c446084_3 = local_t2p_l1996_356c446084_3._value if not local_t2p_l1996_356c446084_3._state else local_t2p_l1996_356c446084_3.get()
    global _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_103_e973cbc1cf, unit_065c0f55de4e, unit_a28d0c353178, unit_a3f5c78ce292
    if not _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_103_e973cbc1cf:
        from harness._translated.units.vendor.cordis.src.fiber_fb95c41cd4.functions import part_3 as unit_065c0f55de4e
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_103_e973cbc1cf = True
    try:
        value_5 = local_t2p_l1996_356c446084_3
        value_6 = local_t2p_l1996_356c446084_3
        value_7 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReceiver_4778____5b296403d9(state, value_6, True)
        value_8 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_7, "inertia", True)
        value_9 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncSetValue_8875____c00cfb70de(state, value_5, value_8, True)
        value_10 = local_t2p_l1996_356c446084_3
        value_11 = local_t2p_l1993_5c4acc44af_0
        value_12 = _Cell(value_11)
        value_13 = local_t2p_l1994_71b75ba5a0_1
        value_14 = _Cell(value_13)
        value_15 = local_t2p_l1995_68253e7ea1_2
        value_16 = _Cell(value_15)
        def value_17(capture0, capture1, capture2):
            def invoke(argument3):
                return unit_065c0f55de4e.fn_vendor_cordis_src_fiber_ts_t2p_async_103_76b2703e35(state, capture0, capture1, capture2, _Cell(argument3))
            def clone():
                value_18 = capture0._value if not capture0._state else capture0.get()
                value_19 = _storage._copy_e18b50ad06c684(value_18, True)
                value_20 = _Cell(value_19)
                value_21 = capture1._value if not capture1._state else capture1.get()
                value_22 = _storage._copy_e18b50ad06c684(value_21, True)
                value_23 = _Cell(value_22)
                value_24 = capture2._value if not capture2._state else capture2.get()
                value_25 = _Cell(value_24)
                return value_17(value_20, value_23, value_25)
            return _Function(unit_065c0f55de4e.fn_vendor_cordis_src_fiber_ts_t2p_async_103_76b2703e35, invoke, clone, state._function_code(unit_065c0f55de4e.fn_vendor_cordis_src_fiber_ts_t2p_async_103_76b2703e35), (state, capture0, capture1, capture2,))
        value_26 = value_17(value_12, value_14, value_16)
        value_27 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_10, value_26, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_cordis_src_fiber_ts_t2p_async_103_84691675b0 = False
def fn_vendor_cordis_src_fiber_ts_t2p_async_103_84691675b0(state, local_t2p_l1997_acde40acd6_0, local_t2p_l1998_b44d98d499_1, local_t2p_l1999_8519d420e3_2, local_t2p_l2000_20f210833c_3, _by_value=False) -> None:
    "Generated function: fn_vendor_cordis_src_fiber_ts_t2p_async_103_84691675b0"
    if not _by_value:
        local_t2p_l1997_acde40acd6_0 = local_t2p_l1997_acde40acd6_0._value if not local_t2p_l1997_acde40acd6_0._state else local_t2p_l1997_acde40acd6_0.get()
        local_t2p_l1998_b44d98d499_1 = local_t2p_l1998_b44d98d499_1._value if not local_t2p_l1998_b44d98d499_1._state else local_t2p_l1998_b44d98d499_1.get()
        local_t2p_l1999_8519d420e3_2 = local_t2p_l1999_8519d420e3_2._value if not local_t2p_l1999_8519d420e3_2._state else local_t2p_l1999_8519d420e3_2.get()
        local_t2p_l2000_20f210833c_3 = local_t2p_l2000_20f210833c_3._value if not local_t2p_l2000_20f210833c_3._state else local_t2p_l2000_20f210833c_3.get()
    global _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_103_84691675b0, unit_a28d0c353178
    if not _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_103_84691675b0:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_103_84691675b0 = True
    try:
        value_5 = local_t2p_l2000_20f210833c_3
        value_6 = local_t2p_l2000_20f210833c_3
        value_7 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncValue_8697____add93f7c70(state, value_6, True)
        value_8 = local_t2p_l1997_acde40acd6_0
        value_9 = _Cell(value_8)
        value_10 = local_t2p_l1998_b44d98d499_1
        value_11 = _Cell(value_10)
        value_12 = local_t2p_l1999_8519d420e3_2
        value_13 = _Cell(value_12)
        def value_14(capture0, capture1, capture2):
            def invoke(argument3):
                return fn_vendor_cordis_src_fiber_ts_t2p_async_103_e973cbc1cf(state, capture0, capture1, capture2, _Cell(argument3))
            def clone():
                value_15 = capture0._value if not capture0._state else capture0.get()
                value_16 = _storage._copy_e18b50ad06c684(value_15, True)
                value_17 = _Cell(value_16)
                value_18 = capture1._value if not capture1._state else capture1.get()
                value_19 = _storage._copy_e18b50ad06c684(value_18, True)
                value_20 = _Cell(value_19)
                value_21 = capture2._value if not capture2._state else capture2.get()
                value_22 = _Cell(value_21)
                return value_14(value_17, value_20, value_22)
            return _Function(fn_vendor_cordis_src_fiber_ts_t2p_async_103_e973cbc1cf, invoke, clone, state._function_code(fn_vendor_cordis_src_fiber_ts_t2p_async_103_e973cbc1cf), (state, capture0, capture1, capture2,))
        value_23 = value_14(value_9, value_11, value_13)
        value_24 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncAwait_22052____83b990f849(state, value_5, value_7, value_23, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_cordis_src_fiber_ts_t2p_async_103_dc61373139 = False
def fn_vendor_cordis_src_fiber_ts_t2p_async_103_dc61373139(state, local_t2p_l2033_b77441ff6e_0, local_t2p_l2034_c298b8b38f_1, local_t2p_l2035_adac0e9c46_2, local_t2p_l2036_27cc9f395a_3, _by_value=False) -> None:
    "Generated function: fn_vendor_cordis_src_fiber_ts_t2p_async_103_dc61373139"
    if not _by_value:
        local_t2p_l2033_b77441ff6e_0 = local_t2p_l2033_b77441ff6e_0._value if not local_t2p_l2033_b77441ff6e_0._state else local_t2p_l2033_b77441ff6e_0.get()
        local_t2p_l2034_c298b8b38f_1 = local_t2p_l2034_c298b8b38f_1._value if not local_t2p_l2034_c298b8b38f_1._state else local_t2p_l2034_c298b8b38f_1.get()
        local_t2p_l2035_adac0e9c46_2 = local_t2p_l2035_adac0e9c46_2._value if not local_t2p_l2035_adac0e9c46_2._state else local_t2p_l2035_adac0e9c46_2.get()
        local_t2p_l2036_27cc9f395a_3 = local_t2p_l2036_27cc9f395a_3._value if not local_t2p_l2036_27cc9f395a_3._state else local_t2p_l2036_27cc9f395a_3.get()
    global _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_103_dc61373139, unit_46d50e75275d, unit_a28d0c353178, unit_a3f5c78ce292, unit_ab73eb7c742f
    if not _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_103_dc61373139:
        from harness._translated.units.vendor.cordis.src.fiber_fb95c41cd4.functions import part_e as unit_46d50e75275d
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from harness._translated.units.vendor.cordis.src.fiber_fb95c41cd4.functions import part_0 as unit_ab73eb7c742f
        _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_103_dc61373139 = True
    try:
        value_5 = local_t2p_l2036_27cc9f395a_3
        value_6 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncValue_8697____add93f7c70(state, value_5, True)
        value_7 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_6, True)
        if value_7:
            value_8 = local_t2p_l2036_27cc9f395a_3
            value_9 = local_t2p_l2033_b77441ff6e_0
            value_10 = _Cell(value_9)
            value_11 = local_t2p_l2034_c298b8b38f_1
            value_12 = _Cell(value_11)
            value_13 = local_t2p_l2035_adac0e9c46_2
            value_14 = _Cell(value_13)
            def value_15(capture0, capture1, capture2):
                def invoke(argument3):
                    return unit_46d50e75275d.fn_vendor_cordis_src_fiber_ts_t2p_async_103_ffc5b0c487(state, capture0, capture1, capture2, _Cell(argument3))
                def clone():
                    value_16 = capture0._value if not capture0._state else capture0.get()
                    value_17 = _storage._copy_e18b50ad06c684(value_16, True)
                    value_18 = _Cell(value_17)
                    value_19 = capture1._value if not capture1._state else capture1.get()
                    value_20 = _storage._copy_e18b50ad06c684(value_19, True)
                    value_21 = _Cell(value_20)
                    value_22 = capture2._value if not capture2._state else capture2.get()
                    value_23 = _Cell(value_22)
                    return value_15(value_18, value_21, value_23)
                return _Function(unit_46d50e75275d.fn_vendor_cordis_src_fiber_ts_t2p_async_103_ffc5b0c487, invoke, clone, state._function_code(unit_46d50e75275d.fn_vendor_cordis_src_fiber_ts_t2p_async_103_ffc5b0c487), (state, capture0, capture1, capture2,))
            value_24 = value_15(value_10, value_12, value_14)
            value_25 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_8, value_24, True)
        else:
            value_26 = local_t2p_l2036_27cc9f395a_3
            value_27 = local_t2p_l2033_b77441ff6e_0
            value_28 = _Cell(value_27)
            value_29 = local_t2p_l2034_c298b8b38f_1
            value_30 = _Cell(value_29)
            value_31 = local_t2p_l2035_adac0e9c46_2
            value_32 = _Cell(value_31)
            def value_33(capture0, capture1, capture2):
                def invoke(argument3):
                    return unit_ab73eb7c742f.fn_vendor_cordis_src_fiber_ts_t2p_async_103_b378381b24(state, capture0, capture1, capture2, _Cell(argument3))
                def clone():
                    value_34 = capture0._value if not capture0._state else capture0.get()
                    value_35 = _storage._copy_e18b50ad06c684(value_34, True)
                    value_36 = _Cell(value_35)
                    value_37 = capture1._value if not capture1._state else capture1.get()
                    value_38 = _storage._copy_e18b50ad06c684(value_37, True)
                    value_39 = _Cell(value_38)
                    value_40 = capture2._value if not capture2._state else capture2.get()
                    value_41 = _Cell(value_40)
                    return value_33(value_36, value_39, value_41)
                return _Function(unit_ab73eb7c742f.fn_vendor_cordis_src_fiber_ts_t2p_async_103_b378381b24, invoke, clone, state._function_code(unit_ab73eb7c742f.fn_vendor_cordis_src_fiber_ts_t2p_async_103_b378381b24), (state, capture0, capture1, capture2,))
            value_42 = value_33(value_28, value_30, value_32)
            value_43 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_26, value_42, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_cordis_src_fiber_ts_t2p_async_103_72addbd03b = False
def fn_vendor_cordis_src_fiber_ts_t2p_async_103_72addbd03b(state, local_t2p_l2046_ee3d8f2565_0, local_t2p_l2047_e24c85f04c_1, local_t2p_l2048_d7dbde51e2_2, local_t2p_l2049_64bdd6372b_3, _by_value=False) -> None:
    "Generated function: fn_vendor_cordis_src_fiber_ts_t2p_async_103_72addbd03b"
    if not _by_value:
        local_t2p_l2046_ee3d8f2565_0 = local_t2p_l2046_ee3d8f2565_0._value if not local_t2p_l2046_ee3d8f2565_0._state else local_t2p_l2046_ee3d8f2565_0.get()
        local_t2p_l2047_e24c85f04c_1 = local_t2p_l2047_e24c85f04c_1._value if not local_t2p_l2047_e24c85f04c_1._state else local_t2p_l2047_e24c85f04c_1.get()
        local_t2p_l2048_d7dbde51e2_2 = local_t2p_l2048_d7dbde51e2_2._value if not local_t2p_l2048_d7dbde51e2_2._state else local_t2p_l2048_d7dbde51e2_2.get()
        local_t2p_l2049_64bdd6372b_3 = local_t2p_l2049_64bdd6372b_3._value if not local_t2p_l2049_64bdd6372b_3._state else local_t2p_l2049_64bdd6372b_3.get()
    global _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_103_72addbd03b, unit_4d00454b338b, unit_51fda80c043a, unit_7b3fe7ddb961, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_d79bc5f7d0bd
    if not _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_103_72addbd03b:
        from harness._translated.units.vendor.cordis.src.fiber_fb95c41cd4.functions import part_5 as unit_4d00454b338b
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_103_72addbd03b = True
    try:
        value_5 = local_t2p_l2047_e24c85f04c_1
        value_6 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_5, "fibers", True)
        local_t2p_l2050_4153e5699b_6 = value_6
        value_8 = local_t2p_l2050_4153e5699b_6
        value_9 = "delete"
        value_10 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_9,))
        value_11 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_8, value_10, True)
        local_t2p_l2051_e7ca4a2013_11 = value_11
        value_13 = local_t2p_l2050_4153e5699b_6
        value_14 = local_t2p_l2051_e7ca4a2013_11
        value_15 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_13, value_14, True)
        local_t2p_l2052_3fc2f58468_15 = value_15
        value_17 = local_t2p_l2052_3fc2f58468_15
        value_18 = local_t2p_l2050_4153e5699b_6
        value_19 = local_t2p_l2051_e7ca4a2013_11
        value_20 = local_t2p_l2049_64bdd6372b_3
        value_21 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReceiver_4778____5b296403d9(state, value_20, True)
        value_22 = _Cell(value_21)
        value_23 = _Vector([value_22], 1)
        local_t2p_l2053_417bc2a860_23 = _Cell(value_23)
        value_25 = local_t2p_l2053_417bc2a860_23
        value_26 = value_25
        value_27 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_17, value_18, value_19, value_26, True)
        value_28 = value_27
        value_29 = local_t2p_l2049_64bdd6372b_3
        value_30 = local_t2p_l2046_ee3d8f2565_0
        value_31 = _Cell(value_30)
        value_32 = local_t2p_l2047_e24c85f04c_1
        value_33 = _Cell(value_32)
        value_34 = local_t2p_l2048_d7dbde51e2_2
        value_35 = _Cell(value_34)
        def value_36(capture0, capture1, capture2):
            def invoke(argument3):
                return unit_4d00454b338b.fn_vendor_cordis_src_fiber_ts_t2p_async_103_0017e804e6(state, capture0, capture1, capture2, _Cell(argument3))
            def clone():
                value_37 = capture0._value if not capture0._state else capture0.get()
                value_38 = _storage._copy_e18b50ad06c684(value_37, True)
                value_39 = _Cell(value_38)
                value_40 = capture1._value if not capture1._state else capture1.get()
                value_41 = _storage._copy_e18b50ad06c684(value_40, True)
                value_42 = _Cell(value_41)
                value_43 = capture2._value if not capture2._state else capture2.get()
                value_44 = _Cell(value_43)
                return value_36(value_39, value_42, value_44)
            return _Function(unit_4d00454b338b.fn_vendor_cordis_src_fiber_ts_t2p_async_103_0017e804e6, invoke, clone, state._function_code(unit_4d00454b338b.fn_vendor_cordis_src_fiber_ts_t2p_async_103_0017e804e6), (state, capture0, capture1, capture2,))
        value_45 = value_36(value_31, value_33, value_35)
        value_46 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_29, value_45, True)
        return None
    except _Return as returned:
        return returned.value
