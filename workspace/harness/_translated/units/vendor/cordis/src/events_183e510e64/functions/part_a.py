# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from harness._translated._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _leave, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from harness._translated import _values as _storage
_linked_fn_vendor_cordis_src_events_ts_t2p_async_94_131b64367f = False
def fn_vendor_cordis_src_events_ts_t2p_async_94_131b64367f(state, local_t2p_l253_976a7ba71d_0, local_t2p_l254_9eb1c5a67d_1, _by_value=False) -> None:
    "Generated function: fn_vendor_cordis_src_events_ts_t2p_async_94_131b64367f"
    if not _by_value:
        local_t2p_l253_976a7ba71d_0 = local_t2p_l253_976a7ba71d_0._value if not local_t2p_l253_976a7ba71d_0._state else local_t2p_l253_976a7ba71d_0.get()
        local_t2p_l254_9eb1c5a67d_1 = local_t2p_l254_9eb1c5a67d_1._value if not local_t2p_l254_9eb1c5a67d_1._state else local_t2p_l254_9eb1c5a67d_1.get()
    global _linked_fn_vendor_cordis_src_events_ts_t2p_async_94_131b64367f, unit_3ab0ee1a2b48, unit_6c6a998cfa17, unit_a28d0c353178, unit_de618a50001c
    if not _linked_fn_vendor_cordis_src_events_ts_t2p_async_94_131b64367f:
        from harness._translated.units.vendor.cordis.src.events_183e510e64.functions import part_b as unit_3ab0ee1a2b48
        from harness._translated.units.vendor.cordis.src.events_183e510e64.functions import part_e as unit_6c6a998cfa17
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        _linked_fn_vendor_cordis_src_events_ts_t2p_async_94_131b64367f = True
    try:
        value_3 = local_t2p_l254_9eb1c5a67d_1
        value_4 = local_t2p_l254_9eb1c5a67d_1
        value_5 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncValue_8697____add93f7c70(state, value_4, True)
        value_6 = unit_de618a50001c.fn_t2p_rt_core_ts_jsArrayOf_401150____0f13aff472(state, value_5, True)
        value_7 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncTemp_7517____62f75387a0(state, value_3, "@t2:async:9513:9535:arrayPattern", value_6, True)
        value_8 = local_t2p_l254_9eb1c5a67d_1
        value_9 = local_t2p_l253_976a7ba71d_0
        value_10 = _Cell(value_9)
        def value_11(capture0):
            def invoke(argument1):
                return unit_6c6a998cfa17.fn_vendor_cordis_src_events_ts_t2p_async_94_669542a64b(state, capture0, _Cell(argument1))
            def clone():
                value_12 = capture0._value if not capture0._state else capture0.get()
                value_13 = _Cell(value_12)
                return value_11(value_13)
            return _Function(unit_6c6a998cfa17.fn_vendor_cordis_src_events_ts_t2p_async_94_669542a64b, invoke, clone, state._function_code(unit_6c6a998cfa17.fn_vendor_cordis_src_events_ts_t2p_async_94_669542a64b), (state, capture0,))
        value_14 = value_11(value_10)
        value_15 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncPushFinally_20355_6e2fc1502b(state, value_8, value_14, True)
        value_16 = local_t2p_l254_9eb1c5a67d_1
        value_17 = local_t2p_l253_976a7ba71d_0
        value_18 = _Cell(value_17)
        def value_19(capture0):
            def invoke(argument1):
                return unit_3ab0ee1a2b48.fn_vendor_cordis_src_events_ts_t2p_async_94_1de58a9fa8(state, capture0, _Cell(argument1))
            def clone():
                value_20 = capture0._value if not capture0._state else capture0.get()
                value_21 = _Cell(value_20)
                return value_19(value_21)
            return _Function(unit_3ab0ee1a2b48.fn_vendor_cordis_src_events_ts_t2p_async_94_1de58a9fa8, invoke, clone, state._function_code(unit_3ab0ee1a2b48.fn_vendor_cordis_src_events_ts_t2p_async_94_1de58a9fa8), (state, capture0,))
        value_22 = value_19(value_18)
        value_23 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_16, value_22, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_cordis_src_events_ts_t2p_async_11_547024f2f6 = False
