# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from harness._translated._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _leave, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from harness._translated import _values as _storage
_linked_fn_packages_client_web_src_boot_client_ts_a_887b5c1197 = False
def fn_packages_client_web_src_boot_client_ts_a_887b5c1197(state, local_t2p_l13_7c5e0b83ce_0, local_t2p_l14_1e0578a88a_1, _by_value=False):
    "Generated function: fn_packages_client_web_src_boot_client_ts_a_887b5c1197"
    if not _by_value:
        local_t2p_l13_7c5e0b83ce_0 = local_t2p_l13_7c5e0b83ce_0._value if not local_t2p_l13_7c5e0b83ce_0._state else local_t2p_l13_7c5e0b83ce_0.get()
        local_t2p_l14_1e0578a88a_1 = local_t2p_l14_1e0578a88a_1._value if not local_t2p_l14_1e0578a88a_1._state else local_t2p_l14_1e0578a88a_1.get()
    global _linked_fn_packages_client_web_src_boot_client_ts_a_887b5c1197, unit_51fda80c043a, unit_93e4950c2289, unit_a28d0c353178
    if not _linked_fn_packages_client_web_src_boot_client_ts_a_887b5c1197:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from harness._translated.units.packages.client.web.src.boot_client_bc70d6baf0.functions import part_a as unit_93e4950c2289
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_packages_client_web_src_boot_client_ts_a_887b5c1197 = True
    try:
        value_3 = local_t2p_l13_7c5e0b83ce_0
        value_4 = local_t2p_l14_1e0578a88a_1
        value_5 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncCreateCall_4046___db38678a25(state, value_3, value_4, True)
        local_t2p_l15_c11a0aeb31_5 = value_5
        value_7 = None
        try:
            try:
                value_9 = local_t2p_l15_c11a0aeb31_5
                value_10 = local_t2p_l14_1e0578a88a_1
                value_11 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_10, 0.0, True)
                value_12 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncTemp_7517____62f75387a0(state, value_9, "@t2:async:6432:6459:parameterInput", value_11, True)
                value_13 = local_t2p_l15_c11a0aeb31_5
                value_14 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncFresh_5308____4cc5b81616(state, value_13, "fiber_6432", "fiber", True, True)
                value_15 = local_t2p_l15_c11a0aeb31_5
                def value_16():
                    def invoke(argument0):
                        return unit_93e4950c2289.fn_packages_client_web_src_boot_client_ts_t_62dd76d1a6(state, _Cell(argument0))
                    def clone():
                        return value_16()
                    return _Function(unit_93e4950c2289.fn_packages_client_web_src_boot_client_ts_t_62dd76d1a6, invoke, clone, state._function_code(unit_93e4950c2289.fn_packages_client_web_src_boot_client_ts_t_62dd76d1a6), (state, ))
                value_17 = value_16()
                value_18 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncStart_22679____71b9adcd91(state, value_15, value_17, True)
                raise _Return(value_18)
            except _Thrown as value_8:
                if value_8.type_key == "_exception_e18b50ad06c684":
                    local_t2p_l16_0ee134e0ea_18 = _Cell(value_8.value)
                    value_20 = local_t2p_l15_c11a0aeb31_5
                    value_21 = local_t2p_l16_0ee134e0ea_18._value if not local_t2p_l16_0ee134e0ea_18._state else local_t2p_l16_0ee134e0ea_18.get()
                    value_22 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncThrow_13919____035f3d4f67(state, value_20, value_21, True)
                    value_23 = local_t2p_l15_c11a0aeb31_5
                    value_24 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncResult_8779____c593356314(state, value_23, True)
                    raise _Return(value_24)
                else:
                    raise
        except BaseException as value_8:
            value_7 = value_8
        if not isinstance(value_7, (_Exit, _Abort)):
            try:
                with _Unwinding(state, value_7):
                    pass
            except BaseException as value_8:
                value_7 = value_8
        if value_7 is not None:
            raise value_7
        return None
    except _Return as returned:
        return returned.value

