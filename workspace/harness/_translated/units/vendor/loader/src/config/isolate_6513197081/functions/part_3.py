# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from harness._translated._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _leave, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from harness._translated import _values as _storage
_linked_fn_vendor_loader_src_config_isolate_ts_t2p__60c6e0212e = False
def fn_vendor_loader_src_config_isolate_ts_t2p__60c6e0212e(state) -> None:
    "Generated function: fn_vendor_loader_src_config_isolate_ts_t2p__60c6e0212e"
    global _linked_fn_vendor_loader_src_config_isolate_ts_t2p__60c6e0212e, unit_5f1acd6a945c, unit_6cd9b1975144, unit_fa6768f26563
    if not _linked_fn_vendor_loader_src_config_isolate_ts_t2p__60c6e0212e:
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from harness._translated.units.vendor.loader.src.config import isolate_6513197081 as unit_6cd9b1975144
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_vendor_loader_src_config_isolate_ts_t2p__60c6e0212e = True
    try:
        value_1 = state.global_vendor_loader_src_config_isolate_ts_t2p__31e2430248
        value_1 = value_1._value if not value_1._state else value_1.get()
        value_2 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleSetEntry_2655___ad1e06fb20(state, value_1, True)
        value_3 = state.global_vendor_loader_src_config_isolate_ts_t2p__31e2430248
        value_3 = value_3._value if not value_3._state else value_3.get()
        value_4 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleLink_10_6092b55bac(state, value_3, True)
        value_5 = state.global_vendor_loader_src_config_isolate_ts_t2p__31e2430248
        value_5 = value_5._value if not value_5._state else value_5.get()
        value_6 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleStart_14678____e20f16cd43(state, value_5, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_loader_src_config_isolate_ts_t2p__17b9b8ed40 = False
def fn_vendor_loader_src_config_isolate_ts_t2p__17b9b8ed40(state, local_t2p_l253_976a7ba71d_0, local_t2p_l254_9eb1c5a67d_1, local_t2p_l255_f3b5395029_2, local_t2p_l256_f6bd75e590_3, _by_value=False) -> None:
    "Generated function: fn_vendor_loader_src_config_isolate_ts_t2p__17b9b8ed40"
    if not _by_value:
        local_t2p_l256_f6bd75e590_3 = local_t2p_l256_f6bd75e590_3._value if not local_t2p_l256_f6bd75e590_3._state else local_t2p_l256_f6bd75e590_3.get()
    global _linked_fn_vendor_loader_src_config_isolate_ts_t2p__17b9b8ed40, unit_a28d0c353178, unit_d79bc5f7d0bd
    if not _linked_fn_vendor_loader_src_config_isolate_ts_t2p__17b9b8ed40:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_vendor_loader_src_config_isolate_ts_t2p__17b9b8ed40 = True
    try:
        value_5 = local_t2p_l256_f6bd75e590_3
        value_6 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_7 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReturn_13797____5118ba0995(state, value_5, value_6, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_loader_src_config_isolate_ts_t2p__da1b578983 = False
def fn_vendor_loader_src_config_isolate_ts_t2p__da1b578983(state, local_t2p_l370_2b87c65c33_0, local_t2p_l371_6ecd3c440e_1, local_t2p_l372_e9c71ca793_2, local_t2p_l373_fd1ef3ff75_3, _by_value=False) -> None:
    "Generated function: fn_vendor_loader_src_config_isolate_ts_t2p__da1b578983"
    if not _by_value:
        local_t2p_l370_2b87c65c33_0 = local_t2p_l370_2b87c65c33_0._value if not local_t2p_l370_2b87c65c33_0._state else local_t2p_l370_2b87c65c33_0.get()
        local_t2p_l371_6ecd3c440e_1 = local_t2p_l371_6ecd3c440e_1._value if not local_t2p_l371_6ecd3c440e_1._state else local_t2p_l371_6ecd3c440e_1.get()
        local_t2p_l372_e9c71ca793_2 = local_t2p_l372_e9c71ca793_2._value if not local_t2p_l372_e9c71ca793_2._state else local_t2p_l372_e9c71ca793_2.get()
        local_t2p_l373_fd1ef3ff75_3 = local_t2p_l373_fd1ef3ff75_3._value if not local_t2p_l373_fd1ef3ff75_3._state else local_t2p_l373_fd1ef3ff75_3.get()
    global _linked_fn_vendor_loader_src_config_isolate_ts_t2p__da1b578983, unit_1ff4e8910549, unit_a28d0c353178, unit_a3f5c78ce292, unit_d79bc5f7d0bd, unit_eb829ee37b31
    if not _linked_fn_vendor_loader_src_config_isolate_ts_t2p__da1b578983:
        from harness._translated.units.vendor.loader.src.config.isolate_6513197081.functions import part_8 as unit_1ff4e8910549
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        _linked_fn_vendor_loader_src_config_isolate_ts_t2p__da1b578983 = True
    try:
        value_5 = local_t2p_l373_fd1ef3ff75_3
        value_6 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_7238____71252ce387(state, value_5, "entry_2917", True)
        value_7 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_6, "ctx", True)
        value_8 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_7, "reflect", True)
        value_9 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_8, "store", True)
        value_10 = local_t2p_l373_fd1ef3ff75_3
        value_11 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_7238____71252ce387(state, value_10, "symbol1_4517", True)
        value_12 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsDeleteKeyMode_354965____481a7d089b(state, value_9, value_11, True, True)
        value_13 = value_12
        value_14 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_13,))
        value_15 = local_t2p_l373_fd1ef3ff75_3
        value_16 = local_t2p_l370_2b87c65c33_0
        value_17 = _Cell(value_16)
        value_18 = local_t2p_l371_6ecd3c440e_1
        value_19 = _Cell(value_18)
        value_20 = local_t2p_l372_e9c71ca793_2
        value_21 = _Cell(value_20)
        def value_22(capture0, capture1, capture2):
            def invoke(argument3):
                return unit_1ff4e8910549.fn_vendor_loader_src_config_isolate_ts_t2p__98e2b2d727(state, capture0, capture1, capture2, _Cell(argument3))
            def clone():
                value_23 = capture0._value if not capture0._state else capture0.get()
                value_24 = _storage._copy_e18b50ad06c684(value_23, True)
                value_25 = _Cell(value_24)
                value_26 = capture1._value if not capture1._state else capture1.get()
                value_27 = _Cell(value_26)
                value_28 = capture2._value if not capture2._state else capture2.get()
                value_29 = _Cell(value_28)
                return value_22(value_25, value_27, value_29)
            return _Function(unit_1ff4e8910549.fn_vendor_loader_src_config_isolate_ts_t2p__98e2b2d727, invoke, clone, state._function_code(unit_1ff4e8910549.fn_vendor_loader_src_config_isolate_ts_t2p__98e2b2d727), (state, capture0, capture1, capture2,))
        value_30 = value_22(value_17, value_19, value_21)
        value_31 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_15, value_30, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_loader_src_config_isolate_ts_t2p__a93abc90ee = False