def fn_vendor_cordis_src_events_ts_t2p_async_11_547024f2f6(state, local_t2p_l347_8684e3be51_0, local_t2p_l348_5ae7dcd2e8_1, _by_value=False) -> None:
    "Generated function: fn_vendor_cordis_src_events_ts_t2p_async_11_547024f2f6"
    if not _by_value:
        local_t2p_l347_8684e3be51_0 = local_t2p_l347_8684e3be51_0._value if not local_t2p_l347_8684e3be51_0._state else local_t2p_l347_8684e3be51_0.get()
        local_t2p_l348_5ae7dcd2e8_1 = local_t2p_l348_5ae7dcd2e8_1._value if not local_t2p_l348_5ae7dcd2e8_1._state else local_t2p_l348_5ae7dcd2e8_1.get()
    global _linked_fn_vendor_cordis_src_events_ts_t2p_async_11_547024f2f6, unit_0dd3dce74113, unit_a28d0c353178, unit_a3f5c78ce292, unit_f04bce8feb40
    if not _linked_fn_vendor_cordis_src_events_ts_t2p_async_11_547024f2f6:
        from harness._translated.units.vendor.cordis.src.events_183e510e64.functions import part_6 as unit_0dd3dce74113
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from harness._translated.units.vendor.cordis.src.events_183e510e64.functions import part_f as unit_f04bce8feb40
        _linked_fn_vendor_cordis_src_events_ts_t2p_async_11_547024f2f6 = True
    try:
        value_3 = local_t2p_l348_5ae7dcd2e8_1
        value_4 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncValue_8697____add93f7c70(state, value_3, True)
        value_5 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_4, True)
        if value_5:
            value_6 = local_t2p_l348_5ae7dcd2e8_1
            value_7 = local_t2p_l347_8684e3be51_0
            value_8 = _Cell(value_7)
            def value_9(capture0):
                def invoke(argument1):
                    return unit_f04bce8feb40.fn_vendor_cordis_src_events_ts_t2p_async_11_081a70643f(state, capture0, _Cell(argument1))
                def clone():
                    value_10 = capture0._value if not capture0._state else capture0.get()
                    value_11 = _Cell(value_10)
                    return value_9(value_11)
                return _Function(unit_f04bce8feb40.fn_vendor_cordis_src_events_ts_t2p_async_11_081a70643f, invoke, clone, state._function_code(unit_f04bce8feb40.fn_vendor_cordis_src_events_ts_t2p_async_11_081a70643f), (state, capture0,))
            value_12 = value_9(value_8)
            value_13 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_6, value_12, True)
        else:
            value_14 = local_t2p_l348_5ae7dcd2e8_1
            value_15 = local_t2p_l347_8684e3be51_0
            value_16 = _Cell(value_15)
            def value_17(capture0):
                def invoke(argument1):
                    return unit_0dd3dce74113.fn_vendor_cordis_src_events_ts_t2p_async_11_19e2c07853(state, capture0, _Cell(argument1))
                def clone():
                    value_18 = capture0._value if not capture0._state else capture0.get()
                    value_19 = _Cell(value_18)
                    return value_17(value_19)
                return _Function(unit_0dd3dce74113.fn_vendor_cordis_src_events_ts_t2p_async_11_19e2c07853, invoke, clone, state._function_code(unit_0dd3dce74113.fn_vendor_cordis_src_events_ts_t2p_async_11_19e2c07853), (state, capture0,))
            value_20 = value_17(value_16)
            value_21 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_14, value_20, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_cordis_src_events_ts_t2p_async_11_0b8dd4ee0e = False