_linked_fn_packages_client_web_src_boot_client_ts_t_d66d3e97cd = False
def fn_packages_client_web_src_boot_client_ts_t_d66d3e97cd(state, local_t2p_l38_1ba6fabe56_0, _by_value=False) -> None:
    "Generated function: fn_packages_client_web_src_boot_client_ts_t_d66d3e97cd"
    if not _by_value:
        local_t2p_l38_1ba6fabe56_0 = local_t2p_l38_1ba6fabe56_0._value if not local_t2p_l38_1ba6fabe56_0._state else local_t2p_l38_1ba6fabe56_0.get()
    global _linked_fn_packages_client_web_src_boot_client_ts_t_d66d3e97cd, unit_a28d0c353178, unit_f31d911e58cc
    if not _linked_fn_packages_client_web_src_boot_client_ts_t_d66d3e97cd:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from harness._translated.units.packages.client.web.src.boot_client_bc70d6baf0.functions import part_d as unit_f31d911e58cc
        _linked_fn_packages_client_web_src_boot_client_ts_t_d66d3e97cd = True
    try:
        value_2 = local_t2p_l38_1ba6fabe56_0
        value_3 = local_t2p_l38_1ba6fabe56_0
        value_4 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncValue_8697____add93f7c70(state, value_3, True)
        value_5 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncInitialize_6860___c134219cba(state, value_2, "entry_3019", value_4, True)
        value_6 = local_t2p_l38_1ba6fabe56_0
        def value_7():
            def invoke(argument0):
                return unit_f31d911e58cc.fn_packages_client_web_src_boot_client_ts_t_890c84ecf8(state, _Cell(argument0))
            def clone():
                return value_7()
            return _Function(unit_f31d911e58cc.fn_packages_client_web_src_boot_client_ts_t_890c84ecf8, invoke, clone, state._function_code(unit_f31d911e58cc.fn_packages_client_web_src_boot_client_ts_t_890c84ecf8), (state, ))
        value_8 = value_7()
        value_9 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_6, value_8, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_packages_client_web_src_boot_client_ts_t_3725c6d27a = False
def fn_packages_client_web_src_boot_client_ts_t_3725c6d27a(state, local_t2p_l39_f5e4bdac94_0, _by_value=False) -> None:
    "Generated function: fn_packages_client_web_src_boot_client_ts_t_3725c6d27a"
    if not _by_value:
        local_t2p_l39_f5e4bdac94_0 = local_t2p_l39_f5e4bdac94_0._value if not local_t2p_l39_f5e4bdac94_0._state else local_t2p_l39_f5e4bdac94_0.get()
    global _linked_fn_packages_client_web_src_boot_client_ts_t_3725c6d27a, unit_a28d0c353178
    if not _linked_fn_packages_client_web_src_boot_client_ts_t_3725c6d27a:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_packages_client_web_src_boot_client_ts_t_3725c6d27a = True
    try:
        value_2 = local_t2p_l39_f5e4bdac94_0
        value_3 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncFresh_5308____4cc5b81616(state, value_2, "entry_3019", "entry", False, True)
        value_4 = local_t2p_l39_f5e4bdac94_0
        def value_5():
            def invoke(argument0):
                return fn_packages_client_web_src_boot_client_ts_t_d66d3e97cd(state, _Cell(argument0))
            def clone():
                return value_5()
            return _Function(fn_packages_client_web_src_boot_client_ts_t_d66d3e97cd, invoke, clone, state._function_code(fn_packages_client_web_src_boot_client_ts_t_d66d3e97cd), (state, ))
        value_6 = value_5()
        value_7 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_4, value_6, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_packages_client_web_src_boot_client_ts_t_1f635a22b3 = False
