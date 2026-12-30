# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from harness._translated._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _leave, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from harness._translated import _values as _storage
_linked_fn_vendor_cordis_src_events_ts_aggregate_30_4d4d040ee5 = False
def fn_vendor_cordis_src_events_ts_aggregate_30_4d4d040ee5(state, local_t2p_l1_135d58562b_0, local_t2p_l2_2f5406a576_1, local_t2p_l3_4724bf89c3_2, local_t2p_l4_683efe3e44_3, local_t2p_l5_b0cb50bf84_4, _by_value=False):
    "Generated function: fn_vendor_cordis_src_events_ts_aggregate_30_4d4d040ee5"
    if not _by_value:
        local_t2p_l4_683efe3e44_3 = local_t2p_l4_683efe3e44_3._value if not local_t2p_l4_683efe3e44_3._state else local_t2p_l4_683efe3e44_3.get()
        local_t2p_l5_b0cb50bf84_4 = local_t2p_l5_b0cb50bf84_4._value if not local_t2p_l5_b0cb50bf84_4._state else local_t2p_l5_b0cb50bf84_4.get()
    global _linked_fn_vendor_cordis_src_events_ts_aggregate_30_4d4d040ee5, unit_73e301235121, unit_978244ecfe9e, unit_9cf40e83cb9a, unit_a28d0c353178, unit_a3f5c78ce292, unit_c5fed1039dd5, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_fa6768f26563
    if not _linked_fn_vendor_cordis_src_events_ts_aggregate_30_4d4d040ee5:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_vendor_cordis_src_events_ts_aggregate_30_4d4d040ee5 = True
    try:
        value_6 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "label", False, True)
        local_t2p_l6_67104717c4_6 = value_6
        value_8 = local_t2p_l5_b0cb50bf84_4
        value_9 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_8, "length", True)
        value_10 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_9, True)
        value_11 = not (value_10)
        value_12 = value_11
        value_13 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_12,))
        value_14 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_13, True)
        if value_14:
            value_15 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
            raise _Return(value_15)
        else:
            pass
        value_16 = local_t2p_l6_67104717c4_6
        value_17 = local_t2p_l4_683efe3e44_3
        value_18 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsTypeof_133334____fcc7812e26(state, value_17, True)
        value_19 = value_18
        value_20 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_19,))
        value_21 = "symbol"
        value_22 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_21,))
        value_23 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_20, value_22, True)
        value_24 = value_23
        value_25 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_24,))
        value_26 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_25, True)
        if value_26:
            value_28 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "String", True, True)
            value_29 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
            value_30 = local_t2p_l4_683efe3e44_3
            value_31 = _Cell(value_30)
            value_32 = _Vector([value_31], 1)
            local_t2p_l7_cf2c831fd4_32 = _Cell(value_32)
            value_34 = local_t2p_l7_cf2c831fd4_32
            value_35 = value_34
            value_36 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_28, value_29, value_35, "String", True, True)
            value_27 = value_36
        else:
            value_37 = "\""
            value_38 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_37,))
            value_39 = local_t2p_l4_683efe3e44_3
            value_40 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTemplateText_160751____a35373537a(state, value_39, True)
            value_41 = "\""
            value_42 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_41,))
            value_43 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_40, value_42, True)
            value_44 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_38, value_43, True)
            value_27 = value_44
        value_45 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_16, value_27, True)
        value_46 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "AggregateError", True, True)
        value_47 = local_t2p_l5_b0cb50bf84_4
        value_48 = _Cell(value_47)
        value_49 = "one or more listeners of event "
        value_50 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_49,))
        value_51 = local_t2p_l6_67104717c4_6
        value_52 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_51, True)
        value_53 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTemplateText_160751____a35373537a(state, value_52, True)
        value_54 = " failed"
        value_55 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_54,))
        value_56 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_53, value_55, True)
        value_57 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_50, value_56, True)
        value_58 = _Cell(value_57)
        value_59 = _Vector([value_48, value_58], 2)
        local_t2p_l8_73d7c64049_59 = _Cell(value_59)
        value_61 = local_t2p_l8_73d7c64049_59
        value_62 = value_61
        value_63 = unit_73e301235121.fn_t2p_rt_core_ts_jsConstruct_93262____3fd04064d5(state, value_46, value_62, True)
        raise _Thrown("_exception_e18b50ad06c684", value_63, True)
        value_64 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        raise _Return(value_64)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_cordis_src_events_ts_t2p_module_e_2fb38a445a = False