def fn_vendor_loader_src_config_isolate_ts_t2p__a93abc90ee(state, local_t2p_l551_4aa9d21e64_0, local_t2p_l552_26016538c9_1, local_t2p_l553_2a47907632_2, local_t2p_l554_0f472eb6b2_3, _by_value=False) -> None:
    "Generated function: fn_vendor_loader_src_config_isolate_ts_t2p__a93abc90ee"
    if not _by_value:
        local_t2p_l551_4aa9d21e64_0 = local_t2p_l551_4aa9d21e64_0._value if not local_t2p_l551_4aa9d21e64_0._state else local_t2p_l551_4aa9d21e64_0.get()
        local_t2p_l552_26016538c9_1 = local_t2p_l552_26016538c9_1._value if not local_t2p_l552_26016538c9_1._state else local_t2p_l552_26016538c9_1.get()
        local_t2p_l553_2a47907632_2 = local_t2p_l553_2a47907632_2._value if not local_t2p_l553_2a47907632_2._state else local_t2p_l553_2a47907632_2.get()
        local_t2p_l554_0f472eb6b2_3 = local_t2p_l554_0f472eb6b2_3._value if not local_t2p_l554_0f472eb6b2_3._state else local_t2p_l554_0f472eb6b2_3.get()
    global _linked_fn_vendor_loader_src_config_isolate_ts_t2p__a93abc90ee, unit_1fbbf905b949, unit_a28d0c353178, unit_a3f5c78ce292, unit_ea9546d6fc02
    if not _linked_fn_vendor_loader_src_config_isolate_ts_t2p__a93abc90ee:
        from harness._translated.units.vendor.loader.src.config.isolate_6513197081.functions import part_7 as unit_1fbbf905b949
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from harness._translated.units.vendor.loader.src.config.isolate_6513197081.functions import part_0 as unit_ea9546d6fc02
        _linked_fn_vendor_loader_src_config_isolate_ts_t2p__a93abc90ee = True
    try:
        value_5 = local_t2p_l554_0f472eb6b2_3
        value_6 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncValue_8697____add93f7c70(state, value_5, True)
        value_7 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_6, True)
        if value_7:
            value_8 = local_t2p_l554_0f472eb6b2_3
            value_9 = local_t2p_l551_4aa9d21e64_0
            value_10 = _Cell(value_9)
            value_11 = local_t2p_l552_26016538c9_1
            value_12 = _Cell(value_11)
            value_13 = local_t2p_l553_2a47907632_2
            value_14 = _Cell(value_13)
            def value_15(capture0, capture1, capture2):
                def invoke(argument3):
                    return unit_1fbbf905b949.fn_vendor_loader_src_config_isolate_ts_t2p__7df258ffda(state, capture0, capture1, capture2, _Cell(argument3))
                def clone():
                    value_16 = capture0._value if not capture0._state else capture0.get()
                    value_17 = _storage._copy_e18b50ad06c684(value_16, True)
                    value_18 = _Cell(value_17)
                    value_19 = capture1._value if not capture1._state else capture1.get()
                    value_20 = _Cell(value_19)
                    value_21 = capture2._value if not capture2._state else capture2.get()
                    value_22 = _Cell(value_21)
                    return value_15(value_18, value_20, value_22)
                return _Function(unit_1fbbf905b949.fn_vendor_loader_src_config_isolate_ts_t2p__7df258ffda, invoke, clone, state._function_code(unit_1fbbf905b949.fn_vendor_loader_src_config_isolate_ts_t2p__7df258ffda), (state, capture0, capture1, capture2,))
            value_23 = value_15(value_10, value_12, value_14)
            value_24 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_8, value_23, True)
        else:
            value_25 = local_t2p_l554_0f472eb6b2_3
            value_26 = local_t2p_l551_4aa9d21e64_0
            value_27 = _Cell(value_26)
            value_28 = local_t2p_l552_26016538c9_1
            value_29 = _Cell(value_28)
            value_30 = local_t2p_l553_2a47907632_2
            value_31 = _Cell(value_30)
            def value_32(capture0, capture1, capture2):
                def invoke(argument3):
                    return unit_ea9546d6fc02.fn_vendor_loader_src_config_isolate_ts_t2p__2f9e516673(state, capture0, capture1, capture2, _Cell(argument3))
                def clone():
                    value_33 = capture0._value if not capture0._state else capture0.get()
                    value_34 = _storage._copy_e18b50ad06c684(value_33, True)
                    value_35 = _Cell(value_34)
                    value_36 = capture1._value if not capture1._state else capture1.get()
                    value_37 = _Cell(value_36)
                    value_38 = capture2._value if not capture2._state else capture2.get()
                    value_39 = _Cell(value_38)
                    return value_32(value_35, value_37, value_39)
                return _Function(unit_ea9546d6fc02.fn_vendor_loader_src_config_isolate_ts_t2p__2f9e516673, invoke, clone, state._function_code(unit_ea9546d6fc02.fn_vendor_loader_src_config_isolate_ts_t2p__2f9e516673), (state, capture0, capture1, capture2,))
            value_40 = value_32(value_27, value_29, value_31)
            value_41 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_25, value_40, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_loader_src_config_isolate_ts_t2p__12c706fa59 = False
