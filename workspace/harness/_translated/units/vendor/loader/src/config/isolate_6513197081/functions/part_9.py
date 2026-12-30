# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from harness._translated._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _leave, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from harness._translated import _values as _storage
_linked_fn_vendor_loader_src_config_isolate_ts_t2p__0b089b7697 = False
def fn_vendor_loader_src_config_isolate_ts_t2p__0b089b7697(state):
    "Generated function: fn_vendor_loader_src_config_isolate_ts_t2p__0b089b7697"
    global _linked_fn_vendor_loader_src_config_isolate_ts_t2p__0b089b7697, unit_8708833b1cd3
    if not _linked_fn_vendor_loader_src_config_isolate_ts_t2p__0b089b7697:
        from harness._translated.units.vendor.cordis.src import index_f603e153a4 as unit_8708833b1cd3
        _linked_fn_vendor_loader_src_config_isolate_ts_t2p__0b089b7697 = True
    _leaf_result = None
    value_1 = state.global_vendor_cordis_src_index_ts_t2p_module_re_27b59e2664
    value_1 = value_1._value if not value_1._state else value_1.get()
    _leaf_result = value_1
    return _leaf_result

_linked_fn_vendor_loader_src_config_isolate_ts_t2p__f9a965c62e = False
def fn_vendor_loader_src_config_isolate_ts_t2p__f9a965c62e(state, local_t2p_l128_3a025aedb1_0, local_t2p_l129_56603719a4_1, local_t2p_l130_57da4bd172_2, _by_value=False):
    "Generated function: fn_vendor_loader_src_config_isolate_ts_t2p__f9a965c62e"
    if not _by_value:
        local_t2p_l129_56603719a4_1 = local_t2p_l129_56603719a4_1._value if not local_t2p_l129_56603719a4_1._state else local_t2p_l129_56603719a4_1.get()
        local_t2p_l130_57da4bd172_2 = local_t2p_l130_57da4bd172_2._value if not local_t2p_l130_57da4bd172_2._state else local_t2p_l130_57da4bd172_2.get()
    global _linked_fn_vendor_loader_src_config_isolate_ts_t2p__f9a965c62e, unit_a3f5c78ce292, unit_d79bc5f7d0bd, unit_eb829ee37b31
    if not _linked_fn_vendor_loader_src_config_isolate_ts_t2p__f9a965c62e:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        _linked_fn_vendor_loader_src_config_isolate_ts_t2p__f9a965c62e = True
    try:
        value_4 = local_t2p_l129_56603719a4_1
        value_5 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_4, "store", True)
        value_6 = local_t2p_l130_57da4bd172_2
        value_7 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsDeleteKeyMode_354965____481a7d089b(state, value_5, value_6, True, True)
        value_8 = value_7
        value_9 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_8,))
        value_10 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_10
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_loader_src_config_isolate_ts_t2p__253a210e9e = False
def fn_vendor_loader_src_config_isolate_ts_t2p__253a210e9e(state, local_t2p_l131_8161343142_0, local_t2p_l132_5f21fb8a24_1, local_t2p_l133_93c8fd8dd5_2, _by_value=False):
    "Generated function: fn_vendor_loader_src_config_isolate_ts_t2p__253a210e9e"
    if not _by_value:
        local_t2p_l131_8161343142_0 = local_t2p_l131_8161343142_0._value if not local_t2p_l131_8161343142_0._state else local_t2p_l131_8161343142_0.get()
        local_t2p_l132_5f21fb8a24_1 = local_t2p_l132_5f21fb8a24_1._value if not local_t2p_l132_5f21fb8a24_1._state else local_t2p_l132_5f21fb8a24_1.get()
        local_t2p_l133_93c8fd8dd5_2 = local_t2p_l133_93c8fd8dd5_2._value if not local_t2p_l133_93c8fd8dd5_2._state else local_t2p_l133_93c8fd8dd5_2.get()
    global _linked_fn_vendor_loader_src_config_isolate_ts_t2p__253a210e9e, unit_51fda80c043a
    if not _linked_fn_vendor_loader_src_config_isolate_ts_t2p__253a210e9e:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        _linked_fn_vendor_loader_src_config_isolate_ts_t2p__253a210e9e = True
    try:
        value_4 = local_t2p_l131_8161343142_0
        value_5 = _Cell(value_4)
        value_6 = local_t2p_l132_5f21fb8a24_1
        value_7 = local_t2p_l133_93c8fd8dd5_2
        value_8 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_7, 0.0, True)
        value_9 = fn_vendor_loader_src_config_isolate_ts_t2p__f9a965c62e(state, value_5, value_6, value_8, True)
        return value_9
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_loader_src_config_isolate_ts_t2p__6cdc3a8d54 = False
def fn_vendor_loader_src_config_isolate_ts_t2p__6cdc3a8d54(state, local_t2p_l161_56399994a4_0, local_t2p_l162_8080691cd2_1, local_t2p_l163_2b47db7f96_2, local_t2p_l164_eedf7b2887_3, local_t2p_l165_e9f40e69ab_4, _by_value=False) -> None:
    "Generated function: fn_vendor_loader_src_config_isolate_ts_t2p__6cdc3a8d54"
    if not _by_value:
        local_t2p_l162_8080691cd2_1 = local_t2p_l162_8080691cd2_1._value if not local_t2p_l162_8080691cd2_1._state else local_t2p_l162_8080691cd2_1.get()
        local_t2p_l163_2b47db7f96_2 = local_t2p_l163_2b47db7f96_2._value if not local_t2p_l163_2b47db7f96_2._state else local_t2p_l163_2b47db7f96_2.get()
        local_t2p_l164_eedf7b2887_3 = local_t2p_l164_eedf7b2887_3._value if not local_t2p_l164_eedf7b2887_3._state else local_t2p_l164_eedf7b2887_3.get()
        local_t2p_l165_e9f40e69ab_4 = local_t2p_l165_e9f40e69ab_4._value if not local_t2p_l165_e9f40e69ab_4._state else local_t2p_l165_e9f40e69ab_4.get()
    global _linked_fn_vendor_loader_src_config_isolate_ts_t2p__6cdc3a8d54, unit_3d0c4d3b503e, unit_ac73ed8aef22
    if not _linked_fn_vendor_loader_src_config_isolate_ts_t2p__6cdc3a8d54:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        _linked_fn_vendor_loader_src_config_isolate_ts_t2p__6cdc3a8d54 = True
    try:
        value_6 = local_t2p_l163_2b47db7f96_2
        value_7 = local_t2p_l162_8080691cd2_1
        value_8 = _Vector([], 0)
        local_t2p_l166_17780fbaaa_8 = _Cell(value_8)
        value_10 = local_t2p_l166_17780fbaaa_8
        value_11 = value_10
        value_12 = local_t2p_l165_e9f40e69ab_4
        value_13 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsSuperConstructAt_97217__7f39e07d0e(state, value_6, value_7, value_11, value_12, True)
        value_14 = local_t2p_l162_8080691cd2_1
        value_15 = local_t2p_l164_eedf7b2887_3
        value_16 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsSet_44749____416c63e2ff(state, value_14, "entry", value_15, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_loader_src_config_isolate_ts_t2p__e6bf500293 = False
def fn_vendor_loader_src_config_isolate_ts_t2p__e6bf500293(state, local_t2p_l555_dfdcbc3755_0, local_t2p_l556_15b400df29_1, local_t2p_l557_e2803761bd_2, local_t2p_l558_a50ee4c0e6_3, _by_value=False) -> None:
    "Generated function: fn_vendor_loader_src_config_isolate_ts_t2p__e6bf500293"
    if not _by_value:
        local_t2p_l555_dfdcbc3755_0 = local_t2p_l555_dfdcbc3755_0._value if not local_t2p_l555_dfdcbc3755_0._state else local_t2p_l555_dfdcbc3755_0.get()
        local_t2p_l556_15b400df29_1 = local_t2p_l556_15b400df29_1._value if not local_t2p_l556_15b400df29_1._state else local_t2p_l556_15b400df29_1.get()
        local_t2p_l557_e2803761bd_2 = local_t2p_l557_e2803761bd_2._value if not local_t2p_l557_e2803761bd_2._state else local_t2p_l557_e2803761bd_2.get()
        local_t2p_l558_a50ee4c0e6_3 = local_t2p_l558_a50ee4c0e6_3._value if not local_t2p_l558_a50ee4c0e6_3._state else local_t2p_l558_a50ee4c0e6_3.get()
    global _linked_fn_vendor_loader_src_config_isolate_ts_t2p__e6bf500293, unit_5e7fb6711d90, unit_a28d0c353178, unit_a3f5c78ce292, unit_d79bc5f7d0bd
    if not _linked_fn_vendor_loader_src_config_isolate_ts_t2p__e6bf500293:
        from harness._translated.units.vendor.loader.src.config.isolate_6513197081.functions import part_3 as unit_5e7fb6711d90
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_vendor_loader_src_config_isolate_ts_t2p__e6bf500293 = True
    try:
        value_5 = local_t2p_l558_a50ee4c0e6_3
        value_6 = local_t2p_l558_a50ee4c0e6_3
        value_7 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_7238____71252ce387(state, value_6, "fiber_3736", True)
        value_8 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_7, True)
        value_9 = not (value_8)
        value_10 = value_9
        value_11 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_10,))
        value_12 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncSetValue_8875____c00cfb70de(state, value_5, value_11, True)
        value_13 = local_t2p_l558_a50ee4c0e6_3
        value_14 = local_t2p_l555_dfdcbc3755_0
        value_15 = _Cell(value_14)
        value_16 = local_t2p_l556_15b400df29_1
        value_17 = _Cell(value_16)
        value_18 = local_t2p_l557_e2803761bd_2
        value_19 = _Cell(value_18)
        def value_20(capture0, capture1, capture2):
            def invoke(argument3):
                return unit_5e7fb6711d90.fn_vendor_loader_src_config_isolate_ts_t2p__a93abc90ee(state, capture0, capture1, capture2, _Cell(argument3))
            def clone():
                value_21 = capture0._value if not capture0._state else capture0.get()
                value_22 = _storage._copy_e18b50ad06c684(value_21, True)
                value_23 = _Cell(value_22)
                value_24 = capture1._value if not capture1._state else capture1.get()
                value_25 = _Cell(value_24)
                value_26 = capture2._value if not capture2._state else capture2.get()
                value_27 = _Cell(value_26)
                return value_20(value_23, value_25, value_27)
            return _Function(unit_5e7fb6711d90.fn_vendor_loader_src_config_isolate_ts_t2p__a93abc90ee, invoke, clone, state._function_code(unit_5e7fb6711d90.fn_vendor_loader_src_config_isolate_ts_t2p__a93abc90ee), (state, capture0, capture1, capture2,))
        value_28 = value_20(value_15, value_17, value_19)
        value_29 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_13, value_28, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_loader_src_config_isolate_ts_t2p__88372633b5 = False