def fn_packages_client_web_src_boot_client_ts_t_1f635a22b3(state, local_t2p_l86_e42fdd540d_0, local_t2p_l87_b8501ed3b0_1, local_t2p_l88_53a4f681e3_2, local_t2p_l89_8ab40717a2_3, local_t2p_l90_7eadb0def4_4, _by_value=False):
    "Generated function: fn_packages_client_web_src_boot_client_ts_t_1f635a22b3"
    if not _by_value:
        local_t2p_l86_e42fdd540d_0 = local_t2p_l86_e42fdd540d_0._value if not local_t2p_l86_e42fdd540d_0._state else local_t2p_l86_e42fdd540d_0.get()
        local_t2p_l87_b8501ed3b0_1 = local_t2p_l87_b8501ed3b0_1._value if not local_t2p_l87_b8501ed3b0_1._state else local_t2p_l87_b8501ed3b0_1.get()
        local_t2p_l88_53a4f681e3_2 = local_t2p_l88_53a4f681e3_2._value if not local_t2p_l88_53a4f681e3_2._state else local_t2p_l88_53a4f681e3_2.get()
        local_t2p_l90_7eadb0def4_4 = local_t2p_l90_7eadb0def4_4._value if not local_t2p_l90_7eadb0def4_4._state else local_t2p_l90_7eadb0def4_4.get()
    global _linked_fn_packages_client_web_src_boot_client_ts_t_1f635a22b3, unit_51fda80c043a, unit_5235196eaa86
    if not _linked_fn_packages_client_web_src_boot_client_ts_t_1f635a22b3:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from harness._translated.units.packages.client.web.src.boot_client_bc70d6baf0.functions import part_e as unit_5235196eaa86
        _linked_fn_packages_client_web_src_boot_client_ts_t_1f635a22b3 = True
    try:
        value_6 = local_t2p_l86_e42fdd540d_0
        value_7 = local_t2p_l90_7eadb0def4_4
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l87_b8501ed3b0_1
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l88_53a4f681e3_2
        value_12 = _Cell(value_11)
        value_13 = local_t2p_l90_7eadb0def4_4
        value_14 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_13, 0.0, True)
        value_15 = unit_5235196eaa86.fn_packages_client_web_src_boot_client_ts_t_09c1a218e6(state, value_6, value_8, value_10, value_12, value_14, True)
        return value_15
        return None
    except _Return as returned:
        return returned.value

_linked_fn_packages_client_web_src_boot_client_ts_t_abefe82ab4 = False
def fn_packages_client_web_src_boot_client_ts_t_abefe82ab4(state, local_t2p_l96_15cb31a92e_0, _by_value=False) -> None:
    "Generated function: fn_packages_client_web_src_boot_client_ts_t_abefe82ab4"
    if not _by_value:
        local_t2p_l96_15cb31a92e_0 = local_t2p_l96_15cb31a92e_0._value if not local_t2p_l96_15cb31a92e_0._state else local_t2p_l96_15cb31a92e_0.get()
    global _linked_fn_packages_client_web_src_boot_client_ts_t_abefe82ab4, unit_4d89f1d7a209, unit_5235196eaa86, unit_a28d0c353178, unit_a3f5c78ce292, unit_d79bc5f7d0bd
    if not _linked_fn_packages_client_web_src_boot_client_ts_t_abefe82ab4:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from harness._translated.units.packages.client.web.src.boot_client_bc70d6baf0.functions import part_e as unit_5235196eaa86
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_packages_client_web_src_boot_client_ts_t_abefe82ab4 = True
    try:
        value_2 = local_t2p_l96_15cb31a92e_0
        value_3 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_7238____71252ce387(state, value_2, "loader_2560", True)
        local_t2p_l97_710aa6b62f_3 = value_3
        value_5 = "internal"
        value_6 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_5,))
        local_t2p_l98_fb80d8a83a_6 = value_6
        value_8 = local_t2p_l96_15cb31a92e_0
        value_9 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_7238____71252ce387(state, value_8, "options_2433", True)
        value_10 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_9, "modules", True)
        local_t2p_l99_92f082e013_10 = value_10
        value_12 = local_t2p_l97_710aa6b62f_3
        value_13 = local_t2p_l98_fb80d8a83a_6
        value_14 = local_t2p_l99_92f082e013_10
        value_15 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSetKeyMode_354490____2404afdcf5(state, value_12, value_13, value_14, True, True)
        value_16 = local_t2p_l99_92f082e013_10
        value_17 = value_16
        value_18 = value_17
        value_19 = local_t2p_l96_15cb31a92e_0
        def value_20():
            def invoke(argument0):
                return unit_5235196eaa86.fn_packages_client_web_src_boot_client_ts_t_13aa569a66(state, _Cell(argument0))
            def clone():
                return value_20()
            return _Function(unit_5235196eaa86.fn_packages_client_web_src_boot_client_ts_t_13aa569a66, invoke, clone, state._function_code(unit_5235196eaa86.fn_packages_client_web_src_boot_client_ts_t_13aa569a66), (state, ))
        value_21 = value_20()
        value_22 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_19, value_21, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_packages_client_web_src_boot_client_ts_t_89bfc314b7 = False