def fn_vendor_cordis_src_events_ts_t2p_async_11_0b8dd4ee0e(state, local_t2p_l349_5e2d6d5316_0, local_t2p_l350_8dda48208b_1, _by_value=False) -> None:
    "Generated function: fn_vendor_cordis_src_events_ts_t2p_async_11_0b8dd4ee0e"
    if not _by_value:
        local_t2p_l349_5e2d6d5316_0 = local_t2p_l349_5e2d6d5316_0._value if not local_t2p_l349_5e2d6d5316_0._state else local_t2p_l349_5e2d6d5316_0.get()
        local_t2p_l350_8dda48208b_1 = local_t2p_l350_8dda48208b_1._value if not local_t2p_l350_8dda48208b_1._state else local_t2p_l350_8dda48208b_1.get()
    global _linked_fn_vendor_cordis_src_events_ts_t2p_async_11_0b8dd4ee0e, unit_5eff9a3dc39c, unit_5f1acd6a945c, unit_978244ecfe9e, unit_a28d0c353178, unit_a3f5c78ce292, unit_d79bc5f7d0bd
    if not _linked_fn_vendor_cordis_src_events_ts_t2p_async_11_0b8dd4ee0e:
        from harness._translated.units.vendor.cosmokit.src import index_58ce598c87 as unit_5eff9a3dc39c
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_vendor_cordis_src_events_ts_t2p_async_11_0b8dd4ee0e = True
    try:
        value_3 = local_t2p_l350_8dda48208b_1
        value_4 = state.global_vendor_cosmokit_src_index_ts_t2p_module__15ef790459
        value_4 = value_4._value if not value_4._state else value_4.get()
        value_5 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleReadImp_0de124bd2a(state, value_4, "isNullable", "isNullable", True)
        value_6 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_7 = local_t2p_l350_8dda48208b_1
        value_8 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_7238____71252ce387(state, value_7, "result_11183", True)
        value_9 = _Cell(value_8)
        value_10 = _Vector([value_9], 1)
        local_t2p_l351_b2d5fd1391_10 = _Cell(value_10)
        value_12 = local_t2p_l351_b2d5fd1391_10
        value_13 = value_12
        value_14 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_5, value_6, value_13, "isNullable", True, True)
        value_15 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_14, True)
        value_16 = not (value_15)
        value_17 = value_16
        value_18 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_17,))
        value_19 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncSetValue_8875____c00cfb70de(state, value_3, value_18, True)
        value_20 = local_t2p_l350_8dda48208b_1
        value_21 = local_t2p_l349_5e2d6d5316_0
        value_22 = _Cell(value_21)
        def value_23(capture0):
            def invoke(argument1):
                return fn_vendor_cordis_src_events_ts_t2p_async_11_547024f2f6(state, capture0, _Cell(argument1))
            def clone():
                value_24 = capture0._value if not capture0._state else capture0.get()
                value_25 = _Cell(value_24)
                return value_23(value_25)
            return _Function(fn_vendor_cordis_src_events_ts_t2p_async_11_547024f2f6, invoke, clone, state._function_code(fn_vendor_cordis_src_events_ts_t2p_async_11_547024f2f6), (state, capture0,))
        value_26 = value_23(value_22)
        value_27 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_20, value_26, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_cordis_src_events_ts_t2p_async_11_9e90ad5f2a = False