def fn_vendor_cordis_src_events_ts_t2p_module_e_2fb38a445a(state) -> None:
    "Generated function: fn_vendor_cordis_src_events_ts_t2p_module_e_2fb38a445a"
    global _linked_fn_vendor_cordis_src_events_ts_t2p_module_e_2fb38a445a, unit_2e5ff991553d, unit_5f1acd6a945c, unit_fa6768f26563
    if not _linked_fn_vendor_cordis_src_events_ts_t2p_module_e_2fb38a445a:
        from harness._translated.units.vendor.cordis.src import events_183e510e64 as unit_2e5ff991553d
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_vendor_cordis_src_events_ts_t2p_module_e_2fb38a445a = True
    try:
        value_1 = state.global_vendor_cordis_src_events_ts_t2p_module_r_3ff1802b16
        value_1 = value_1._value if not value_1._state else value_1.get()
        value_2 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleSetEntry_2655___ad1e06fb20(state, value_1, True)
        value_3 = state.global_vendor_cordis_src_events_ts_t2p_module_r_3ff1802b16
        value_3 = value_3._value if not value_3._state else value_3.get()
        value_4 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleLink_10_6092b55bac(state, value_3, True)
        value_5 = state.global_vendor_cordis_src_events_ts_t2p_module_r_3ff1802b16
        value_5 = value_5._value if not value_5._state else value_5.get()
        value_6 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleStart_14678____e20f16cd43(state, value_5, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_cordis_src_events_ts_t2p_async_94_1185f68742 = False
def fn_vendor_cordis_src_events_ts_t2p_async_94_1185f68742(state, local_t2p_l162_8080691cd2_0, local_t2p_l163_2b47db7f96_1, _by_value=False) -> None:
    "Generated function: fn_vendor_cordis_src_events_ts_t2p_async_94_1185f68742"
    if not _by_value:
        local_t2p_l162_8080691cd2_0 = local_t2p_l162_8080691cd2_0._value if not local_t2p_l162_8080691cd2_0._state else local_t2p_l162_8080691cd2_0.get()
        local_t2p_l163_2b47db7f96_1 = local_t2p_l163_2b47db7f96_1._value if not local_t2p_l163_2b47db7f96_1._state else local_t2p_l163_2b47db7f96_1.get()
    global _linked_fn_vendor_cordis_src_events_ts_t2p_async_94_1185f68742, unit_a28d0c353178, unit_b0415463b923
    if not _linked_fn_vendor_cordis_src_events_ts_t2p_async_94_1185f68742:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from harness._translated.units.vendor.cordis.src.events_183e510e64.functions import part_1 as unit_b0415463b923
        _linked_fn_vendor_cordis_src_events_ts_t2p_async_94_1185f68742 = True
    try:
        value_3 = local_t2p_l163_2b47db7f96_1
        value_4 = local_t2p_l163_2b47db7f96_1
        value_5 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncValue_8697____add93f7c70(state, value_4, True)
        value_6 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncInitialize_6860___c134219cba(state, value_3, "errors_9737", value_5, True)
        value_7 = local_t2p_l163_2b47db7f96_1
        value_8 = local_t2p_l162_8080691cd2_0
        value_9 = _Cell(value_8)
        def value_10(capture0):
            def invoke(argument1):
                return unit_b0415463b923.fn_vendor_cordis_src_events_ts_t2p_async_94_09382468f6(state, capture0, _Cell(argument1))
            def clone():
                value_11 = capture0._value if not capture0._state else capture0.get()
                value_12 = _Cell(value_11)
                return value_10(value_12)
            return _Function(unit_b0415463b923.fn_vendor_cordis_src_events_ts_t2p_async_94_09382468f6, invoke, clone, state._function_code(unit_b0415463b923.fn_vendor_cordis_src_events_ts_t2p_async_94_09382468f6), (state, capture0,))
        value_13 = value_10(value_9)
        value_14 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_7, value_13, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_cordis_src_events_ts_t2p_async_96_f78e81b760 = False
def fn_vendor_cordis_src_events_ts_t2p_async_96_f78e81b760(state, local_t2p_l212_c44a312e45_0, local_t2p_l213_82c75efeee_1, local_t2p_l214_0cab2ba1c0_2, local_t2p_l215_d22d0faa12_3, _by_value=False) -> None:
    "Generated function: fn_vendor_cordis_src_events_ts_t2p_async_96_f78e81b760"
    if not _by_value:
        local_t2p_l212_c44a312e45_0 = local_t2p_l212_c44a312e45_0._value if not local_t2p_l212_c44a312e45_0._state else local_t2p_l212_c44a312e45_0.get()
        local_t2p_l213_82c75efeee_1 = local_t2p_l213_82c75efeee_1._value if not local_t2p_l213_82c75efeee_1._state else local_t2p_l213_82c75efeee_1.get()
        local_t2p_l214_0cab2ba1c0_2 = local_t2p_l214_0cab2ba1c0_2._value if not local_t2p_l214_0cab2ba1c0_2._state else local_t2p_l214_0cab2ba1c0_2.get()
        local_t2p_l215_d22d0faa12_3 = local_t2p_l215_d22d0faa12_3._value if not local_t2p_l215_d22d0faa12_3._state else local_t2p_l215_d22d0faa12_3.get()
    global _linked_fn_vendor_cordis_src_events_ts_t2p_async_96_f78e81b760, unit_97e3fc1394c8, unit_a28d0c353178
    if not _linked_fn_vendor_cordis_src_events_ts_t2p_async_96_f78e81b760:
        from harness._translated.units.vendor.cordis.src.events_183e510e64.functions import part_5 as unit_97e3fc1394c8
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_vendor_cordis_src_events_ts_t2p_async_96_f78e81b760 = True
    try:
        value_5 = local_t2p_l215_d22d0faa12_3
        value_6 = local_t2p_l215_d22d0faa12_3
        value_7 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncValue_8697____add93f7c70(state, value_6, True)
        value_8 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncInitialize_6860___c134219cba(state, value_5, "hook_9632", value_7, True)
        value_9 = local_t2p_l215_d22d0faa12_3
        value_10 = local_t2p_l212_c44a312e45_0
        value_11 = _Cell(value_10)
        value_12 = local_t2p_l213_82c75efeee_1
        value_13 = _Cell(value_12)
        value_14 = local_t2p_l214_0cab2ba1c0_2
        value_15 = _Cell(value_14)
        def value_16(capture0, capture1, capture2):
            def invoke(argument3):
                return unit_97e3fc1394c8.fn_vendor_cordis_src_events_ts_t2p_async_96_e73792875a(state, capture0, capture1, capture2, _Cell(argument3))
            def clone():
                value_17 = capture0._value if not capture0._state else capture0.get()
                value_18 = _Cell(value_17)
                value_19 = capture1._value if not capture1._state else capture1.get()
                value_20 = _Cell(value_19)
                value_21 = capture2._value if not capture2._state else capture2.get()
                value_22 = _Cell(value_21)
                return value_16(value_18, value_20, value_22)
            return _Function(unit_97e3fc1394c8.fn_vendor_cordis_src_events_ts_t2p_async_96_e73792875a, invoke, clone, state._function_code(unit_97e3fc1394c8.fn_vendor_cordis_src_events_ts_t2p_async_96_e73792875a), (state, capture0, capture1, capture2,))
        value_23 = value_16(value_11, value_13, value_15)
        value_24 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_9, value_23, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_cordis_src_events_ts_t2p_method_1_3ae114f4e6 = False
def fn_vendor_cordis_src_events_ts_t2p_method_1_3ae114f4e6(state, local_t2p_l288_8122bdc4d3_0, local_t2p_l289_4cb4af9464_1, local_t2p_l290_3751000242_2, _by_value=False):
    "Generated function: fn_vendor_cordis_src_events_ts_t2p_method_1_3ae114f4e6"
    if not _by_value:
        local_t2p_l288_8122bdc4d3_0 = local_t2p_l288_8122bdc4d3_0._value if not local_t2p_l288_8122bdc4d3_0._state else local_t2p_l288_8122bdc4d3_0.get()
        local_t2p_l289_4cb4af9464_1 = local_t2p_l289_4cb4af9464_1._value if not local_t2p_l289_4cb4af9464_1._state else local_t2p_l289_4cb4af9464_1.get()
        local_t2p_l290_3751000242_2 = local_t2p_l290_3751000242_2._value if not local_t2p_l290_3751000242_2._state else local_t2p_l290_3751000242_2.get()
    global _linked_fn_vendor_cordis_src_events_ts_t2p_method_1_3ae114f4e6, unit_3d0c4d3b503e, unit_4d89f1d7a209, unit_51fda80c043a, unit_5b13a77dc822, unit_5f1acd6a945c, unit_73e301235121, unit_7b3fe7ddb961, unit_978244ecfe9e, unit_97e3fc1394c8, unit_9cf40e83cb9a, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_c5fed1039dd5, unit_d79bc5f7d0bd, unit_de618a50001c, unit_f25d3cf476a5, unit_f27a6b9cd6f7, unit_fa6768f26563
    if not _linked_fn_vendor_cordis_src_events_ts_t2p_method_1_3ae114f4e6:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from harness._translated.units.vendor.cordis.src import utils_462e68b147 as unit_5b13a77dc822
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from harness._translated.units.vendor.cordis.src.events_183e510e64.functions import part_5 as unit_97e3fc1394c8
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        from harness._translated.units.vendor.cordis.src.events_183e510e64.functions import part_0 as unit_f25d3cf476a5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_vendor_cordis_src_events_ts_t2p_method_1_3ae114f4e6 = True
    try:
        value_4 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "thisArg", False, True)
        local_t2p_l291_5809a249c8_4 = value_4
        value_6 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "hooks", False, True)
        local_t2p_l292_88a9b18506_6 = value_6
        value_8 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "name", False, True)
        local_t2p_l293_f687b2b006_8 = value_8
        value_10 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "errors", False, True)
        local_t2p_l294_45012bf809_10 = value_10
        value_12 = local_t2p_l289_4cb4af9464_1
        local_t2p_l295_2000fa4f39_12 = value_12
        value_14 = local_t2p_l295_2000fa4f39_12
        value_15 = "_resolve"
        value_16 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_15,))
        value_17 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_14, value_16, True)
        local_t2p_l296_e9b6d1fa5b_17 = value_17
        value_19 = local_t2p_l295_2000fa4f39_12
        value_20 = local_t2p_l296_e9b6d1fa5b_17
        value_21 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_19, value_20, True)
        local_t2p_l297_2848b409cc_21 = value_21
        value_23 = local_t2p_l297_2848b409cc_21
        value_24 = local_t2p_l295_2000fa4f39_12
        value_25 = local_t2p_l296_e9b6d1fa5b_17
        value_26 = "emit"
        value_27 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_26,))
        value_28 = _Cell(value_27)
        value_29 = local_t2p_l290_3751000242_2
        value_30 = _Cell(value_29)
        value_31 = _Vector([value_28, value_30], 2)
        local_t2p_l298_485020c907_31 = _Cell(value_31)
        value_33 = local_t2p_l298_485020c907_31
        value_34 = value_33
        value_35 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_23, value_24, value_25, value_34, True)
        value_36 = value_35
        value_37 = unit_de618a50001c.fn_t2p_rt_core_ts_jsArrayOf_401150____0f13aff472(state, value_36, True)
        local_t2p_l299_75376850f1_37 = value_37
        value_39 = local_t2p_l291_5809a249c8_4
        local_t2p_l300_5837fcac6d_39 = _Cell(None, False)
        value_41 = None
        try:
            try:
                value_43 = local_t2p_l299_75376850f1_37
                value_44 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsDestructureGet_401980___579aabc087(state, value_43, 0.0, True)
                local_t2p_l300_5837fcac6d_39._value = value_44
                local_t2p_l300_5837fcac6d_39._state = 0
            except _Thrown as value_42:
                if value_42.type_key == "_exception_e18b50ad06c684":
                    local_t2p_l301_ffbfeb1fe0_44 = _Cell(value_42.value)
                    value_46 = None
                    try:
                        try:
                            def value_48():
                                nonlocal local_t2p_l288_8122bdc4d3_0, local_t2p_l289_4cb4af9464_1, local_t2p_l290_3751000242_2
                                value_49 = None
                                try:
                                    try:
                                        value_51 = local_t2p_l299_75376850f1_37
                                        value_52 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsDestructureClose_403239_28bf4dc6de(state, value_51, True)
                                    except _Thrown as value_50:
                                        if value_50.type_key == "_exception_e18b50ad06c684":
                                            local_t2p_l302_10e8864d93_52 = _Cell(value_50.value)
                                        else:
                                            raise
                                except BaseException as value_50:
                                    value_49 = value_50
                                if not isinstance(value_49, (_Exit, _Abort)):
                                    try:
                                        with _Unwinding(state, value_49):
                                            pass
                                    except BaseException as value_50:
                                        value_49 = value_50
                                if value_49 is not None:
                                    raise value_49
                            value_48()
                        except _Thrown as value_47:
                            if value_47.type_key == "_exception_e18b50ad06c684":
                                local_t2p_l303_3e82642130_53 = _Cell(value_47.value)
                            else:
                                raise
                    except BaseException as value_47:
                        value_46 = value_47
                    if not isinstance(value_46, (_Exit, _Abort)):
                        try:
                            with _Unwinding(state, value_46):
                                pass
                        except BaseException as value_47:
                            value_46 = value_47
                    if value_46 is not None:
                        raise value_46
                    value_55 = local_t2p_l301_ffbfeb1fe0_44._value if not local_t2p_l301_ffbfeb1fe0_44._state else local_t2p_l301_ffbfeb1fe0_44.get()
                    raise _Thrown("_exception_e18b50ad06c684", value_55, True)
                else:
                    raise
        except BaseException as value_42:
            value_41 = value_42
        if not isinstance(value_41, (_Exit, _Abort)):
            try:
                with _Unwinding(state, value_41):
                    pass
            except BaseException as value_42:
                value_41 = value_42
        if value_41 is not None:
            raise value_41
        value_56 = local_t2p_l300_5837fcac6d_39._value if not local_t2p_l300_5837fcac6d_39._state else local_t2p_l300_5837fcac6d_39.get()
        value_57 = value_56
        value_58 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_39, value_57, True)
        value_59 = local_t2p_l292_88a9b18506_6
        local_t2p_l304_f7bf752b09_59 = _Cell(None, False)
        value_61 = None
        try:
            try:
                value_63 = local_t2p_l299_75376850f1_37
                value_64 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsDestructureGet_401980___579aabc087(state, value_63, 1.0, True)
                local_t2p_l304_f7bf752b09_59._value = value_64
                local_t2p_l304_f7bf752b09_59._state = 0
            except _Thrown as value_62:
                if value_62.type_key == "_exception_e18b50ad06c684":
                    local_t2p_l305_b60955803d_64 = _Cell(value_62.value)
                    value_66 = None
                    try:
                        try:
                            def value_68():
                                nonlocal local_t2p_l288_8122bdc4d3_0, local_t2p_l289_4cb4af9464_1, local_t2p_l290_3751000242_2
                                value_69 = None
                                try:
                                    try:
                                        value_71 = local_t2p_l299_75376850f1_37
                                        value_72 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsDestructureClose_403239_28bf4dc6de(state, value_71, True)
                                    except _Thrown as value_70:
                                        if value_70.type_key == "_exception_e18b50ad06c684":
                                            local_t2p_l306_e215249c92_72 = _Cell(value_70.value)
                                        else:
                                            raise
                                except BaseException as value_70:
                                    value_69 = value_70
                                if not isinstance(value_69, (_Exit, _Abort)):
                                    try:
                                        with _Unwinding(state, value_69):
                                            pass
                                    except BaseException as value_70:
                                        value_69 = value_70
                                if value_69 is not None:
                                    raise value_69
                            value_68()
                        except _Thrown as value_67:
                            if value_67.type_key == "_exception_e18b50ad06c684":
                                local_t2p_l307_165bfd6498_73 = _Cell(value_67.value)
                            else:
                                raise
                    except BaseException as value_67:
                        value_66 = value_67
                    if not isinstance(value_66, (_Exit, _Abort)):
                        try:
                            with _Unwinding(state, value_66):
                                pass
                        except BaseException as value_67:
                            value_66 = value_67
                    if value_66 is not None:
                        raise value_66
                    value_75 = local_t2p_l305_b60955803d_64._value if not local_t2p_l305_b60955803d_64._state else local_t2p_l305_b60955803d_64.get()
                    raise _Thrown("_exception_e18b50ad06c684", value_75, True)
                else:
                    raise
        except BaseException as value_62:
            value_61 = value_62
        if not isinstance(value_61, (_Exit, _Abort)):
            try:
                with _Unwinding(state, value_61):
                    pass
            except BaseException as value_62:
                value_61 = value_62
        if value_61 is not None:
            raise value_61
        value_76 = local_t2p_l304_f7bf752b09_59._value if not local_t2p_l304_f7bf752b09_59._state else local_t2p_l304_f7bf752b09_59.get()
        value_77 = value_76
        value_78 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_59, value_77, True)
        value_79 = local_t2p_l293_f687b2b006_8
        local_t2p_l308_3e54626ab3_79 = _Cell(None, False)
        value_81 = None
        try:
            try:
                value_83 = local_t2p_l299_75376850f1_37
                value_84 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsDestructureGet_401980___579aabc087(state, value_83, 2.0, True)
                local_t2p_l308_3e54626ab3_79._value = value_84
                local_t2p_l308_3e54626ab3_79._state = 0
            except _Thrown as value_82:
                if value_82.type_key == "_exception_e18b50ad06c684":
                    local_t2p_l309_1a90556cb8_84 = _Cell(value_82.value)
                    value_86 = None
                    try:
                        try:
                            def value_88():
                                nonlocal local_t2p_l288_8122bdc4d3_0, local_t2p_l289_4cb4af9464_1, local_t2p_l290_3751000242_2
                                value_89 = None
                                try:
                                    try:
                                        value_91 = local_t2p_l299_75376850f1_37
                                        value_92 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsDestructureClose_403239_28bf4dc6de(state, value_91, True)
                                    except _Thrown as value_90:
                                        if value_90.type_key == "_exception_e18b50ad06c684":
                                            local_t2p_l310_3975a271aa_92 = _Cell(value_90.value)
                                        else:
                                            raise
                                except BaseException as value_90:
                                    value_89 = value_90
                                if not isinstance(value_89, (_Exit, _Abort)):
                                    try:
                                        with _Unwinding(state, value_89):
                                            pass
                                    except BaseException as value_90:
                                        value_89 = value_90
                                if value_89 is not None:
                                    raise value_89
                            value_88()
                        except _Thrown as value_87:
                            if value_87.type_key == "_exception_e18b50ad06c684":
                                local_t2p_l311_53ad2dc0e0_93 = _Cell(value_87.value)
                            else:
                                raise
                    except BaseException as value_87:
                        value_86 = value_87
                    if not isinstance(value_86, (_Exit, _Abort)):
                        try:
                            with _Unwinding(state, value_86):
                                pass
                        except BaseException as value_87:
                            value_86 = value_87
                    if value_86 is not None:
                        raise value_86
                    value_95 = local_t2p_l309_1a90556cb8_84._value if not local_t2p_l309_1a90556cb8_84._state else local_t2p_l309_1a90556cb8_84.get()
                    raise _Thrown("_exception_e18b50ad06c684", value_95, True)
                else:
                    raise
        except BaseException as value_82:
            value_81 = value_82
        if not isinstance(value_81, (_Exit, _Abort)):
            try:
                with _Unwinding(state, value_81):
                    pass
            except BaseException as value_82:
                value_81 = value_82
        if value_81 is not None:
            raise value_81
        value_96 = local_t2p_l308_3e54626ab3_79._value if not local_t2p_l308_3e54626ab3_79._state else local_t2p_l308_3e54626ab3_79.get()
        value_97 = value_96
        value_98 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_79, value_97, True)
        value_99 = local_t2p_l299_75376850f1_37
        value_100 = unit_73e301235121.fn_t2p_rt_core_ts_jsDestructureFinish_40290_ccf01f8cd9(state, value_99, 3.0, True)
        value_101 = local_t2p_l294_45012bf809_10
        value_102 = _Vector([], 0)
        local_t2p_l312_ab6f8b126c_102 = _Cell(value_102)
        value_104 = local_t2p_l312_ab6f8b126c_102
        value_105 = value_104
        value_106 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArrayNew_64670____2ea65cc3ef(state, value_105, True)
        value_107 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_101, value_106, True)
        value_108 = local_t2p_l292_88a9b18506_6
        value_109 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_108, True)
        value_110 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsForOfStart_284206____aeeee07127(state, value_109, True)
        local_t2p_l313_f74b5ddcdd_110 = value_110
        value_112 = local_t2p_l313_f74b5ddcdd_110
        value_113 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsForOfNext_287520____888bf17603(state, value_112, 0.0, True)
        local_t2p_l314_1c638b37ab_113 = value_113
        value_115 = None
        try:
            try:
                while True:
                    value_117 = local_t2p_l314_1c638b37ab_113
                    value_118 = value_117 >= 0.0
                    value_119 = value_118
                    if not value_119:
                        break
                    try:
                        def value_120():
                            nonlocal local_t2p_l288_8122bdc4d3_0, local_t2p_l289_4cb4af9464_1, local_t2p_l290_3751000242_2, local_t2p_l314_1c638b37ab_113
                            value_121 = local_t2p_l313_f74b5ddcdd_110
                            value_122 = local_t2p_l314_1c638b37ab_113
                            value_123 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsForOfAt_289047____56f5fc81da(state, value_121, value_122, True)
                            local_t2p_l315_124c45f2b1_123 = value_123
                            value_125 = local_t2p_l315_124c45f2b1_123
                            value_126 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_125, "removed", True)
                            value_127 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_126, True)
                            if value_127:
                                raise _Continue()
                            else:
                                pass
                            value_128 = None
                            try:
                                try:
                                    value_130 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "result", False, True)
                                    local_t2p_l316_152145f1e3_130 = value_130
                                    value_132 = local_t2p_l316_152145f1e3_130
                                    value_133 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "Reflect", True, True)
                                    local_t2p_l317_421895d534_133 = value_133
                                    value_135 = local_t2p_l317_421895d534_133
                                    value_136 = "apply"
                                    value_137 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_136,))
                                    value_138 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_135, value_137, True)
                                    local_t2p_l318_9016ab678c_138 = value_138
                                    value_140 = local_t2p_l317_421895d534_133
                                    value_141 = local_t2p_l318_9016ab678c_138
                                    value_142 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_140, value_141, True)
                                    local_t2p_l319_55f9447d0a_142 = value_142
                                    value_144 = local_t2p_l319_55f9447d0a_142
                                    value_145 = local_t2p_l317_421895d534_133
                                    value_146 = local_t2p_l318_9016ab678c_138
                                    value_147 = local_t2p_l315_124c45f2b1_123
                                    value_148 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_147, "callback", True)
                                    value_149 = _Cell(value_148)
                                    value_150 = local_t2p_l291_5809a249c8_4
                                    value_151 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_150, True)
                                    value_152 = _Cell(value_151)
                                    value_153 = local_t2p_l290_3751000242_2
                                    value_154 = _Cell(value_153)
                                    value_155 = _Vector([value_149, value_152, value_154], 3)
                                    local_t2p_l320_011cf9de93_155 = _Cell(value_155)
                                    value_157 = local_t2p_l320_011cf9de93_155
                                    value_158 = value_157
                                    value_159 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_144, value_145, value_146, value_158, True)
                                    value_160 = value_159
                                    value_161 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_132, value_160, True)
                                    value_162 = state.global_vendor_cordis_src_utils_ts_t2p_module_re_41c0cdd69f
                                    value_162 = value_162._value if not value_162._state else value_162.get()
                                    value_163 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleReadImp_0de124bd2a(state, value_162, "isObject", "isObject", True)
                                    value_164 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                    value_165 = local_t2p_l316_152145f1e3_130
                                    value_166 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_165, True)
                                    value_167 = _Cell(value_166)
                                    value_168 = _Vector([value_167], 1)
                                    local_t2p_l321_fbd27d887b_168 = _Cell(value_168)
                                    value_170 = local_t2p_l321_fbd27d887b_168
                                    value_171 = value_170
                                    value_172 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_163, value_164, value_171, "isObject", True, True)
                                    value_173 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_172, True)
                                    if value_173:
                                        def value_174():
                                            nonlocal local_t2p_l288_8122bdc4d3_0, local_t2p_l289_4cb4af9464_1, local_t2p_l290_3751000242_2, local_t2p_l314_1c638b37ab_113
                                            value_175 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "Promise", True, True)
                                            local_t2p_l322_de35ee4485_175 = value_175
                                            value_177 = local_t2p_l322_de35ee4485_175
                                            value_178 = "resolve"
                                            value_179 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_178,))
                                            value_180 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_177, value_179, True)
                                            local_t2p_l323_ed570822ba_180 = value_180
                                            value_182 = local_t2p_l322_de35ee4485_175
                                            value_183 = local_t2p_l323_ed570822ba_180
                                            value_184 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_182, value_183, True)
                                            local_t2p_l324_b4cf9a5979_184 = value_184
                                            value_186 = local_t2p_l324_b4cf9a5979_184
                                            value_187 = local_t2p_l322_de35ee4485_175
                                            value_188 = local_t2p_l323_ed570822ba_180
                                            value_189 = local_t2p_l316_152145f1e3_130
                                            value_190 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_189, True)
                                            value_191 = _Cell(value_190)
                                            value_192 = _Vector([value_191], 1)
                                            local_t2p_l325_70cef00322_192 = _Cell(value_192)
                                            value_194 = local_t2p_l325_70cef00322_192
                                            value_195 = value_194
                                            value_196 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_186, value_187, value_188, value_195, True)
                                            value_197 = value_196
                                            return value_197
                                        value_198 = value_174()
                                        local_t2p_l326_c078a6d1d4_198 = value_198
                                        value_200 = local_t2p_l326_c078a6d1d4_198
                                        value_201 = "catch"
                                        value_202 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_201,))
                                        value_203 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_200, value_202, True)
                                        local_t2p_l327_e6eb69a503_203 = value_203
                                        value_205 = local_t2p_l326_c078a6d1d4_198
                                        value_206 = local_t2p_l327_e6eb69a503_203
                                        value_207 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_205, value_206, True)
                                        local_t2p_l328_670452ffce_207 = value_207
                                        value_209 = local_t2p_l328_670452ffce_207
                                        value_210 = local_t2p_l326_c078a6d1d4_198
                                        value_211 = local_t2p_l327_e6eb69a503_203
                                        value_212 = local_t2p_l288_8122bdc4d3_0
                                        value_213 = _Cell(value_212)
                                        value_214 = local_t2p_l315_124c45f2b1_123
                                        value_215 = _Cell(value_214)
                                        def value_216(capture0, capture1):
                                            def invoke(argument2, argument3, argument4, argument5):
                                                return unit_97e3fc1394c8.fn_vendor_cordis_src_events_ts_t2p_call_106_a3c0c0ee9c(state, capture0, capture1, _Cell(argument2), _Cell(argument3), _Cell(argument4), _Cell(argument5))
                                            def clone():
                                                value_217 = capture0._value if not capture0._state else capture0.get()
                                                value_218 = _Cell(value_217)
                                                value_219 = capture1._value if not capture1._state else capture1.get()
                                                value_220 = _storage._copy_e18b50ad06c684(value_219, True)
                                                value_221 = _Cell(value_220)
                                                return value_216(value_218, value_221)
                                            return _Function(unit_97e3fc1394c8.fn_vendor_cordis_src_events_ts_t2p_call_106_a3c0c0ee9c, invoke, clone, state._function_code(unit_97e3fc1394c8.fn_vendor_cordis_src_events_ts_t2p_call_106_a3c0c0ee9c), (state, capture0, capture1,))
                                        value_222 = value_216(value_213, value_215)
                                        value_223 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, "", 1.0, "", False, True, value_222, True)
                                        value_224 = _Cell(value_223)
                                        value_225 = _Vector([value_224], 1)
                                        local_t2p_l329_66e44cccec_225 = _Cell(value_225)
                                        value_227 = local_t2p_l329_66e44cccec_225
                                        value_228 = value_227
                                        value_229 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_209, value_210, value_211, value_228, True)
                                        value_230 = value_229
                                    else:
                                        pass
                                except _Thrown as value_129:
                                    if value_129.type_key == "_exception_e18b50ad06c684":
                                        local_t2p_l330_a7a556d2e6_230 = _Cell(value_129.value)
                                        value_232 = local_t2p_l294_45012bf809_10
                                        value_233 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_232, True)
                                        local_t2p_l331_04a0b96ad3_233 = value_233
                                        value_235 = local_t2p_l331_04a0b96ad3_233
                                        value_236 = "push"
                                        value_237 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_236,))
                                        value_238 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_235, value_237, True)
                                        local_t2p_l332_2e8e5cea2c_238 = value_238
                                        value_240 = local_t2p_l331_04a0b96ad3_233
                                        value_241 = local_t2p_l332_2e8e5cea2c_238
                                        value_242 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_240, value_241, True)
                                        local_t2p_l333_c4a0bbdee7_242 = value_242
                                        value_244 = local_t2p_l333_c4a0bbdee7_242
                                        value_245 = local_t2p_l331_04a0b96ad3_233
                                        value_246 = local_t2p_l332_2e8e5cea2c_238
                                        value_247 = local_t2p_l330_a7a556d2e6_230._value if not local_t2p_l330_a7a556d2e6_230._state else local_t2p_l330_a7a556d2e6_230.get()
                                        value_248 = _Cell(value_247)
                                        value_249 = _Vector([value_248], 1)
                                        local_t2p_l334_b526001ead_249 = _Cell(value_249)
                                        value_251 = local_t2p_l334_b526001ead_249
                                        value_252 = value_251
                                        value_253 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_244, value_245, value_246, value_252, True)
                                        value_254 = value_253
                                    else:
                                        raise
                            except BaseException as value_129:
                                value_128 = value_129
                            if not isinstance(value_128, (_Exit, _Abort)):
                                try:
                                    with _Unwinding(state, value_128):
                                        pass
                                except BaseException as value_129:
                                    value_128 = value_129
                            if value_128 is not None:
                                raise value_128
                        value_120()
                    except _Continue:
                        pass
                    except _Break:
                        break
                    try:
                        def value_255():
                            nonlocal local_t2p_l288_8122bdc4d3_0, local_t2p_l289_4cb4af9464_1, local_t2p_l290_3751000242_2, local_t2p_l314_1c638b37ab_113
                            value_256 = local_t2p_l313_f74b5ddcdd_110
                            value_257 = local_t2p_l314_1c638b37ab_113
                            value_258 = value_257 + 1.0
                            value_259 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsForOfNext_287520____888bf17603(state, value_256, value_258, True)
                            local_t2p_l314_1c638b37ab_113 = value_259
                        value_255()
                    except _Continue:
                        continue
                    except _Break:
                        break
            except _Thrown as value_116:
                if value_116.type_key == "_exception_e18b50ad06c684":
                    local_t2p_l335_a902c26e78_259 = _Cell(value_116.value)
                    value_261 = None
                    try:
                        try:
                            def value_263():
                                nonlocal local_t2p_l288_8122bdc4d3_0, local_t2p_l289_4cb4af9464_1, local_t2p_l290_3751000242_2, local_t2p_l314_1c638b37ab_113
                                value_264 = local_t2p_l313_f74b5ddcdd_110
                                value_265 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsForOfClose_286668____964b5bc6b7(state, value_264, True)
                            value_263()
                        except _Thrown as value_262:
                            if value_262.type_key == "_exception_e18b50ad06c684":
                                local_t2p_l336_38fbb941ca_265 = _Cell(value_262.value)
                            else:
                                raise
                    except BaseException as value_262:
                        value_261 = value_262
                    if not isinstance(value_261, (_Exit, _Abort)):
                        try:
                            with _Unwinding(state, value_261):
                                pass
                        except BaseException as value_262:
                            value_261 = value_262
                    if value_261 is not None:
                        raise value_261
                    value_267 = local_t2p_l335_a902c26e78_259._value if not local_t2p_l335_a902c26e78_259._state else local_t2p_l335_a902c26e78_259.get()
                    raise _Thrown("_exception_e18b50ad06c684", value_267, True)
                else:
                    raise
        except BaseException as value_116:
            value_115 = value_116
        if not isinstance(value_115, (_Exit, _Abort)):
            try:
                with _Unwinding(state, value_115):
                    value_268 = local_t2p_l313_f74b5ddcdd_110
                    value_269 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsForOfClose_286668____964b5bc6b7(state, value_268, True)
            except BaseException as value_116:
                value_115 = value_116
        if value_115 is not None:
            raise value_115
        def value_270():
            def invoke(argument0, argument1, argument2, argument3):
                return unit_f25d3cf476a5.fn_vendor_cordis_src_events_ts_t2p_call_ven_0ed77623c6(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
            def clone():
                return value_270()
            return _Function(unit_f25d3cf476a5.fn_vendor_cordis_src_events_ts_t2p_call_ven_0ed77623c6, invoke, clone, state._function_code(unit_f25d3cf476a5.fn_vendor_cordis_src_events_ts_t2p_call_ven_0ed77623c6), (state, ))
        value_271 = value_270()
        value_272 = unit_73e301235121.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_4417b5a705(state, "vendor_cordis_src_events_ts:307", "aggregate", 2.0, "", True, True, value_271, True)
        value_273 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_274 = local_t2p_l293_f687b2b006_8
        value_275 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_274, True)
        value_276 = _Cell(value_275)
        value_277 = local_t2p_l294_45012bf809_10
        value_278 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_277, True)
        value_279 = _Cell(value_278)
        value_280 = _Vector([value_276, value_279], 2)
        local_t2p_l337_e2a8cb9c5b_280 = _Cell(value_280)
        value_282 = local_t2p_l337_e2a8cb9c5b_280
        value_283 = value_282
        value_284 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_272, value_273, value_283, "aggregate", True, True)
        value_285 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        raise _Return(value_285)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_cordis_src_events_ts_t2p_async_11_5c6499c688 = False