def fn_packages_client_web_src_boot_client_ts_t_89bfc314b7(state, local_t2p_l102_cfdbf1cea5_0, _by_value=False) -> None:
    "Generated function: fn_packages_client_web_src_boot_client_ts_t_89bfc314b7"
    if not _by_value:
        local_t2p_l102_cfdbf1cea5_0 = local_t2p_l102_cfdbf1cea5_0._value if not local_t2p_l102_cfdbf1cea5_0._state else local_t2p_l102_cfdbf1cea5_0.get()
    global _linked_fn_packages_client_web_src_boot_client_ts_t_89bfc314b7, unit_a28d0c353178, unit_e5795a3a2abf
    if not _linked_fn_packages_client_web_src_boot_client_ts_t_89bfc314b7:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from harness._translated.units.packages.client.web.src.boot_client_bc70d6baf0.functions import part_0 as unit_e5795a3a2abf
        _linked_fn_packages_client_web_src_boot_client_ts_t_89bfc314b7 = True
    try:
        value_2 = local_t2p_l102_cfdbf1cea5_0
        value_3 = local_t2p_l102_cfdbf1cea5_0
        value_4 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncValue_8697____add93f7c70(state, value_3, True)
        def value_5():
            def invoke(argument0):
                return unit_e5795a3a2abf.fn_packages_client_web_src_boot_client_ts_t_0936b9789d(state, _Cell(argument0))
            def clone():
                return value_5()
            return _Function(unit_e5795a3a2abf.fn_packages_client_web_src_boot_client_ts_t_0936b9789d, invoke, clone, state._function_code(unit_e5795a3a2abf.fn_packages_client_web_src_boot_client_ts_t_0936b9789d), (state, ))
        value_6 = value_5()
        value_7 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncAwait_22052____83b990f849(state, value_2, value_4, value_6, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_packages_client_web_src_boot_client_ts_t_8b760e870c = False
def fn_packages_client_web_src_boot_client_ts_t_8b760e870c(state, local_t2p_l115_7d3eede67d_0, _by_value=False) -> None:
    "Generated function: fn_packages_client_web_src_boot_client_ts_t_8b760e870c"
    if not _by_value:
        local_t2p_l115_7d3eede67d_0 = local_t2p_l115_7d3eede67d_0._value if not local_t2p_l115_7d3eede67d_0._state else local_t2p_l115_7d3eede67d_0.get()
    global _linked_fn_packages_client_web_src_boot_client_ts_t_8b760e870c, unit_a28d0c353178, unit_cab6e4404491, unit_d79bc5f7d0bd
    if not _linked_fn_packages_client_web_src_boot_client_ts_t_8b760e870c:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from harness._translated.units.packages.client.web.src.boot_client_bc70d6baf0.functions import part_6 as unit_cab6e4404491
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_packages_client_web_src_boot_client_ts_t_8b760e870c = True
    try:
        value_2 = local_t2p_l115_7d3eede67d_0
        value_3 = "manifest"
        value_4 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_3,))
        value_5 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncSetValue_8875____c00cfb70de(state, value_2, value_4, True)
        value_6 = local_t2p_l115_7d3eede67d_0
        def value_7():
            def invoke(argument0):
                return unit_cab6e4404491.fn_packages_client_web_src_boot_client_ts_t_8eb47fc8bd(state, _Cell(argument0))
            def clone():
                return value_7()
            return _Function(unit_cab6e4404491.fn_packages_client_web_src_boot_client_ts_t_8eb47fc8bd, invoke, clone, state._function_code(unit_cab6e4404491.fn_packages_client_web_src_boot_client_ts_t_8eb47fc8bd), (state, ))
        value_8 = value_7()
        value_9 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_6, value_8, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_packages_client_web_src_boot_client_ts_t_83e82b89e0 = False
