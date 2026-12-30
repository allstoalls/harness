# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from harness._translated._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _leave, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from harness._translated import _values as _storage
_linked_fn_vendor_loader_src_config_isolate_ts_t2p__50eb50cecf = False
def fn_vendor_loader_src_config_isolate_ts_t2p__50eb50cecf(state, local_t2p_l285_2425caa580_0, local_t2p_l286_8dc26dbca8_1, local_t2p_l287_01dde00aec_2, local_t2p_l288_8122bdc4d3_3, _by_value=False) -> None:
    "Generated function: fn_vendor_loader_src_config_isolate_ts_t2p__50eb50cecf"
    if not _by_value:
        local_t2p_l285_2425caa580_0 = local_t2p_l285_2425caa580_0._value if not local_t2p_l285_2425caa580_0._state else local_t2p_l285_2425caa580_0.get()
        local_t2p_l286_8dc26dbca8_1 = local_t2p_l286_8dc26dbca8_1._value if not local_t2p_l286_8dc26dbca8_1._state else local_t2p_l286_8dc26dbca8_1.get()
        local_t2p_l287_01dde00aec_2 = local_t2p_l287_01dde00aec_2._value if not local_t2p_l287_01dde00aec_2._state else local_t2p_l287_01dde00aec_2.get()
        local_t2p_l288_8122bdc4d3_3 = local_t2p_l288_8122bdc4d3_3._value if not local_t2p_l288_8122bdc4d3_3._state else local_t2p_l288_8122bdc4d3_3.get()
    global _linked_fn_vendor_loader_src_config_isolate_ts_t2p__50eb50cecf, unit_1fbbf905b949, unit_a28d0c353178, unit_fa6768f26563
    if not _linked_fn_vendor_loader_src_config_isolate_ts_t2p__50eb50cecf:
        from harness._translated.units.vendor.loader.src.config.isolate_6513197081.functions import part_7 as unit_1fbbf905b949
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_vendor_loader_src_config_isolate_ts_t2p__50eb50cecf = True
    try:
        value_5 = local_t2p_l288_8122bdc4d3_3
        value_6 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncCell_4869____fdabf40607(state, value_5, "name_5236", True)
        value_7 = local_t2p_l288_8122bdc4d3_3
        value_8 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncValue_8697____add93f7c70(state, value_7, True)
        value_9 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_6, value_8, True)
        value_10 = local_t2p_l288_8122bdc4d3_3
        value_11 = local_t2p_l285_2425caa580_0
        value_12 = _Cell(value_11)
        value_13 = local_t2p_l286_8dc26dbca8_1
        value_14 = _Cell(value_13)
        value_15 = local_t2p_l287_01dde00aec_2
        value_16 = _Cell(value_15)
        def value_17(capture0, capture1, capture2):
            def invoke(argument3):
                return unit_1fbbf905b949.fn_vendor_loader_src_config_isolate_ts_t2p__d6cfe3bf0e(state, capture0, capture1, capture2, _Cell(argument3))
            def clone():
                value_18 = capture0._value if not capture0._state else capture0.get()
                value_19 = _storage._copy_e18b50ad06c684(value_18, True)
                value_20 = _Cell(value_19)
                value_21 = capture1._value if not capture1._state else capture1.get()
                value_22 = _Cell(value_21)
                value_23 = capture2._value if not capture2._state else capture2.get()
                value_24 = _Cell(value_23)
                return value_17(value_20, value_22, value_24)
            return _Function(unit_1fbbf905b949.fn_vendor_loader_src_config_isolate_ts_t2p__d6cfe3bf0e, invoke, clone, state._function_code(unit_1fbbf905b949.fn_vendor_loader_src_config_isolate_ts_t2p__d6cfe3bf0e), (state, capture0, capture1, capture2,))
        value_25 = value_17(value_12, value_14, value_16)
        value_26 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_10, value_25, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_loader_src_config_isolate_ts_t2p__8270f40c39 = False