def fn_vendor_cordis_src_events_ts_t2p_async_11_5c6499c688(state, local_t2p_l341_e05c5baa67_0, local_t2p_l342_b343c6b969_1, _by_value=False) -> None:
    "Generated function: fn_vendor_cordis_src_events_ts_t2p_async_11_5c6499c688"
    if not _by_value:
        local_t2p_l342_b343c6b969_1 = local_t2p_l342_b343c6b969_1._value if not local_t2p_l342_b343c6b969_1._state else local_t2p_l342_b343c6b969_1.get()
    global _linked_fn_vendor_cordis_src_events_ts_t2p_async_11_5c6499c688, unit_a28d0c353178, unit_d79bc5f7d0bd
    if not _linked_fn_vendor_cordis_src_events_ts_t2p_async_11_5c6499c688:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_vendor_cordis_src_events_ts_t2p_async_11_5c6499c688 = True
    try:
        value_3 = local_t2p_l342_b343c6b969_1
        value_4 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_5 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReturn_13797____5118ba0995(state, value_3, value_4, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_cordis_src_events_ts_t2p_async_11_a91324b164 = False
def fn_vendor_cordis_src_events_ts_t2p_async_11_a91324b164(state, local_t2p_l372_e9c71ca793_0, local_t2p_l373_fd1ef3ff75_1, _by_value=False) -> None:
    "Generated function: fn_vendor_cordis_src_events_ts_t2p_async_11_a91324b164"
    if not _by_value:
        local_t2p_l372_e9c71ca793_0 = local_t2p_l372_e9c71ca793_0._value if not local_t2p_l372_e9c71ca793_0._state else local_t2p_l372_e9c71ca793_0.get()
        local_t2p_l373_fd1ef3ff75_1 = local_t2p_l373_fd1ef3ff75_1._value if not local_t2p_l373_fd1ef3ff75_1._state else local_t2p_l373_fd1ef3ff75_1.get()
    global _linked_fn_vendor_cordis_src_events_ts_t2p_async_11_a91324b164, unit_835ed3e487d3, unit_a28d0c353178
    if not _linked_fn_vendor_cordis_src_events_ts_t2p_async_11_a91324b164:
        from harness._translated.units.vendor.cordis.src.events_183e510e64.functions import part_9 as unit_835ed3e487d3
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_vendor_cordis_src_events_ts_t2p_async_11_a91324b164 = True
    try:
        value_3 = local_t2p_l373_fd1ef3ff75_1
        value_4 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncFresh_5308____4cc5b81616(state, value_3, "hook_11121", "hook", False, True)
        value_5 = local_t2p_l373_fd1ef3ff75_1
        value_6 = local_t2p_l372_e9c71ca793_0
        value_7 = _Cell(value_6)
        def value_8(capture0):
            def invoke(argument1):
                return unit_835ed3e487d3.fn_vendor_cordis_src_events_ts_t2p_async_11_ce2de8fbfe(state, capture0, _Cell(argument1))
            def clone():
                value_9 = capture0._value if not capture0._state else capture0.get()
                value_10 = _Cell(value_9)
                return value_8(value_10)
            return _Function(unit_835ed3e487d3.fn_vendor_cordis_src_events_ts_t2p_async_11_ce2de8fbfe, invoke, clone, state._function_code(unit_835ed3e487d3.fn_vendor_cordis_src_events_ts_t2p_async_11_ce2de8fbfe), (state, capture0,))
        value_11 = value_8(value_7)
        value_12 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_5, value_11, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_cordis_src_events_ts_t2p_async_11_b1fb071eb1 = False
def fn_vendor_cordis_src_events_ts_t2p_async_11_b1fb071eb1(state, local_t2p_l380_2a14d53fa9_0, local_t2p_l381_1f63369ed3_1, _by_value=False) -> None:
    "Generated function: fn_vendor_cordis_src_events_ts_t2p_async_11_b1fb071eb1"
    if not _by_value:
        local_t2p_l380_2a14d53fa9_0 = local_t2p_l380_2a14d53fa9_0._value if not local_t2p_l380_2a14d53fa9_0._state else local_t2p_l380_2a14d53fa9_0.get()
        local_t2p_l381_1f63369ed3_1 = local_t2p_l381_1f63369ed3_1._value if not local_t2p_l381_1f63369ed3_1._state else local_t2p_l381_1f63369ed3_1.get()
    global _linked_fn_vendor_cordis_src_events_ts_t2p_async_11_b1fb071eb1, unit_a28d0c353178, unit_f25d3cf476a5
    if not _linked_fn_vendor_cordis_src_events_ts_t2p_async_11_b1fb071eb1:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from harness._translated.units.vendor.cordis.src.events_183e510e64.functions import part_0 as unit_f25d3cf476a5
        _linked_fn_vendor_cordis_src_events_ts_t2p_async_11_b1fb071eb1 = True
    try:
        value_3 = local_t2p_l381_1f63369ed3_1
        value_4 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncFresh_5308____4cc5b81616(state, value_3, "hook_11121", "hook", False, True)
        value_5 = local_t2p_l381_1f63369ed3_1
        value_6 = local_t2p_l380_2a14d53fa9_0
        value_7 = _Cell(value_6)
        def value_8(capture0):
            def invoke(argument1):
                return unit_f25d3cf476a5.fn_vendor_cordis_src_events_ts_t2p_async_11_c1e786ee61(state, capture0, _Cell(argument1))
            def clone():
                value_9 = capture0._value if not capture0._state else capture0.get()
                value_10 = _Cell(value_9)
                return value_8(value_10)
            return _Function(unit_f25d3cf476a5.fn_vendor_cordis_src_events_ts_t2p_async_11_c1e786ee61, invoke, clone, state._function_code(unit_f25d3cf476a5.fn_vendor_cordis_src_events_ts_t2p_async_11_c1e786ee61), (state, capture0,))
        value_11 = value_8(value_7)
        value_12 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_5, value_11, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_cordis_src_events_ts_t2p_async_11_29e14c73a7 = False
def fn_vendor_cordis_src_events_ts_t2p_async_11_29e14c73a7(state, local_t2p_l396_9ca710b6bd_0, local_t2p_l397_42544d1d8d_1, _by_value=False) -> None:
    "Generated function: fn_vendor_cordis_src_events_ts_t2p_async_11_29e14c73a7"
    if not _by_value:
        local_t2p_l396_9ca710b6bd_0 = local_t2p_l396_9ca710b6bd_0._value if not local_t2p_l396_9ca710b6bd_0._state else local_t2p_l396_9ca710b6bd_0.get()
        local_t2p_l397_42544d1d8d_1 = local_t2p_l397_42544d1d8d_1._value if not local_t2p_l397_42544d1d8d_1._state else local_t2p_l397_42544d1d8d_1.get()
    global _linked_fn_vendor_cordis_src_events_ts_t2p_async_11_29e14c73a7, unit_51fda80c043a, unit_7b3fe7ddb961, unit_97e3fc1394c8, unit_a28d0c353178, unit_ac2a4879f67a, unit_d79bc5f7d0bd
    if not _linked_fn_vendor_cordis_src_events_ts_t2p_async_11_29e14c73a7:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from harness._translated.units.vendor.cordis.src.events_183e510e64.functions import part_5 as unit_97e3fc1394c8
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_vendor_cordis_src_events_ts_t2p_async_11_29e14c73a7 = True
    try:
        value_3 = local_t2p_l397_42544d1d8d_1
        value_4 = local_t2p_l397_42544d1d8d_1
        value_5 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReceiver_4778____5b296403d9(state, value_4, True)
        local_t2p_l398_6356d2a8f4_5 = value_5
        value_7 = local_t2p_l398_6356d2a8f4_5
        value_8 = "_resolve"
        value_9 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_8,))
        value_10 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_7, value_9, True)
        local_t2p_l399_3667e9a70a_10 = value_10
        value_12 = local_t2p_l398_6356d2a8f4_5
        value_13 = local_t2p_l399_3667e9a70a_10
        value_14 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_12, value_13, True)
        local_t2p_l400_502dc902b0_14 = value_14
        value_16 = local_t2p_l400_502dc902b0_14
        value_17 = local_t2p_l398_6356d2a8f4_5
        value_18 = local_t2p_l399_3667e9a70a_10
        value_19 = "serial"
        value_20 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_19,))
        value_21 = _Cell(value_20)
        value_22 = local_t2p_l397_42544d1d8d_1
        value_23 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_7238____71252ce387(state, value_22, "args_11032", True)
        value_24 = _Cell(value_23)
        value_25 = _Vector([value_21, value_24], 2)
        local_t2p_l401_708029a851_25 = _Cell(value_25)
        value_27 = local_t2p_l401_708029a851_25
        value_28 = value_27
        value_29 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_16, value_17, value_18, value_28, True)
        value_30 = value_29
        value_31 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncSetValue_8875____c00cfb70de(state, value_3, value_30, True)
        value_32 = local_t2p_l397_42544d1d8d_1
        value_33 = local_t2p_l396_9ca710b6bd_0
        value_34 = _Cell(value_33)
        def value_35(capture0):
            def invoke(argument1):
                return unit_97e3fc1394c8.fn_vendor_cordis_src_events_ts_t2p_async_11_08ff51738c(state, capture0, _Cell(argument1))
            def clone():
                value_36 = capture0._value if not capture0._state else capture0.get()
                value_37 = _Cell(value_36)
                return value_35(value_37)
            return _Function(unit_97e3fc1394c8.fn_vendor_cordis_src_events_ts_t2p_async_11_08ff51738c, invoke, clone, state._function_code(unit_97e3fc1394c8.fn_vendor_cordis_src_events_ts_t2p_async_11_08ff51738c), (state, capture0,))
        value_38 = value_35(value_34)
        value_39 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_32, value_38, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_cordis_src_events_ts_t2p_call_123_360c476ad3 = False