def fn_vendor_loader_src_config_isolate_ts_t2p__88372633b5(state, local_t2p_l596_a29b823e1a_0, local_t2p_l597_1c17ea01e4_1, local_t2p_l598_9c43c683aa_2, local_t2p_l599_5709d435a3_3, _by_value=False) -> None:
    "Generated function: fn_vendor_loader_src_config_isolate_ts_t2p__88372633b5"
    if not _by_value:
        local_t2p_l596_a29b823e1a_0 = local_t2p_l596_a29b823e1a_0._value if not local_t2p_l596_a29b823e1a_0._state else local_t2p_l596_a29b823e1a_0.get()
        local_t2p_l597_1c17ea01e4_1 = local_t2p_l597_1c17ea01e4_1._value if not local_t2p_l597_1c17ea01e4_1._state else local_t2p_l597_1c17ea01e4_1.get()
        local_t2p_l598_9c43c683aa_2 = local_t2p_l598_9c43c683aa_2._value if not local_t2p_l598_9c43c683aa_2._state else local_t2p_l598_9c43c683aa_2.get()
        local_t2p_l599_5709d435a3_3 = local_t2p_l599_5709d435a3_3._value if not local_t2p_l599_5709d435a3_3._state else local_t2p_l599_5709d435a3_3.get()
    global _linked_fn_vendor_loader_src_config_isolate_ts_t2p__88372633b5, unit_0855831083a6, unit_a28d0c353178
    if not _linked_fn_vendor_loader_src_config_isolate_ts_t2p__88372633b5:
        from harness._translated.units.vendor.loader.src.config.isolate_6513197081.functions import part_2 as unit_0855831083a6
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_vendor_loader_src_config_isolate_ts_t2p__88372633b5 = True
    try:
        value_5 = local_t2p_l599_5709d435a3_3
        value_6 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncFresh_5308____4cc5b81616(state, value_5, "symbol_3589", "symbol", False, True)
        value_7 = local_t2p_l599_5709d435a3_3
        value_8 = local_t2p_l596_a29b823e1a_0
        value_9 = _Cell(value_8)
        value_10 = local_t2p_l597_1c17ea01e4_1
        value_11 = _Cell(value_10)
        value_12 = local_t2p_l598_9c43c683aa_2
        value_13 = _Cell(value_12)
        def value_14(capture0, capture1, capture2):
            def invoke(argument3):
                return unit_0855831083a6.fn_vendor_loader_src_config_isolate_ts_t2p__3cf9972330(state, capture0, capture1, capture2, _Cell(argument3))
            def clone():
                value_15 = capture0._value if not capture0._state else capture0.get()
                value_16 = _storage._copy_e18b50ad06c684(value_15, True)
                value_17 = _Cell(value_16)
                value_18 = capture1._value if not capture1._state else capture1.get()
                value_19 = _Cell(value_18)
                value_20 = capture2._value if not capture2._state else capture2.get()
                value_21 = _Cell(value_20)
                return value_14(value_17, value_19, value_21)
            return _Function(unit_0855831083a6.fn_vendor_loader_src_config_isolate_ts_t2p__3cf9972330, invoke, clone, state._function_code(unit_0855831083a6.fn_vendor_loader_src_config_isolate_ts_t2p__3cf9972330), (state, capture0, capture1, capture2,))
        value_22 = value_14(value_9, value_11, value_13)
        value_23 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_7, value_22, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_loader_src_config_isolate_ts_t2p__3ad2705e4b = False