def fn_vendor_cordis_src_events_ts_t2p_async_11_9e90ad5f2a(state, local_t2p_l362_879b73cb89_0, local_t2p_l363_609a962c3d_1, _by_value=False) -> None:
    "Generated function: fn_vendor_cordis_src_events_ts_t2p_async_11_9e90ad5f2a"
    if not _by_value:
        local_t2p_l362_879b73cb89_0 = local_t2p_l362_879b73cb89_0._value if not local_t2p_l362_879b73cb89_0._state else local_t2p_l362_879b73cb89_0.get()
        local_t2p_l363_609a962c3d_1 = local_t2p_l363_609a962c3d_1._value if not local_t2p_l363_609a962c3d_1._state else local_t2p_l363_609a962c3d_1.get()
    global _linked_fn_vendor_cordis_src_events_ts_t2p_async_11_9e90ad5f2a, unit_0dd3dce74113, unit_a28d0c353178
    if not _linked_fn_vendor_cordis_src_events_ts_t2p_async_11_9e90ad5f2a:
        from harness._translated.units.vendor.cordis.src.events_183e510e64.functions import part_6 as unit_0dd3dce74113
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_vendor_cordis_src_events_ts_t2p_async_11_9e90ad5f2a = True
    try:
        value_3 = local_t2p_l363_609a962c3d_1
        value_4 = local_t2p_l362_879b73cb89_0
        value_5 = _Cell(value_4)
        def value_6(capture0):
            def invoke(argument1):
                return unit_0dd3dce74113.fn_vendor_cordis_src_events_ts_t2p_async_11_19e2c07853(state, capture0, _Cell(argument1))
            def clone():
                value_7 = capture0._value if not capture0._state else capture0.get()
                value_8 = _Cell(value_7)
                return value_6(value_8)
            return _Function(unit_0dd3dce74113.fn_vendor_cordis_src_events_ts_t2p_async_11_19e2c07853, invoke, clone, state._function_code(unit_0dd3dce74113.fn_vendor_cordis_src_events_ts_t2p_async_11_19e2c07853), (state, capture0,))
        value_9 = value_6(value_5)
        value_10 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncLeave_14039____2c311d4235(state, value_3, value_9, 1.0, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_cordis_src_events_ts_t2p_async_11_723b61724d = False
def fn_vendor_cordis_src_events_ts_t2p_async_11_723b61724d(state, local_t2p_l376_fb16f85676_0, local_t2p_l377_3c3776ac74_1, _by_value=False) -> None:
    "Generated function: fn_vendor_cordis_src_events_ts_t2p_async_11_723b61724d"
    if not _by_value:
        local_t2p_l376_fb16f85676_0 = local_t2p_l376_fb16f85676_0._value if not local_t2p_l376_fb16f85676_0._state else local_t2p_l376_fb16f85676_0.get()
        local_t2p_l377_3c3776ac74_1 = local_t2p_l377_3c3776ac74_1._value if not local_t2p_l377_3c3776ac74_1._state else local_t2p_l377_3c3776ac74_1.get()
    global _linked_fn_vendor_cordis_src_events_ts_t2p_async_11_723b61724d, unit_0dd3dce74113, unit_a28d0c353178
    if not _linked_fn_vendor_cordis_src_events_ts_t2p_async_11_723b61724d:
        from harness._translated.units.vendor.cordis.src.events_183e510e64.functions import part_6 as unit_0dd3dce74113
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_vendor_cordis_src_events_ts_t2p_async_11_723b61724d = True
    try:
        value_3 = local_t2p_l377_3c3776ac74_1
        value_4 = local_t2p_l377_3c3776ac74_1
        value_5 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncValue_8697____add93f7c70(state, value_4, True)
        value_6 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncBeginForOf_17608__7ca99ba829(state, value_3, value_5, "hooks is not iterable", True)
        value_7 = local_t2p_l377_3c3776ac74_1
        value_8 = local_t2p_l376_fb16f85676_0
        value_9 = _Cell(value_8)
        def value_10(capture0):
            def invoke(argument1):
                return unit_0dd3dce74113.fn_vendor_cordis_src_events_ts_t2p_async_11_19e2c07853(state, capture0, _Cell(argument1))
            def clone():
                value_11 = capture0._value if not capture0._state else capture0.get()
                value_12 = _Cell(value_11)
                return value_10(value_12)
            return _Function(unit_0dd3dce74113.fn_vendor_cordis_src_events_ts_t2p_async_11_19e2c07853, invoke, clone, state._function_code(unit_0dd3dce74113.fn_vendor_cordis_src_events_ts_t2p_async_11_19e2c07853), (state, capture0,))
        value_13 = value_10(value_9)
        value_14 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_7, value_13, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_cordis_src_events_ts_t2p_async_11_ba4f6253bc = False
def fn_vendor_cordis_src_events_ts_t2p_async_11_ba4f6253bc(state, local_t2p_l404_5f22ac6c13_0, local_t2p_l405_1e5446f27f_1, _by_value=False) -> None:
    "Generated function: fn_vendor_cordis_src_events_ts_t2p_async_11_ba4f6253bc"
    if not _by_value:
        local_t2p_l404_5f22ac6c13_0 = local_t2p_l404_5f22ac6c13_0._value if not local_t2p_l404_5f22ac6c13_0._state else local_t2p_l404_5f22ac6c13_0.get()
        local_t2p_l405_1e5446f27f_1 = local_t2p_l405_1e5446f27f_1._value if not local_t2p_l405_1e5446f27f_1._state else local_t2p_l405_1e5446f27f_1.get()
    global _linked_fn_vendor_cordis_src_events_ts_t2p_async_11_ba4f6253bc, unit_a28d0c353178, unit_b0415463b923
    if not _linked_fn_vendor_cordis_src_events_ts_t2p_async_11_ba4f6253bc:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from harness._translated.units.vendor.cordis.src.events_183e510e64.functions import part_1 as unit_b0415463b923
        _linked_fn_vendor_cordis_src_events_ts_t2p_async_11_ba4f6253bc = True
    try:
        value_3 = local_t2p_l405_1e5446f27f_1
        value_4 = local_t2p_l405_1e5446f27f_1
        value_5 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncValue_8697____add93f7c70(state, value_4, True)
        value_6 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncInitialize_6860___c134219cba(state, value_3, "args_11032", value_5, True)
        value_7 = local_t2p_l405_1e5446f27f_1
        value_8 = local_t2p_l404_5f22ac6c13_0
        value_9 = _Cell(value_8)
        def value_10(capture0):
            def invoke(argument1):
                return unit_b0415463b923.fn_vendor_cordis_src_events_ts_t2p_async_11_dfdf76058e(state, capture0, _Cell(argument1))
            def clone():
                value_11 = capture0._value if not capture0._state else capture0.get()
                value_12 = _Cell(value_11)
                return value_10(value_12)
            return _Function(unit_b0415463b923.fn_vendor_cordis_src_events_ts_t2p_async_11_dfdf76058e, invoke, clone, state._function_code(unit_b0415463b923.fn_vendor_cordis_src_events_ts_t2p_async_11_dfdf76058e), (state, capture0,))
        value_13 = value_10(value_9)
        value_14 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_7, value_13, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_cordis_src_events_ts_t2p_call_129_00ddba9334 = False
def fn_vendor_cordis_src_events_ts_t2p_call_129_00ddba9334(state, local_t2p_l565_579a05e406_0, local_t2p_l566_9f1d9cc683_1, local_t2p_l567_87123bd059_2, local_t2p_l568_4d938ee070_3, local_t2p_l569_e4066fede4_4, local_t2p_l570_031a6232cd_5, local_t2p_l571_1d9b267f7c_6, local_t2p_l572_9c6a68fa26_7, local_t2p_l573_faea95a5e7_8, local_t2p_l574_0796ad2be3_9, _by_value=False):
    "Generated function: fn_vendor_cordis_src_events_ts_t2p_call_129_00ddba9334"
    if not _by_value:
        local_t2p_l565_579a05e406_0 = local_t2p_l565_579a05e406_0._value if not local_t2p_l565_579a05e406_0._state else local_t2p_l565_579a05e406_0.get()
        local_t2p_l566_9f1d9cc683_1 = local_t2p_l566_9f1d9cc683_1._value if not local_t2p_l566_9f1d9cc683_1._state else local_t2p_l566_9f1d9cc683_1.get()
        local_t2p_l567_87123bd059_2 = local_t2p_l567_87123bd059_2._value if not local_t2p_l567_87123bd059_2._state else local_t2p_l567_87123bd059_2.get()
        local_t2p_l568_4d938ee070_3 = local_t2p_l568_4d938ee070_3._value if not local_t2p_l568_4d938ee070_3._state else local_t2p_l568_4d938ee070_3.get()
        local_t2p_l569_e4066fede4_4 = local_t2p_l569_e4066fede4_4._value if not local_t2p_l569_e4066fede4_4._state else local_t2p_l569_e4066fede4_4.get()
        local_t2p_l570_031a6232cd_5 = local_t2p_l570_031a6232cd_5._value if not local_t2p_l570_031a6232cd_5._state else local_t2p_l570_031a6232cd_5.get()
        local_t2p_l571_1d9b267f7c_6 = local_t2p_l571_1d9b267f7c_6._value if not local_t2p_l571_1d9b267f7c_6._state else local_t2p_l571_1d9b267f7c_6.get()
        local_t2p_l572_9c6a68fa26_7 = local_t2p_l572_9c6a68fa26_7._value if not local_t2p_l572_9c6a68fa26_7._state else local_t2p_l572_9c6a68fa26_7.get()
        local_t2p_l574_0796ad2be3_9 = local_t2p_l574_0796ad2be3_9._value if not local_t2p_l574_0796ad2be3_9._state else local_t2p_l574_0796ad2be3_9.get()
    global _linked_fn_vendor_cordis_src_events_ts_t2p_call_129_00ddba9334, unit_ae8ac099c20e
    if not _linked_fn_vendor_cordis_src_events_ts_t2p_call_129_00ddba9334:
        from harness._translated.units.vendor.cordis.src.events_183e510e64.functions import part_8 as unit_ae8ac099c20e
        _linked_fn_vendor_cordis_src_events_ts_t2p_call_129_00ddba9334 = True
    try:
        value_11 = local_t2p_l565_579a05e406_0
        value_12 = local_t2p_l566_9f1d9cc683_1
        value_13 = local_t2p_l567_87123bd059_2
        value_14 = local_t2p_l568_4d938ee070_3
        value_15 = local_t2p_l569_e4066fede4_4
        value_16 = local_t2p_l570_031a6232cd_5
        value_17 = local_t2p_l574_0796ad2be3_9
        value_18 = _Cell(value_17)
        value_19 = local_t2p_l571_1d9b267f7c_6
        value_20 = _Cell(value_19)
        value_21 = local_t2p_l572_9c6a68fa26_7
        value_22 = _Cell(value_21)
        value_23 = unit_ae8ac099c20e.fn_vendor_cordis_src_events_ts_t2p_fn_12968_bd6a6faeaf(state, value_11, value_12, value_13, value_14, value_15, value_16, value_18, value_20, value_22, True)
        return value_23
        return None
    except _Return as returned:
        return returned.value