def fn_vendor_cordis_src_events_ts_t2p_call_123_360c476ad3(state, local_t2p_l485_5c45851d91_0, local_t2p_l486_cac44bebe9_1, local_t2p_l487_b0a398fc1c_2, local_t2p_l488_78b76163f2_3, local_t2p_l489_42336b02b8_4, local_t2p_l490_58e23165ad_5, local_t2p_l491_126243e8fb_6, local_t2p_l492_e3178678e3_7, local_t2p_l493_fa8f39ed4f_8, local_t2p_l494_ab787e6efb_9, local_t2p_l495_67f356c5ec_10, _by_value=False):
    "Generated function: fn_vendor_cordis_src_events_ts_t2p_call_123_360c476ad3"
    if not _by_value:
        local_t2p_l485_5c45851d91_0 = local_t2p_l485_5c45851d91_0._value if not local_t2p_l485_5c45851d91_0._state else local_t2p_l485_5c45851d91_0.get()
        local_t2p_l486_cac44bebe9_1 = local_t2p_l486_cac44bebe9_1._value if not local_t2p_l486_cac44bebe9_1._state else local_t2p_l486_cac44bebe9_1.get()
        local_t2p_l487_b0a398fc1c_2 = local_t2p_l487_b0a398fc1c_2._value if not local_t2p_l487_b0a398fc1c_2._state else local_t2p_l487_b0a398fc1c_2.get()
        local_t2p_l488_78b76163f2_3 = local_t2p_l488_78b76163f2_3._value if not local_t2p_l488_78b76163f2_3._state else local_t2p_l488_78b76163f2_3.get()
        local_t2p_l489_42336b02b8_4 = local_t2p_l489_42336b02b8_4._value if not local_t2p_l489_42336b02b8_4._state else local_t2p_l489_42336b02b8_4.get()
        local_t2p_l490_58e23165ad_5 = local_t2p_l490_58e23165ad_5._value if not local_t2p_l490_58e23165ad_5._state else local_t2p_l490_58e23165ad_5.get()
        local_t2p_l491_126243e8fb_6 = local_t2p_l491_126243e8fb_6._value if not local_t2p_l491_126243e8fb_6._state else local_t2p_l491_126243e8fb_6.get()
        local_t2p_l492_e3178678e3_7 = local_t2p_l492_e3178678e3_7._value if not local_t2p_l492_e3178678e3_7._state else local_t2p_l492_e3178678e3_7.get()
        local_t2p_l493_fa8f39ed4f_8 = local_t2p_l493_fa8f39ed4f_8._value if not local_t2p_l493_fa8f39ed4f_8._state else local_t2p_l493_fa8f39ed4f_8.get()
        local_t2p_l495_67f356c5ec_10 = local_t2p_l495_67f356c5ec_10._value if not local_t2p_l495_67f356c5ec_10._state else local_t2p_l495_67f356c5ec_10.get()
    global _linked_fn_vendor_cordis_src_events_ts_t2p_call_123_360c476ad3, unit_0dd3dce74113
    if not _linked_fn_vendor_cordis_src_events_ts_t2p_call_123_360c476ad3:
        from harness._translated.units.vendor.cordis.src.events_183e510e64.functions import part_6 as unit_0dd3dce74113
        _linked_fn_vendor_cordis_src_events_ts_t2p_call_123_360c476ad3 = True
    try:
        value_12 = local_t2p_l485_5c45851d91_0
        value_13 = local_t2p_l486_cac44bebe9_1
        value_14 = local_t2p_l487_b0a398fc1c_2
        value_15 = local_t2p_l488_78b76163f2_3
        value_16 = local_t2p_l489_42336b02b8_4
        value_17 = local_t2p_l490_58e23165ad_5
        value_18 = local_t2p_l491_126243e8fb_6
        value_19 = local_t2p_l495_67f356c5ec_10
        value_20 = _Cell(value_19)
        value_21 = local_t2p_l492_e3178678e3_7
        value_22 = _Cell(value_21)
        value_23 = local_t2p_l493_fa8f39ed4f_8
        value_24 = _Cell(value_23)
        value_25 = unit_0dd3dce74113.fn_vendor_cordis_src_events_ts_t2p_fn_12375_7b98c59eb8(state, value_12, value_13, value_14, value_15, value_16, value_17, value_18, value_20, value_22, value_24, True)
        return value_25
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_cordis_src_events_ts_t2p_call_122_e7b435439d = False
def fn_vendor_cordis_src_events_ts_t2p_call_122_e7b435439d(state, local_t2p_l522_60f1e343f3_0, local_t2p_l523_dc52ff6926_1, local_t2p_l524_fe15ee999e_2, _by_value=False):
    "Generated function: fn_vendor_cordis_src_events_ts_t2p_call_122_e7b435439d"
    if not _by_value:
        local_t2p_l522_60f1e343f3_0 = local_t2p_l522_60f1e343f3_0._value if not local_t2p_l522_60f1e343f3_0._state else local_t2p_l522_60f1e343f3_0.get()
        local_t2p_l523_dc52ff6926_1 = local_t2p_l523_dc52ff6926_1._value if not local_t2p_l523_dc52ff6926_1._state else local_t2p_l523_dc52ff6926_1.get()
        local_t2p_l524_fe15ee999e_2 = local_t2p_l524_fe15ee999e_2._value if not local_t2p_l524_fe15ee999e_2._state else local_t2p_l524_fe15ee999e_2.get()
    global _linked_fn_vendor_cordis_src_events_ts_t2p_call_122_e7b435439d, unit_1b02ac5f846c, unit_51fda80c043a
    if not _linked_fn_vendor_cordis_src_events_ts_t2p_call_122_e7b435439d:
        from harness._translated.units.vendor.cordis.src.events_183e510e64.functions import part_d as unit_1b02ac5f846c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        _linked_fn_vendor_cordis_src_events_ts_t2p_call_122_e7b435439d = True
    try:
        value_4 = local_t2p_l522_60f1e343f3_0
        value_5 = local_t2p_l523_dc52ff6926_1
        value_6 = local_t2p_l524_fe15ee999e_2
        value_7 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArgsFrom_102281____0784c8bac6(state, value_6, 0.0, True)
        value_8 = unit_1b02ac5f846c.fn_vendor_cordis_src_events_ts_t2p_method_1_e985081f1d(state, value_4, value_5, value_7, True)
        return value_8
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_cordis_src_events_ts_t2p_method_1_e4ee761f6a = False
def fn_vendor_cordis_src_events_ts_t2p_method_1_e4ee761f6a(state, local_t2p_l575_47f4bb310b_0, local_t2p_l576_40d0b7954d_1, local_t2p_l577_ad277bd12b_2, local_t2p_l578_3cf192e1e4_3, local_t2p_l579_5663c96628_4, local_t2p_l580_2e3b90f1e5_5, _by_value=False):
    "Generated function: fn_vendor_cordis_src_events_ts_t2p_method_1_e4ee761f6a"
    if not _by_value:
        local_t2p_l575_47f4bb310b_0 = local_t2p_l575_47f4bb310b_0._value if not local_t2p_l575_47f4bb310b_0._state else local_t2p_l575_47f4bb310b_0.get()
        local_t2p_l576_40d0b7954d_1 = local_t2p_l576_40d0b7954d_1._value if not local_t2p_l576_40d0b7954d_1._state else local_t2p_l576_40d0b7954d_1.get()
        local_t2p_l577_ad277bd12b_2 = local_t2p_l577_ad277bd12b_2._value if not local_t2p_l577_ad277bd12b_2._state else local_t2p_l577_ad277bd12b_2.get()
        local_t2p_l578_3cf192e1e4_3 = local_t2p_l578_3cf192e1e4_3._value if not local_t2p_l578_3cf192e1e4_3._state else local_t2p_l578_3cf192e1e4_3.get()
        local_t2p_l579_5663c96628_4 = local_t2p_l579_5663c96628_4._value if not local_t2p_l579_5663c96628_4._state else local_t2p_l579_5663c96628_4.get()
        local_t2p_l580_2e3b90f1e5_5 = local_t2p_l580_2e3b90f1e5_5._value if not local_t2p_l580_2e3b90f1e5_5._state else local_t2p_l580_2e3b90f1e5_5.get()
    global _linked_fn_vendor_cordis_src_events_ts_t2p_method_1_e4ee761f6a, unit_340e9d87ecfb, unit_51fda80c043a, unit_7b3fe7ddb961, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_d79bc5f7d0bd, unit_fa6768f26563
    if not _linked_fn_vendor_cordis_src_events_ts_t2p_method_1_e4ee761f6a:
        from harness._translated.units.vendor.cordis.src.events_183e510e64.functions import part_a as unit_340e9d87ecfb
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_vendor_cordis_src_events_ts_t2p_method_1_e4ee761f6a = True
    try:
        value_7 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "method", False, True)
        local_t2p_l581_a21ccbd132_7 = value_7
        value_9 = local_t2p_l581_a21ccbd132_7
        value_10 = local_t2p_l580_2e3b90f1e5_5
        value_11 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_10, "prepend", True)
        value_12 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_11, True)
        if value_12:
            value_14 = "unshift"
            value_15 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_14,))
            value_13 = value_15
        else:
            value_16 = "push"
            value_17 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_16,))
            value_13 = value_17
        value_18 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_9, value_13, True)
        value_19 = local_t2p_l576_40d0b7954d_1
        value_20 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_19, "ctx", True)
        value_21 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_20, "fiber", True)
        local_t2p_l582_9d7e92cd4c_21 = value_21
        value_23 = local_t2p_l582_9d7e92cd4c_21
        value_24 = "effect"
        value_25 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_24,))
        value_26 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_23, value_25, True)
        local_t2p_l583_86a49d153c_26 = value_26
        value_28 = local_t2p_l582_9d7e92cd4c_21
        value_29 = local_t2p_l583_86a49d153c_26
        value_30 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_28, value_29, True)
        local_t2p_l584_57f02854f9_30 = value_30
        value_32 = local_t2p_l584_57f02854f9_30
        value_33 = local_t2p_l582_9d7e92cd4c_21
        value_34 = local_t2p_l583_86a49d153c_26
        value_35 = local_t2p_l575_47f4bb310b_0
        value_36 = _Cell(value_35)
        value_37 = local_t2p_l576_40d0b7954d_1
        value_38 = _Cell(value_37)
        value_39 = local_t2p_l578_3cf192e1e4_3
        value_40 = _Cell(value_39)
        value_41 = local_t2p_l579_5663c96628_4
        value_42 = _Cell(value_41)
        value_43 = local_t2p_l580_2e3b90f1e5_5
        value_44 = _Cell(value_43)
        value_45 = local_t2p_l581_a21ccbd132_7
        value_46 = _Cell(value_45)
        def value_47(capture0, capture1, capture2, capture3, capture4, capture5):
            def invoke(argument6, argument7, argument8, argument9):
                return unit_340e9d87ecfb.fn_vendor_cordis_src_events_ts_t2p_call_129_00ddba9334(state, capture0, capture1, capture2, capture3, capture4, capture5, _Cell(argument6), _Cell(argument7), _Cell(argument8), _Cell(argument9))
            def clone():
                value_48 = capture0._value if not capture0._state else capture0.get()
                value_49 = _Cell(value_48)
                value_50 = capture1._value if not capture1._state else capture1.get()
                value_51 = _storage._copy_e18b50ad06c684(value_50, True)
                value_52 = _Cell(value_51)
                value_53 = capture2._value if not capture2._state else capture2.get()
                value_54 = _storage._copy_e18b50ad06c684(value_53, True)
                value_55 = _Cell(value_54)
                value_56 = capture3._value if not capture3._state else capture3.get()
                value_57 = _storage._copy_e18b50ad06c684(value_56, True)
                value_58 = _Cell(value_57)
                value_59 = capture4._value if not capture4._state else capture4.get()
                value_60 = _storage._copy_e18b50ad06c684(value_59, True)
                value_61 = _Cell(value_60)
                value_62 = capture5._value if not capture5._state else capture5.get()
                value_63 = _Cell(value_62)
                return value_47(value_49, value_52, value_55, value_58, value_61, value_63)
            return _Function(unit_340e9d87ecfb.fn_vendor_cordis_src_events_ts_t2p_call_129_00ddba9334, invoke, clone, state._function_code(unit_340e9d87ecfb.fn_vendor_cordis_src_events_ts_t2p_call_129_00ddba9334), (state, capture0, capture1, capture2, capture3, capture4, capture5,))
        value_64 = value_47(value_36, value_38, value_40, value_42, value_44, value_46)
        value_65 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, "", 0.0, "", False, True, value_64, True)
        value_66 = _Cell(value_65)
        value_67 = local_t2p_l577_ad277bd12b_2
        value_68 = _Cell(value_67)
        value_69 = _Vector([value_66, value_68], 2)
        local_t2p_l585_ac66cdd81c_69 = _Cell(value_69)
        value_71 = local_t2p_l585_ac66cdd81c_69
        value_72 = value_71
        value_73 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_32, value_33, value_34, value_72, True)
        value_74 = value_73
        return value_74
        value_75 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_75
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_cordis_src_events_ts_t2p_call_131_a525ca6dfe = False
def fn_vendor_cordis_src_events_ts_t2p_call_131_a525ca6dfe(state, local_t2p_l606_548bfca67e_0, local_t2p_l607_d1388aeabe_1, local_t2p_l608_0813a5c274_2, _by_value=False):
    "Generated function: fn_vendor_cordis_src_events_ts_t2p_call_131_a525ca6dfe"
    if not _by_value:
        local_t2p_l606_548bfca67e_0 = local_t2p_l606_548bfca67e_0._value if not local_t2p_l606_548bfca67e_0._state else local_t2p_l606_548bfca67e_0.get()
        local_t2p_l607_d1388aeabe_1 = local_t2p_l607_d1388aeabe_1._value if not local_t2p_l607_d1388aeabe_1._state else local_t2p_l607_d1388aeabe_1.get()
        local_t2p_l608_0813a5c274_2 = local_t2p_l608_0813a5c274_2._value if not local_t2p_l608_0813a5c274_2._state else local_t2p_l608_0813a5c274_2.get()
    global _linked_fn_vendor_cordis_src_events_ts_t2p_call_131_a525ca6dfe, unit_51fda80c043a, unit_ae8ac099c20e
    if not _linked_fn_vendor_cordis_src_events_ts_t2p_call_131_a525ca6dfe:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from harness._translated.units.vendor.cordis.src.events_183e510e64.functions import part_8 as unit_ae8ac099c20e
        _linked_fn_vendor_cordis_src_events_ts_t2p_call_131_a525ca6dfe = True
    try:
        value_4 = local_t2p_l606_548bfca67e_0
        value_5 = _Cell(value_4)
        value_6 = local_t2p_l607_d1388aeabe_1
        value_7 = local_t2p_l608_0813a5c274_2
        value_8 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_7, 0.0, True)
        value_9 = local_t2p_l608_0813a5c274_2
        value_10 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_9, 1.0, True)
        value_11 = unit_ae8ac099c20e.fn_vendor_cordis_src_events_ts_t2p_method_1_d4be180f98(state, value_5, value_6, value_8, value_10, True)
        return value_11
        return None
    except _Return as returned:
        return returned.value