def fn_vendor_loader_src_config_isolate_ts_t2p__12c706fa59(state, local_t2p_l563_4270d02cdb_0, local_t2p_l564_efa1141083_1, local_t2p_l565_579a05e406_2, local_t2p_l566_9f1d9cc683_3, _by_value=False) -> None:
    "Generated function: fn_vendor_loader_src_config_isolate_ts_t2p__12c706fa59"
    if not _by_value:
        local_t2p_l563_4270d02cdb_0 = local_t2p_l563_4270d02cdb_0._value if not local_t2p_l563_4270d02cdb_0._state else local_t2p_l563_4270d02cdb_0.get()
        local_t2p_l564_efa1141083_1 = local_t2p_l564_efa1141083_1._value if not local_t2p_l564_efa1141083_1._state else local_t2p_l564_efa1141083_1.get()
        local_t2p_l565_579a05e406_2 = local_t2p_l565_579a05e406_2._value if not local_t2p_l565_579a05e406_2._state else local_t2p_l565_579a05e406_2.get()
        local_t2p_l566_9f1d9cc683_3 = local_t2p_l566_9f1d9cc683_3._value if not local_t2p_l566_9f1d9cc683_3._state else local_t2p_l566_9f1d9cc683_3.get()
    global _linked_fn_vendor_loader_src_config_isolate_ts_t2p__12c706fa59, unit_a28d0c353178, unit_a3f5c78ce292, unit_b9779561961f
    if not _linked_fn_vendor_loader_src_config_isolate_ts_t2p__12c706fa59:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from harness._translated.units.vendor.loader.src.config.isolate_6513197081.functions import part_d as unit_b9779561961f
        _linked_fn_vendor_loader_src_config_isolate_ts_t2p__12c706fa59 = True
    try:
        value_5 = local_t2p_l566_9f1d9cc683_3
        value_6 = local_t2p_l566_9f1d9cc683_3
        value_7 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_7238____71252ce387(state, value_6, "impl_3645", True)
        value_8 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_7, "ctx", True)
        value_9 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_8, "fiber", True)
        value_10 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncSetValue_8875____c00cfb70de(state, value_5, value_9, True)
        value_11 = local_t2p_l566_9f1d9cc683_3
        value_12 = local_t2p_l563_4270d02cdb_0
        value_13 = _Cell(value_12)
        value_14 = local_t2p_l564_efa1141083_1
        value_15 = _Cell(value_14)
        value_16 = local_t2p_l565_579a05e406_2
        value_17 = _Cell(value_16)
        def value_18(capture0, capture1, capture2):
            def invoke(argument3):
                return unit_b9779561961f.fn_vendor_loader_src_config_isolate_ts_t2p__1413c88984(state, capture0, capture1, capture2, _Cell(argument3))
            def clone():
                value_19 = capture0._value if not capture0._state else capture0.get()
                value_20 = _storage._copy_e18b50ad06c684(value_19, True)
                value_21 = _Cell(value_20)
                value_22 = capture1._value if not capture1._state else capture1.get()
                value_23 = _Cell(value_22)
                value_24 = capture2._value if not capture2._state else capture2.get()
                value_25 = _Cell(value_24)
                return value_18(value_21, value_23, value_25)
            return _Function(unit_b9779561961f.fn_vendor_loader_src_config_isolate_ts_t2p__1413c88984, invoke, clone, state._function_code(unit_b9779561961f.fn_vendor_loader_src_config_isolate_ts_t2p__1413c88984), (state, capture0, capture1, capture2,))
        value_26 = value_18(value_13, value_15, value_17)
        value_27 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_11, value_26, True)
        return None
    except _Return as returned:
        return returned.value