def fn_packages_client_web_src_boot_client_ts_t_83e82b89e0(state, local_t2p_l116_1b5eaeac14_0, _by_value=False) -> None:
    "Generated function: fn_packages_client_web_src_boot_client_ts_t_83e82b89e0"
    if not _by_value:
        local_t2p_l116_1b5eaeac14_0 = local_t2p_l116_1b5eaeac14_0._value if not local_t2p_l116_1b5eaeac14_0._state else local_t2p_l116_1b5eaeac14_0.get()
    global _linked_fn_packages_client_web_src_boot_client_ts_t_83e82b89e0, unit_a28d0c353178
    if not _linked_fn_packages_client_web_src_boot_client_ts_t_83e82b89e0:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_packages_client_web_src_boot_client_ts_t_83e82b89e0 = True
    try:
        value_2 = local_t2p_l116_1b5eaeac14_0
        value_3 = local_t2p_l116_1b5eaeac14_0
        value_4 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncValue_8697____add93f7c70(state, value_3, True)
        value_5 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncInitialize_6860___c134219cba(state, value_2, "ctx_2488", value_4, True)
        value_6 = local_t2p_l116_1b5eaeac14_0
        def value_7():
            def invoke(argument0):
                return fn_packages_client_web_src_boot_client_ts_t_8b760e870c(state, _Cell(argument0))
            def clone():
                return value_7()
            return _Function(fn_packages_client_web_src_boot_client_ts_t_8b760e870c, invoke, clone, state._function_code(fn_packages_client_web_src_boot_client_ts_t_8b760e870c), (state, ))
        value_8 = value_7()
        value_9 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_6, value_8, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_packages_client_web_src_boot_client_ts_t_5f60bf6f73 = False
def fn_packages_client_web_src_boot_client_ts_t_5f60bf6f73(state, local_t2p_l119_ee62bc8e3f_0, _by_value=False) -> None:
    "Generated function: fn_packages_client_web_src_boot_client_ts_t_5f60bf6f73"
    if not _by_value:
        local_t2p_l119_ee62bc8e3f_0 = local_t2p_l119_ee62bc8e3f_0._value if not local_t2p_l119_ee62bc8e3f_0._state else local_t2p_l119_ee62bc8e3f_0.get()
    global _linked_fn_packages_client_web_src_boot_client_ts_t_5f60bf6f73, unit_38893bb4b46f, unit_a28d0c353178, unit_d79bc5f7d0bd
    if not _linked_fn_packages_client_web_src_boot_client_ts_t_5f60bf6f73:
        from harness._translated.units.packages.client.web.src.boot_client_bc70d6baf0.functions import part_c as unit_38893bb4b46f
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_packages_client_web_src_boot_client_ts_t_5f60bf6f73 = True
    try:
        value_2 = local_t2p_l119_ee62bc8e3f_0
        value_3 = "ctx"
        value_4 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_3,))
        value_5 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncSetValue_8875____c00cfb70de(state, value_2, value_4, True)
        value_6 = local_t2p_l119_ee62bc8e3f_0
        def value_7():
            def invoke(argument0):
                return unit_38893bb4b46f.fn_packages_client_web_src_boot_client_ts_t_1d3a158cab(state, _Cell(argument0))
            def clone():
                return value_7()
            return _Function(unit_38893bb4b46f.fn_packages_client_web_src_boot_client_ts_t_1d3a158cab, invoke, clone, state._function_code(unit_38893bb4b46f.fn_packages_client_web_src_boot_client_ts_t_1d3a158cab), (state, ))
        value_8 = value_7()
        value_9 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_6, value_8, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_packages_client_web_src_boot_client_ts_t_83b04c08b4 = False