def fn_vendor_loader_src_config_isolate_ts_t2p__3ad2705e4b(state, local_t2p_l617_d121c3d9aa_0, local_t2p_l618_d76d2823e2_1, local_t2p_l619_1075a75d17_2, local_t2p_l620_e3a4465859_3, _by_value=False) -> None:
    "Generated function: fn_vendor_loader_src_config_isolate_ts_t2p__3ad2705e4b"
    if not _by_value:
        local_t2p_l617_d121c3d9aa_0 = local_t2p_l617_d121c3d9aa_0._value if not local_t2p_l617_d121c3d9aa_0._state else local_t2p_l617_d121c3d9aa_0.get()
        local_t2p_l618_d76d2823e2_1 = local_t2p_l618_d76d2823e2_1._value if not local_t2p_l618_d76d2823e2_1._state else local_t2p_l618_d76d2823e2_1.get()
        local_t2p_l619_1075a75d17_2 = local_t2p_l619_1075a75d17_2._value if not local_t2p_l619_1075a75d17_2._state else local_t2p_l619_1075a75d17_2.get()
        local_t2p_l620_e3a4465859_3 = local_t2p_l620_e3a4465859_3._value if not local_t2p_l620_e3a4465859_3._state else local_t2p_l620_e3a4465859_3.get()
    global _linked_fn_vendor_loader_src_config_isolate_ts_t2p__3ad2705e4b, unit_4d89f1d7a209, unit_978244ecfe9e, unit_9cf40e83cb9a, unit_a28d0c353178, unit_a3f5c78ce292, unit_d7066306e858, unit_d79bc5f7d0bd
    if not _linked_fn_vendor_loader_src_config_isolate_ts_t2p__3ad2705e4b:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from harness._translated.units.vendor.loader.src.config.isolate_6513197081.functions import part_6 as unit_d7066306e858
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_vendor_loader_src_config_isolate_ts_t2p__3ad2705e4b = True
    try:
        value_5 = local_t2p_l620_e3a4465859_3
        value_6 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_7238____71252ce387(state, value_5, "entry_2917", True)
        value_7 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_6, "ctx", True)
        local_t2p_l621_978a7447ec_7 = value_7
        value_9 = local_t2p_l620_e3a4465859_3
        value_10 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_7238____71252ce387(state, value_9, "delim_3468", True)
        local_t2p_l622_45ac3b43a3_10 = value_10
        value_12 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "Symbol", True, True)
        value_13 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_14 = ""
        value_15 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_14,))
        value_16 = local_t2p_l620_e3a4465859_3
        value_17 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncCell_4869____fdabf40607(state, value_16, "name_3370", True)
        value_18 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_17, True)
        value_19 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTemplateText_160751____a35373537a(state, value_18, True)
        value_20 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_15, value_19, True)
        value_21 = "#"
        value_22 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_21,))
        value_23 = local_t2p_l620_e3a4465859_3
        value_24 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_7238____71252ce387(state, value_23, "entry_2917", True)
        value_25 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_24, "id", True)
        value_26 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTemplateText_160751____a35373537a(state, value_25, True)
        value_27 = ""
        value_28 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_27,))
        value_29 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_26, value_28, True)
        value_30 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_22, value_29, True)
        value_31 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_20, value_30, True)
        value_32 = _Cell(value_31)
        value_33 = _Vector([value_32], 1)
        local_t2p_l623_9ee99d117b_33 = _Cell(value_33)
        value_35 = local_t2p_l623_9ee99d117b_33
        value_36 = value_35
        value_37 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_12, value_13, value_36, "Symbol", True, True)
        local_t2p_l624_a8286437f2_37 = value_37
        value_39 = local_t2p_l621_978a7447ec_7
        value_40 = local_t2p_l622_45ac3b43a3_10
        value_41 = local_t2p_l624_a8286437f2_37
        value_42 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSetKeyMode_354490____2404afdcf5(state, value_39, value_40, value_41, True, True)
        value_43 = local_t2p_l624_a8286437f2_37
        value_44 = value_43
        value_45 = value_44
        value_46 = local_t2p_l620_e3a4465859_3
        value_47 = local_t2p_l617_d121c3d9aa_0
        value_48 = _Cell(value_47)
        value_49 = local_t2p_l618_d76d2823e2_1
        value_50 = _Cell(value_49)
        value_51 = local_t2p_l619_1075a75d17_2
        value_52 = _Cell(value_51)
        def value_53(capture0, capture1, capture2):
            def invoke(argument3):
                return unit_d7066306e858.fn_vendor_loader_src_config_isolate_ts_t2p__22f5306277(state, capture0, capture1, capture2, _Cell(argument3))
            def clone():
                value_54 = capture0._value if not capture0._state else capture0.get()
                value_55 = _storage._copy_e18b50ad06c684(value_54, True)
                value_56 = _Cell(value_55)
                value_57 = capture1._value if not capture1._state else capture1.get()
                value_58 = _Cell(value_57)
                value_59 = capture2._value if not capture2._state else capture2.get()
                value_60 = _Cell(value_59)
                return value_53(value_56, value_58, value_60)
            return _Function(unit_d7066306e858.fn_vendor_loader_src_config_isolate_ts_t2p__22f5306277, invoke, clone, state._function_code(unit_d7066306e858.fn_vendor_loader_src_config_isolate_ts_t2p__22f5306277), (state, capture0, capture1, capture2,))
        value_61 = value_53(value_48, value_50, value_52)
        value_62 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_46, value_61, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_loader_src_config_isolate_ts_t2p__bd13bdabd3 = False