def fn_vendor_loader_src_config_isolate_ts_t2p__8270f40c39(state, local_t2p_l487_b0a398fc1c_0, local_t2p_l488_78b76163f2_1, local_t2p_l489_42336b02b8_2, local_t2p_l490_58e23165ad_3, _by_value=False) -> None:
    "Generated function: fn_vendor_loader_src_config_isolate_ts_t2p__8270f40c39"
    if not _by_value:
        local_t2p_l487_b0a398fc1c_0 = local_t2p_l487_b0a398fc1c_0._value if not local_t2p_l487_b0a398fc1c_0._state else local_t2p_l487_b0a398fc1c_0.get()
        local_t2p_l488_78b76163f2_1 = local_t2p_l488_78b76163f2_1._value if not local_t2p_l488_78b76163f2_1._state else local_t2p_l488_78b76163f2_1.get()
        local_t2p_l489_42336b02b8_2 = local_t2p_l489_42336b02b8_2._value if not local_t2p_l489_42336b02b8_2._state else local_t2p_l489_42336b02b8_2.get()
        local_t2p_l490_58e23165ad_3 = local_t2p_l490_58e23165ad_3._value if not local_t2p_l490_58e23165ad_3._state else local_t2p_l490_58e23165ad_3.get()
    global _linked_fn_vendor_loader_src_config_isolate_ts_t2p__8270f40c39, unit_3d0c4d3b503e, unit_5f1acd6a945c, unit_73e301235121, unit_85a185a4b744, unit_8708833b1cd3, unit_978244ecfe9e, unit_a28d0c353178, unit_a3f5c78ce292, unit_b9779561961f, unit_d79bc5f7d0bd
    if not _linked_fn_vendor_loader_src_config_isolate_ts_t2p__8270f40c39:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from harness._translated.units.vendor.loader.src.config.isolate_6513197081.functions import part_a as unit_85a185a4b744
        from harness._translated.units.vendor.cordis.src import index_f603e153a4 as unit_8708833b1cd3
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from harness._translated.units.vendor.loader.src.config.isolate_6513197081.functions import part_d as unit_b9779561961f
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_vendor_loader_src_config_isolate_ts_t2p__8270f40c39 = True
    try:
        def value_5():
            def invoke(argument0, argument1, argument2, argument3):
                return unit_85a185a4b744.fn_vendor_loader_src_config_isolate_ts_t2p__c1f2ac2b0c(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
            def clone():
                return value_5()
            return _Function(unit_85a185a4b744.fn_vendor_loader_src_config_isolate_ts_t2p__c1f2ac2b0c, invoke, clone, state._function_code(unit_85a185a4b744.fn_vendor_loader_src_config_isolate_ts_t2p__c1f2ac2b0c), (state, ))
        value_6 = value_5()
        value_7 = unit_73e301235121.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_4417b5a705(state, "vendor_loader_src_config_isolate_ts:621", "swap", 2.0, "", True, True, value_6, True)
        value_8 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_9 = local_t2p_l490_58e23165ad_3
        value_10 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_7238____71252ce387(state, value_9, "entry_2917", True)
        value_11 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_10, "ctx", True)
        value_12 = state.global_vendor_cordis_src_index_ts_t2p_module_re_27b59e2664
        value_12 = value_12._value if not value_12._state else value_12.get()
        value_13 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleReadImp_0de124bd2a(state, value_12, "Context", "Context", True)
        value_14 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_13, "intercept", True)
        value_15 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsGetKey_358758____d3e7ff3efc(state, value_11, value_14, True)
        value_16 = _Cell(value_15)
        def value_17():
            def invoke(argument0, argument1, argument2, argument3):
                return unit_b9779561961f.fn_vendor_loader_src_config_isolate_ts_t2p__9294d22b6e(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
            def clone():
                return value_17()
            return _Function(unit_b9779561961f.fn_vendor_loader_src_config_isolate_ts_t2p__9294d22b6e, invoke, clone, state._function_code(unit_b9779561961f.fn_vendor_loader_src_config_isolate_ts_t2p__9294d22b6e), (state, ))
        value_18 = value_17()
        value_19 = unit_73e301235121.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_4417b5a705(state, "vendor_loader_src_config_isolate_ts:343", "normalizeRecord", 1.0, "", True, True, value_18, True)
        value_20 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_21 = local_t2p_l490_58e23165ad_3
        value_22 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_7238____71252ce387(state, value_21, "entry_2917", True)
        value_23 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_22, "options", True)
        value_24 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_23, "intercept", True)
        value_25 = _Cell(value_24)
        value_26 = _Vector([value_25], 1)
        local_t2p_l491_126243e8fb_26 = _Cell(value_26)
        value_28 = local_t2p_l491_126243e8fb_26
        value_29 = value_28
        value_30 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_19, value_20, value_29, "normalizeRecord", True, True)
        value_31 = _Cell(value_30)
        value_32 = _Vector([value_16, value_31], 2)
        local_t2p_l492_e3178678e3_32 = _Cell(value_32)
        value_34 = local_t2p_l492_e3178678e3_32
        value_35 = value_34
        value_36 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_7, value_8, value_35, "swap", True, True)
        value_37 = local_t2p_l490_58e23165ad_3
        value_38 = local_t2p_l487_b0a398fc1c_0
        value_39 = _Cell(value_38)
        value_40 = local_t2p_l488_78b76163f2_1
        value_41 = _Cell(value_40)
        value_42 = local_t2p_l489_42336b02b8_2
        value_43 = _Cell(value_42)
        def value_44(capture0, capture1, capture2):
            def invoke(argument3):
                return unit_b9779561961f.fn_vendor_loader_src_config_isolate_ts_t2p__4af0ee90d8(state, capture0, capture1, capture2, _Cell(argument3))
            def clone():
                value_45 = capture0._value if not capture0._state else capture0.get()
                value_46 = _storage._copy_e18b50ad06c684(value_45, True)
                value_47 = _Cell(value_46)
                value_48 = capture1._value if not capture1._state else capture1.get()
                value_49 = _Cell(value_48)
                value_50 = capture2._value if not capture2._state else capture2.get()
                value_51 = _Cell(value_50)
                return value_44(value_47, value_49, value_51)
            return _Function(unit_b9779561961f.fn_vendor_loader_src_config_isolate_ts_t2p__4af0ee90d8, invoke, clone, state._function_code(unit_b9779561961f.fn_vendor_loader_src_config_isolate_ts_t2p__4af0ee90d8), (state, capture0, capture1, capture2,))
        value_52 = value_44(value_39, value_41, value_43)
        value_53 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_37, value_52, True)
        return None
    except _Return as returned:
        return returned.value