def fn_packages_client_web_src_boot_client_ts_t_83b04c08b4(state, local_t2p_l244_a1c0e986e2_0, local_t2p_l245_2dbae27358_1, local_t2p_l246_0cb76d6b74_2, local_t2p_l247_8ba40fafca_3, local_t2p_l248_babe08786a_4, _by_value=False):
    "Generated function: fn_packages_client_web_src_boot_client_ts_t_83b04c08b4"
    if not _by_value:
        local_t2p_l244_a1c0e986e2_0 = local_t2p_l244_a1c0e986e2_0._value if not local_t2p_l244_a1c0e986e2_0._state else local_t2p_l244_a1c0e986e2_0.get()
        local_t2p_l245_2dbae27358_1 = local_t2p_l245_2dbae27358_1._value if not local_t2p_l245_2dbae27358_1._state else local_t2p_l245_2dbae27358_1.get()
        local_t2p_l246_0cb76d6b74_2 = local_t2p_l246_0cb76d6b74_2._value if not local_t2p_l246_0cb76d6b74_2._state else local_t2p_l246_0cb76d6b74_2.get()
        local_t2p_l248_babe08786a_4 = local_t2p_l248_babe08786a_4._value if not local_t2p_l248_babe08786a_4._state else local_t2p_l248_babe08786a_4.get()
    global _linked_fn_packages_client_web_src_boot_client_ts_t_83b04c08b4, unit_51fda80c043a, unit_71f191ac0b89
    if not _linked_fn_packages_client_web_src_boot_client_ts_t_83b04c08b4:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from harness._translated.units.packages.client.web.src.boot_client_bc70d6baf0.functions import part_1 as unit_71f191ac0b89
        _linked_fn_packages_client_web_src_boot_client_ts_t_83b04c08b4 = True
    try:
        value_6 = local_t2p_l244_a1c0e986e2_0
        value_7 = local_t2p_l248_babe08786a_4
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l245_2dbae27358_1
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l246_0cb76d6b74_2
        value_12 = _Cell(value_11)
        value_13 = local_t2p_l248_babe08786a_4
        value_14 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_13, 0.0, True)
        value_15 = unit_71f191ac0b89.fn_packages_client_web_src_boot_client_ts_t_e534f425c0(state, value_6, value_8, value_10, value_12, value_14, True)
        return value_15
        return None
    except _Return as returned:
        return returned.value

_linked_fn_packages_client_web_src_boot_client_ts_t_31db5428c7 = False
def fn_packages_client_web_src_boot_client_ts_t_31db5428c7(state, local_t2p_l308_3e54626ab3_0, _by_value=False) -> None:
    "Generated function: fn_packages_client_web_src_boot_client_ts_t_31db5428c7"
    if not _by_value:
        local_t2p_l308_3e54626ab3_0 = local_t2p_l308_3e54626ab3_0._value if not local_t2p_l308_3e54626ab3_0._state else local_t2p_l308_3e54626ab3_0.get()
    global _linked_fn_packages_client_web_src_boot_client_ts_t_31db5428c7, unit_a28d0c353178, unit_f31d911e58cc
    if not _linked_fn_packages_client_web_src_boot_client_ts_t_31db5428c7:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from harness._translated.units.packages.client.web.src.boot_client_bc70d6baf0.functions import part_d as unit_f31d911e58cc
        _linked_fn_packages_client_web_src_boot_client_ts_t_31db5428c7 = True
    try:
        value_2 = local_t2p_l308_3e54626ab3_0
        value_3 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncFresh_5308____4cc5b81616(state, value_2, "importError_4664", "importError", False, True)
        value_4 = local_t2p_l308_3e54626ab3_0
        def value_5():
            def invoke(argument0):
                return unit_f31d911e58cc.fn_packages_client_web_src_boot_client_ts_t_af03f11305(state, _Cell(argument0))
            def clone():
                return value_5()
            return _Function(unit_f31d911e58cc.fn_packages_client_web_src_boot_client_ts_t_af03f11305, invoke, clone, state._function_code(unit_f31d911e58cc.fn_packages_client_web_src_boot_client_ts_t_af03f11305), (state, ))
        value_6 = value_5()
        value_7 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_4, value_6, True)
        return None
    except _Return as returned:
        return returned.value