def fn_vendor_loader_src_config_isolate_ts_t2p__bd13bdabd3(state, local_t2p_l695_c036deef79_0, local_t2p_l696_cdc11a75b6_1, local_t2p_l697_7c5a81d2ed_2, local_t2p_l698_842daee19c_3, _by_value=False) -> None:
    "Generated function: fn_vendor_loader_src_config_isolate_ts_t2p__bd13bdabd3"
    if not _by_value:
        local_t2p_l695_c036deef79_0 = local_t2p_l695_c036deef79_0._value if not local_t2p_l695_c036deef79_0._state else local_t2p_l695_c036deef79_0.get()
        local_t2p_l696_cdc11a75b6_1 = local_t2p_l696_cdc11a75b6_1._value if not local_t2p_l696_cdc11a75b6_1._state else local_t2p_l696_cdc11a75b6_1.get()
        local_t2p_l697_7c5a81d2ed_2 = local_t2p_l697_7c5a81d2ed_2._value if not local_t2p_l697_7c5a81d2ed_2._state else local_t2p_l697_7c5a81d2ed_2.get()
        local_t2p_l698_842daee19c_3 = local_t2p_l698_842daee19c_3._value if not local_t2p_l698_842daee19c_3._state else local_t2p_l698_842daee19c_3.get()
    global _linked_fn_vendor_loader_src_config_isolate_ts_t2p__bd13bdabd3, unit_1fbbf905b949, unit_51fda80c043a, unit_7b3fe7ddb961, unit_9cf40e83cb9a, unit_a28d0c353178, unit_ac2a4879f67a, unit_d79bc5f7d0bd
    if not _linked_fn_vendor_loader_src_config_isolate_ts_t2p__bd13bdabd3:
        from harness._translated.units.vendor.loader.src.config.isolate_6513197081.functions import part_7 as unit_1fbbf905b949
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_vendor_loader_src_config_isolate_ts_t2p__bd13bdabd3 = True
    try:
        value_5 = local_t2p_l698_842daee19c_3
        value_6 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "Object", True, True)
        local_t2p_l699_7be156771c_6 = value_6
        value_8 = local_t2p_l699_7be156771c_6
        value_9 = "create"
        value_10 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_9,))
        value_11 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_8, value_10, True)
        local_t2p_l700_7aaa304b72_11 = value_11
        value_13 = local_t2p_l699_7be156771c_6
        value_14 = local_t2p_l700_7aaa304b72_11
        value_15 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_13, value_14, True)
        local_t2p_l701_5f794eb7c4_15 = value_15
        value_17 = local_t2p_l701_5f794eb7c4_15
        value_18 = local_t2p_l699_7be156771c_6
        value_19 = local_t2p_l700_7aaa304b72_11
        value_20 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_1
        value_21 = _Cell(value_20)
        value_22 = _Vector([value_21], 1)
        local_t2p_l702_aeca9e656a_22 = _Cell(value_22)
        value_24 = local_t2p_l702_aeca9e656a_22
        value_25 = value_24
        value_26 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_17, value_18, value_19, value_25, True)
        value_27 = value_26
        value_28 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncSetValue_8875____c00cfb70de(state, value_5, value_27, True)
        value_29 = local_t2p_l698_842daee19c_3
        value_30 = local_t2p_l695_c036deef79_0
        value_31 = _Cell(value_30)
        value_32 = local_t2p_l696_cdc11a75b6_1
        value_33 = _Cell(value_32)
        value_34 = local_t2p_l697_7c5a81d2ed_2
        value_35 = _Cell(value_34)
        def value_36(capture0, capture1, capture2):
            def invoke(argument3):
                return unit_1fbbf905b949.fn_vendor_loader_src_config_isolate_ts_t2p__7998a1797a(state, capture0, capture1, capture2, _Cell(argument3))
            def clone():
                value_37 = capture0._value if not capture0._state else capture0.get()
                value_38 = _storage._copy_e18b50ad06c684(value_37, True)
                value_39 = _Cell(value_38)
                value_40 = capture1._value if not capture1._state else capture1.get()
                value_41 = _Cell(value_40)
                value_42 = capture2._value if not capture2._state else capture2.get()
                value_43 = _Cell(value_42)
                return value_36(value_39, value_41, value_43)
            return _Function(unit_1fbbf905b949.fn_vendor_loader_src_config_isolate_ts_t2p__7998a1797a, invoke, clone, state._function_code(unit_1fbbf905b949.fn_vendor_loader_src_config_isolate_ts_t2p__7998a1797a), (state, capture0, capture1, capture2,))
        value_44 = value_36(value_31, value_33, value_35)
        value_45 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_29, value_44, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_loader_src_config_isolate_ts_t2p__321e71f97b = False
def fn_vendor_loader_src_config_isolate_ts_t2p__321e71f97b(state, local_t2p_l778_53aa33fb10_0, local_t2p_l779_c8c1da2317_1, local_t2p_l780_fbfd6948bc_2, local_t2p_l781_c47e86511d_3, local_t2p_l782_9fb05ece17_4, _by_value=False):
    "Generated function: fn_vendor_loader_src_config_isolate_ts_t2p__321e71f97b"
    if not _by_value:
        local_t2p_l778_53aa33fb10_0 = local_t2p_l778_53aa33fb10_0._value if not local_t2p_l778_53aa33fb10_0._state else local_t2p_l778_53aa33fb10_0.get()
        local_t2p_l779_c8c1da2317_1 = local_t2p_l779_c8c1da2317_1._value if not local_t2p_l779_c8c1da2317_1._state else local_t2p_l779_c8c1da2317_1.get()
        local_t2p_l780_fbfd6948bc_2 = local_t2p_l780_fbfd6948bc_2._value if not local_t2p_l780_fbfd6948bc_2._state else local_t2p_l780_fbfd6948bc_2.get()
        local_t2p_l781_c47e86511d_3 = local_t2p_l781_c47e86511d_3._value if not local_t2p_l781_c47e86511d_3._state else local_t2p_l781_c47e86511d_3.get()
        local_t2p_l782_9fb05ece17_4 = local_t2p_l782_9fb05ece17_4._value if not local_t2p_l782_9fb05ece17_4._state else local_t2p_l782_9fb05ece17_4.get()
    global _linked_fn_vendor_loader_src_config_isolate_ts_t2p__321e71f97b, unit_4e9905632483, unit_51fda80c043a, unit_a28d0c353178
    if not _linked_fn_vendor_loader_src_config_isolate_ts_t2p__321e71f97b:
        from harness._translated.units.vendor.loader.src.config.isolate_6513197081.functions import part_4 as unit_4e9905632483
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_vendor_loader_src_config_isolate_ts_t2p__321e71f97b = True
    try:
        value_6 = local_t2p_l781_c47e86511d_3
        value_7 = local_t2p_l782_9fb05ece17_4
        value_8 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncCreateCall_4046___db38678a25(state, value_6, value_7, True)
        local_t2p_l783_2669cbf378_8 = value_8
        value_10 = None
        try:
            try:
                value_12 = local_t2p_l783_2669cbf378_8
                value_13 = local_t2p_l782_9fb05ece17_4
                value_14 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_13, 0.0, True)
                value_15 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncTemp_7517____62f75387a0(state, value_12, "@t2:async:2917:2922:parameterInput", value_14, True)
                value_16 = local_t2p_l783_2669cbf378_8
                value_17 = local_t2p_l782_9fb05ece17_4
                value_18 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_17, 1.0, True)
                value_19 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncTemp_7517____62f75387a0(state, value_16, "@t2:async:2924:2928:parameterInput", value_18, True)
                value_20 = local_t2p_l783_2669cbf378_8
                value_21 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncFresh_5308____4cc5b81616(state, value_20, "entry_2917", "entry", True, True)
                value_22 = local_t2p_l783_2669cbf378_8
                value_23 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncFresh_5308____4cc5b81616(state, value_22, "next_2924", "next", True, True)
                value_24 = local_t2p_l783_2669cbf378_8
                value_25 = local_t2p_l778_53aa33fb10_0
                value_26 = _Cell(value_25)
                value_27 = local_t2p_l779_c8c1da2317_1
                value_28 = _Cell(value_27)
                value_29 = local_t2p_l780_fbfd6948bc_2
                value_30 = _Cell(value_29)
                def value_31(capture0, capture1, capture2):
                    def invoke(argument3):
                        return unit_4e9905632483.fn_vendor_loader_src_config_isolate_ts_t2p__0a3fb0045f(state, capture0, capture1, capture2, _Cell(argument3))
                    def clone():
                        value_32 = capture0._value if not capture0._state else capture0.get()
                        value_33 = _storage._copy_e18b50ad06c684(value_32, True)
                        value_34 = _Cell(value_33)
                        value_35 = capture1._value if not capture1._state else capture1.get()
                        value_36 = _Cell(value_35)
                        value_37 = capture2._value if not capture2._state else capture2.get()
                        value_38 = _Cell(value_37)
                        return value_31(value_34, value_36, value_38)
                    return _Function(unit_4e9905632483.fn_vendor_loader_src_config_isolate_ts_t2p__0a3fb0045f, invoke, clone, state._function_code(unit_4e9905632483.fn_vendor_loader_src_config_isolate_ts_t2p__0a3fb0045f), (state, capture0, capture1, capture2,))
                value_39 = value_31(value_26, value_28, value_30)
                value_40 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncStart_22679____71b9adcd91(state, value_24, value_39, True)
                raise _Return(value_40)
            except _Thrown as value_11:
                if value_11.type_key == "_exception_e18b50ad06c684":
                    local_t2p_l784_c1f4f6aa18_40 = _Cell(value_11.value)
                    value_42 = local_t2p_l783_2669cbf378_8
                    value_43 = local_t2p_l784_c1f4f6aa18_40._value if not local_t2p_l784_c1f4f6aa18_40._state else local_t2p_l784_c1f4f6aa18_40.get()
                    value_44 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncThrow_13919____035f3d4f67(state, value_42, value_43, True)
                    value_45 = local_t2p_l783_2669cbf378_8
                    value_46 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncResult_8779____c593356314(state, value_45, True)
                    raise _Return(value_46)
                else:
                    raise
        except BaseException as value_11:
            value_10 = value_11
        if not isinstance(value_10, (_Exit, _Abort)):
            try:
                with _Unwinding(state, value_10):
                    pass
            except BaseException as value_11:
                value_10 = value_11
        if value_10 is not None:
            raise value_10
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_loader_src_config_isolate_ts_Loca_dcf4a0f9fb = False
def fn_vendor_loader_src_config_isolate_ts_Loca_dcf4a0f9fb(state):
    "Generated function: fn_vendor_loader_src_config_isolate_ts_Loca_dcf4a0f9fb"
    global _linked_fn_vendor_loader_src_config_isolate_ts_Loca_dcf4a0f9fb, unit_fa6768f26563
    if not _linked_fn_vendor_loader_src_config_isolate_ts_Loca_dcf4a0f9fb:
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_vendor_loader_src_config_isolate_ts_Loca_dcf4a0f9fb = True
    try:
        value_1 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "LocalRealm", True, True)
        return value_1
        return None
    except _Return as returned:
        return returned.value
