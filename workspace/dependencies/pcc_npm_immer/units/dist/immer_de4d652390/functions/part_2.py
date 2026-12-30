# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_npm_immer._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _leave, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_npm_immer import _values as _storage
_linked_fn____npm_cache_packages_77ff974cddf37ce0f2_651d9fb46a = False
def fn____npm_cache_packages_77ff974cddf37ce0f2_651d9fb46a(state, local_t2p_l14_1e0578a88a_0, local_t2p_l15_c11a0aeb31_1, local_t2p_l16_0ee134e0ea_2, local_t2p_l17_abcbcd630c_3, _by_value=False):
    "Generated function: fn____npm_cache_packages_77ff974cddf37ce0f2_651d9fb46a"
    if not _by_value:
        local_t2p_l17_abcbcd630c_3 = local_t2p_l17_abcbcd630c_3._value if not local_t2p_l17_abcbcd630c_3._state else local_t2p_l17_abcbcd630c_3.get()
    global _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_651d9fb46a, unit_014911dcc996, unit_3d0c4d3b503e, unit_a3f5c78ce292, unit_d79bc5f7d0bd, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_651d9fb46a:
        from pcc_npm_immer.units.dist import immer_de4d652390 as unit_014911dcc996
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_651d9fb46a = True
    try:
        value_5 = local_t2p_l17_abcbcd630c_3
        value_6 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_5, True)
        value_7 = not (value_6)
        value_8 = value_7
        value_9 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_8,))
        value_10 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_9, True)
        value_11 = not (value_10)
        value_12 = value_11
        value_13 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_12,))
        local_t2p_l18_8601e4b9fd_13 = value_13
        value_15 = local_t2p_l18_8601e4b9fd_13
        value_16 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_15, True)
        if value_16:
            value_18 = local_t2p_l17_abcbcd630c_3
            value_19 = state.global____npm_cache_packages_77ff974cddf37ce0f2_978b8cd868
            value_19 = value_19._value if not value_19._state else value_19.get()
            value_20 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_19, "DRAFT_STATE", True)
            value_21 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsGetKey_358758____d3e7ff3efc(state, value_18, value_20, True)
            value_22 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_21, True)
            value_23 = not (value_22)
            value_24 = value_23
            value_25 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_24,))
            value_26 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_25, True)
            value_27 = not (value_26)
            value_28 = value_27
            value_29 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_28,))
            value_17 = value_29
        else:
            value_30 = local_t2p_l18_8601e4b9fd_13
            value_17 = value_30
        value_31 = value_17
        return value_31
        value_32 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_32
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_77ff974cddf37ce0f2_adc87cf9a1 = False
def fn____npm_cache_packages_77ff974cddf37ce0f2_adc87cf9a1(state, local_t2p_l670_82db0306ec_0, local_t2p_l671_de96e09137_1, local_t2p_l672_cebd02ed0f_2, local_t2p_l673_c96414d41c_3, _by_value=False):
    "Generated function: fn____npm_cache_packages_77ff974cddf37ce0f2_adc87cf9a1"
    if not _by_value:
        local_t2p_l673_c96414d41c_3 = local_t2p_l673_c96414d41c_3._value if not local_t2p_l673_c96414d41c_3._state else local_t2p_l673_c96414d41c_3.get()
    global _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_adc87cf9a1, unit_d79bc5f7d0bd
    if not _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_adc87cf9a1:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_adc87cf9a1 = True
    try:
        value_5 = local_t2p_l673_c96414d41c_3
        return value_5
        value_6 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_6
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_77ff974cddf37ce0f2_225fdbf2c0 = False
def fn____npm_cache_packages_77ff974cddf37ce0f2_225fdbf2c0(state, local_t2p_l877_419d30831f_0, local_t2p_l878_8a378dbd45_1, local_t2p_l879_00509f165a_2, local_t2p_l880_52670afae0_3, _by_value=False):
    "Generated function: fn____npm_cache_packages_77ff974cddf37ce0f2_225fdbf2c0"
    if not _by_value:
        local_t2p_l877_419d30831f_0 = local_t2p_l877_419d30831f_0._value if not local_t2p_l877_419d30831f_0._state else local_t2p_l877_419d30831f_0.get()
        local_t2p_l878_8a378dbd45_1 = local_t2p_l878_8a378dbd45_1._value if not local_t2p_l878_8a378dbd45_1._state else local_t2p_l878_8a378dbd45_1.get()
        local_t2p_l880_52670afae0_3 = local_t2p_l880_52670afae0_3._value if not local_t2p_l880_52670afae0_3._state else local_t2p_l880_52670afae0_3.get()
    global _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_225fdbf2c0, unit_51fda80c043a, unit_9efdf695ef3d
    if not _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_225fdbf2c0:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_npm_immer.units.dist.immer_de4d652390.functions import part_3 as unit_9efdf695ef3d
        _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_225fdbf2c0 = True
    try:
        value_5 = local_t2p_l878_8a378dbd45_1
        value_6 = _Cell(value_5)
        value_7 = local_t2p_l880_52670afae0_3
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l877_419d30831f_0
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l880_52670afae0_3
        value_12 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_11, 0.0, True)
        value_13 = local_t2p_l880_52670afae0_3
        value_14 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_13, 1.0, True)
        value_15 = local_t2p_l880_52670afae0_3
        value_16 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_15, 2.0, True)
        value_17 = unit_9efdf695ef3d.fn____npm_cache_packages_77ff974cddf37ce0f2_426538bb36(state, value_6, value_8, value_10, value_12, value_14, value_16, True)
        return value_17
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_77ff974cddf37ce0f2_ce4eee361b = False
def fn____npm_cache_packages_77ff974cddf37ce0f2_ce4eee361b(state, local_t2p_l889_49782b2e23_0, local_t2p_l890_81eec5714b_1, local_t2p_l891_d1382abcb2_2, local_t2p_l892_9fa616feda_3, local_t2p_l893_e4f1de5e53_4, local_t2p_l894_2801a66eb1_5, local_t2p_l895_a5e669fba9_6, local_t2p_l896_cb333022e9_7, local_t2p_l897_3dd52b6d85_8, _by_value=False):
    "Generated function: fn____npm_cache_packages_77ff974cddf37ce0f2_ce4eee361b"
    if not _by_value:
        local_t2p_l889_49782b2e23_0 = local_t2p_l889_49782b2e23_0._value if not local_t2p_l889_49782b2e23_0._state else local_t2p_l889_49782b2e23_0.get()
        local_t2p_l890_81eec5714b_1 = local_t2p_l890_81eec5714b_1._value if not local_t2p_l890_81eec5714b_1._state else local_t2p_l890_81eec5714b_1.get()
        local_t2p_l891_d1382abcb2_2 = local_t2p_l891_d1382abcb2_2._value if not local_t2p_l891_d1382abcb2_2._state else local_t2p_l891_d1382abcb2_2.get()
        local_t2p_l892_9fa616feda_3 = local_t2p_l892_9fa616feda_3._value if not local_t2p_l892_9fa616feda_3._state else local_t2p_l892_9fa616feda_3.get()
        local_t2p_l896_cb333022e9_7 = local_t2p_l896_cb333022e9_7._value if not local_t2p_l896_cb333022e9_7._state else local_t2p_l896_cb333022e9_7.get()
        local_t2p_l897_3dd52b6d85_8 = local_t2p_l897_3dd52b6d85_8._value if not local_t2p_l897_3dd52b6d85_8._state else local_t2p_l897_3dd52b6d85_8.get()
    global _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_ce4eee361b, unit_73e301235121, unit_978244ecfe9e, unit_a28d0c353178, unit_d3902b21be09, unit_d79bc5f7d0bd
    if not _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_ce4eee361b:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_npm_immer.units.dist.immer_de4d652390.functions import part_0 as unit_d3902b21be09
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_ce4eee361b = True
    try:
        def value_10():
            def invoke(argument0, argument1, argument2, argument3):
                return unit_d3902b21be09.fn____npm_cache_packages_77ff974cddf37ce0f2_07836abeb6(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
            def clone():
                return value_10()
            return _Function(unit_d3902b21be09.fn____npm_cache_packages_77ff974cddf37ce0f2_07836abeb6, invoke, clone, state._function_code(unit_d3902b21be09.fn____npm_cache_packages_77ff974cddf37ce0f2_07836abeb6), (state, ))
        value_11 = value_10()
        value_12 = unit_73e301235121.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_4417b5a705(state, "___npm_cache_packages_77ff974cddf37ce0f28ebf3d80cde63ead56357d81f2962cbbb78e462b5dc32036b01b9b9d397795a625064e2c5d8e4551ae6a4d91810cf2480956efab38e56f_package_dist_immer_mjs:10225", "finalizeProperty", 7.0, "", True, True, value_11, True)
        value_13 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_14 = local_t2p_l889_49782b2e23_0
        value_15 = _Cell(value_14)
        value_16 = local_t2p_l892_9fa616feda_3
        value_17 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_16, True)
        value_18 = _Cell(value_17)
        value_19 = local_t2p_l890_81eec5714b_1
        value_20 = _Cell(value_19)
        value_21 = local_t2p_l896_cb333022e9_7
        value_22 = _Cell(value_21)
        value_23 = local_t2p_l897_3dd52b6d85_8
        value_24 = _Cell(value_23)
        value_25 = local_t2p_l891_d1382abcb2_2
        value_26 = _Cell(value_25)
        value_27 = _Vector([value_15, value_18, value_20, value_22, value_24, value_26], 6)
        local_t2p_l898_3a443874b5_27 = _Cell(value_27)
        value_29 = local_t2p_l898_3a443874b5_27
        value_30 = value_29
        value_31 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_12, value_13, value_30, "finalizeProperty", True, True)
        return value_31
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_77ff974cddf37ce0f2_8329e3e3f0 = False
def fn____npm_cache_packages_77ff974cddf37ce0f2_8329e3e3f0(state, local_t2p_l1110_fb1984120f_0, local_t2p_l1111_d7942d751b_1, local_t2p_l1112_37cf3d75dc_2, local_t2p_l1113_b2a2107126_3):
    "Generated function: fn____npm_cache_packages_77ff974cddf37ce0f2_8329e3e3f0"
    global _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_8329e3e3f0, unit_73e301235121, unit_978244ecfe9e, unit_c3722fe670d9, unit_d79bc5f7d0bd
    if not _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_8329e3e3f0:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_npm_immer.units.dist.immer_de4d652390.functions import part_7 as unit_c3722fe670d9
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_8329e3e3f0 = True
    try:
        def value_5():
            def invoke(argument0, argument1, argument2, argument3):
                return unit_c3722fe670d9.fn____npm_cache_packages_77ff974cddf37ce0f2_59eb871365(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
            def clone():
                return value_5()
            return _Function(unit_c3722fe670d9.fn____npm_cache_packages_77ff974cddf37ce0f2_59eb871365, invoke, clone, state._function_code(unit_c3722fe670d9.fn____npm_cache_packages_77ff974cddf37ce0f2_59eb871365), (state, ))
        value_6 = value_5()
        value_7 = unit_73e301235121.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_4417b5a705(state, "___npm_cache_packages_77ff974cddf37ce0f28ebf3d80cde63ead56357d81f2962cbbb78e462b5dc32036b01b9b9d397795a625064e2c5d8e4551ae6a4d91810cf2480956efab38e56f_package_dist_immer_mjs:1900", "die", 1.0, "", True, True, value_6, True)
        value_8 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_9 = 11.0
        value_10 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_9,))
        value_11 = _Cell(value_10)
        value_12 = _Vector([value_11], 1)
        local_t2p_l1114_b0fac9944d_12 = _Cell(value_12)
        value_14 = local_t2p_l1114_b0fac9944d_12
        value_15 = value_14
        value_16 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_7, value_8, value_15, "die", True, True)
        value_17 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_17
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_77ff974cddf37ce0f2_433d6d218a = False
def fn____npm_cache_packages_77ff974cddf37ce0f2_433d6d218a(state, local_t2p_l1129_24b8944fa4_0, local_t2p_l1130_1245eab668_1, local_t2p_l1131_ecf8788dfa_2, local_t2p_l1132_4570ac54ee_3):
    "Generated function: fn____npm_cache_packages_77ff974cddf37ce0f2_433d6d218a"
    global _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_433d6d218a, unit_73e301235121, unit_978244ecfe9e, unit_c3722fe670d9, unit_d79bc5f7d0bd
    if not _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_433d6d218a:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_npm_immer.units.dist.immer_de4d652390.functions import part_7 as unit_c3722fe670d9
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_433d6d218a = True
    try:
        def value_5():
            def invoke(argument0, argument1, argument2, argument3):
                return unit_c3722fe670d9.fn____npm_cache_packages_77ff974cddf37ce0f2_59eb871365(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
            def clone():
                return value_5()
            return _Function(unit_c3722fe670d9.fn____npm_cache_packages_77ff974cddf37ce0f2_59eb871365, invoke, clone, state._function_code(unit_c3722fe670d9.fn____npm_cache_packages_77ff974cddf37ce0f2_59eb871365), (state, ))
        value_6 = value_5()
        value_7 = unit_73e301235121.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_4417b5a705(state, "___npm_cache_packages_77ff974cddf37ce0f28ebf3d80cde63ead56357d81f2962cbbb78e462b5dc32036b01b9b9d397795a625064e2c5d8e4551ae6a4d91810cf2480956efab38e56f_package_dist_immer_mjs:1900", "die", 1.0, "", True, True, value_6, True)
        value_8 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_9 = 12.0
        value_10 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_9,))
        value_11 = _Cell(value_10)
        value_12 = _Vector([value_11], 1)
        local_t2p_l1133_0ef4a9882e_12 = _Cell(value_12)
        value_14 = local_t2p_l1133_0ef4a9882e_12
        value_15 = value_14
        value_16 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_7, value_8, value_15, "die", True, True)
        value_17 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_17
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_77ff974cddf37ce0f2_2b34843a8e = False
def fn____npm_cache_packages_77ff974cddf37ce0f2_2b34843a8e(state, local_t2p_l1202_1dbed34ea7_0, local_t2p_l1203_39f90e2dc3_1, local_t2p_l1204_5d71d4aaad_2, local_t2p_l1205_51ff5ca962_3, _by_value=False):
    "Generated function: fn____npm_cache_packages_77ff974cddf37ce0f2_2b34843a8e"
    if not _by_value:
        local_t2p_l1202_1dbed34ea7_0 = local_t2p_l1202_1dbed34ea7_0._value if not local_t2p_l1202_1dbed34ea7_0._state else local_t2p_l1202_1dbed34ea7_0.get()
        local_t2p_l1203_39f90e2dc3_1 = local_t2p_l1203_39f90e2dc3_1._value if not local_t2p_l1203_39f90e2dc3_1._state else local_t2p_l1203_39f90e2dc3_1.get()
        local_t2p_l1204_5d71d4aaad_2 = local_t2p_l1204_5d71d4aaad_2._value if not local_t2p_l1204_5d71d4aaad_2._state else local_t2p_l1204_5d71d4aaad_2.get()
        local_t2p_l1205_51ff5ca962_3 = local_t2p_l1205_51ff5ca962_3._value if not local_t2p_l1205_51ff5ca962_3._state else local_t2p_l1205_51ff5ca962_3.get()
    global _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_2b34843a8e, unit_27d69b177c91, unit_51fda80c043a
    if not _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_2b34843a8e:
        from pcc_npm_immer.units.dist.immer_de4d652390.functions import part_d as unit_27d69b177c91
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_2b34843a8e = True
    try:
        value_5 = local_t2p_l1205_51ff5ca962_3
        value_6 = _Cell(value_5)
        value_7 = local_t2p_l1202_1dbed34ea7_0
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l1203_39f90e2dc3_1
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l1204_5d71d4aaad_2
        value_12 = local_t2p_l1205_51ff5ca962_3
        value_13 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_12, 0.0, True)
        value_14 = local_t2p_l1205_51ff5ca962_3
        value_15 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_14, 1.0, True)
        value_16 = local_t2p_l1205_51ff5ca962_3
        value_17 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_16, 2.0, True)
        value_18 = unit_27d69b177c91.fn____npm_cache_packages_77ff974cddf37ce0f2_db4b19a90d(state, value_6, value_8, value_10, value_11, value_13, value_15, value_17, True)
        return value_18
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_77ff974cddf37ce0f2_a31365c7d8 = False
def fn____npm_cache_packages_77ff974cddf37ce0f2_a31365c7d8(state, local_t2p_l1275_9115866005_0, local_t2p_l1276_43936b19d9_1, local_t2p_l1277_94638e1996_2, _by_value=False):
    "Generated function: fn____npm_cache_packages_77ff974cddf37ce0f2_a31365c7d8"
    if not _by_value:
        local_t2p_l1275_9115866005_0 = local_t2p_l1275_9115866005_0._value if not local_t2p_l1275_9115866005_0._state else local_t2p_l1275_9115866005_0.get()
        local_t2p_l1276_43936b19d9_1 = local_t2p_l1276_43936b19d9_1._value if not local_t2p_l1276_43936b19d9_1._state else local_t2p_l1276_43936b19d9_1.get()
        local_t2p_l1277_94638e1996_2 = local_t2p_l1277_94638e1996_2._value if not local_t2p_l1277_94638e1996_2._state else local_t2p_l1277_94638e1996_2.get()
    global _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_a31365c7d8, unit_51fda80c043a, unit_e12c1b0cf352
    if not _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_a31365c7d8:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_npm_immer.units.dist.immer_de4d652390.functions import part_a as unit_e12c1b0cf352
        _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_a31365c7d8 = True
    try:
        value_4 = local_t2p_l1275_9115866005_0
        value_5 = _Cell(value_4)
        value_6 = local_t2p_l1276_43936b19d9_1
        value_7 = local_t2p_l1277_94638e1996_2
        value_8 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_7, 0.0, True)
        value_9 = unit_e12c1b0cf352.fn____npm_cache_packages_77ff974cddf37ce0f2_8fa96277dd(state, value_5, value_6, value_8, True)
        return value_9
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_77ff974cddf37ce0f2_4a2a11a70a = False
def fn____npm_cache_packages_77ff974cddf37ce0f2_4a2a11a70a(state, local_t2p_l1300_e1827f414e_0, local_t2p_l1301_92099740ff_1, local_t2p_l1302_fa0bc6be84_2, local_t2p_l1303_885e366366_3, local_t2p_l1304_72c49bd72d_4, local_t2p_l1305_e2e8581b30_5, local_t2p_l1306_3a991e7162_6, _by_value=False):
    "Generated function: fn____npm_cache_packages_77ff974cddf37ce0f2_4a2a11a70a"
    if not _by_value:
        local_t2p_l1300_e1827f414e_0 = local_t2p_l1300_e1827f414e_0._value if not local_t2p_l1300_e1827f414e_0._state else local_t2p_l1300_e1827f414e_0.get()
        local_t2p_l1301_92099740ff_1 = local_t2p_l1301_92099740ff_1._value if not local_t2p_l1301_92099740ff_1._state else local_t2p_l1301_92099740ff_1.get()
        local_t2p_l1302_fa0bc6be84_2 = local_t2p_l1302_fa0bc6be84_2._value if not local_t2p_l1302_fa0bc6be84_2._state else local_t2p_l1302_fa0bc6be84_2.get()
        local_t2p_l1303_885e366366_3 = local_t2p_l1303_885e366366_3._value if not local_t2p_l1303_885e366366_3._state else local_t2p_l1303_885e366366_3.get()
        local_t2p_l1304_72c49bd72d_4 = local_t2p_l1304_72c49bd72d_4._value if not local_t2p_l1304_72c49bd72d_4._state else local_t2p_l1304_72c49bd72d_4.get()
        local_t2p_l1306_3a991e7162_6 = local_t2p_l1306_3a991e7162_6._value if not local_t2p_l1306_3a991e7162_6._state else local_t2p_l1306_3a991e7162_6.get()
    global _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_4a2a11a70a, unit_51fda80c043a, unit_76991e6ba1af
    if not _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_4a2a11a70a:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_npm_immer.units.dist.immer_de4d652390.functions import part_4 as unit_76991e6ba1af
        _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_4a2a11a70a = True
    try:
        value_8 = local_t2p_l1300_e1827f414e_0
        value_9 = _Cell(value_8)
        value_10 = local_t2p_l1301_92099740ff_1
        value_11 = local_t2p_l1302_fa0bc6be84_2
        value_12 = local_t2p_l1306_3a991e7162_6
        value_13 = _Cell(value_12)
        value_14 = local_t2p_l1303_885e366366_3
        value_15 = _Cell(value_14)
        value_16 = local_t2p_l1304_72c49bd72d_4
        value_17 = _Cell(value_16)
        value_18 = local_t2p_l1306_3a991e7162_6
        value_19 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_18, 0.0, True)
        value_20 = unit_76991e6ba1af.fn____npm_cache_packages_77ff974cddf37ce0f2_66dbd5d829(state, value_9, value_10, value_11, value_13, value_15, value_17, value_19, True)
        return value_20
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_77ff974cddf37ce0f2_0561ef521c = False
def fn____npm_cache_packages_77ff974cddf37ce0f2_0561ef521c(state, local_t2p_l1724_6f8d172757_0, local_t2p_l1725_8f6917fb6b_1, local_t2p_l1726_00abcf0e1f_2, local_t2p_l1727_5c9ab8bba3_3, local_t2p_l1728_bc9a76fea5_4, local_t2p_l1729_d5fb8267a7_5, local_t2p_l1730_05bb28ad5a_6, local_t2p_l1731_c24e0893ea_7, local_t2p_l1732_87c7f8248c_8, local_t2p_l1733_9f592727ef_9, local_t2p_l1734_7752b93034_10, local_t2p_l1735_548abfbf50_11, local_t2p_l1736_d5257b47c1_12, _by_value=False):
    "Generated function: fn____npm_cache_packages_77ff974cddf37ce0f2_0561ef521c"
    if not _by_value:
        local_t2p_l1724_6f8d172757_0 = local_t2p_l1724_6f8d172757_0._value if not local_t2p_l1724_6f8d172757_0._state else local_t2p_l1724_6f8d172757_0.get()
        local_t2p_l1725_8f6917fb6b_1 = local_t2p_l1725_8f6917fb6b_1._value if not local_t2p_l1725_8f6917fb6b_1._state else local_t2p_l1725_8f6917fb6b_1.get()
        local_t2p_l1726_00abcf0e1f_2 = local_t2p_l1726_00abcf0e1f_2._value if not local_t2p_l1726_00abcf0e1f_2._state else local_t2p_l1726_00abcf0e1f_2.get()
        local_t2p_l1727_5c9ab8bba3_3 = local_t2p_l1727_5c9ab8bba3_3._value if not local_t2p_l1727_5c9ab8bba3_3._state else local_t2p_l1727_5c9ab8bba3_3.get()
        local_t2p_l1728_bc9a76fea5_4 = local_t2p_l1728_bc9a76fea5_4._value if not local_t2p_l1728_bc9a76fea5_4._state else local_t2p_l1728_bc9a76fea5_4.get()
        local_t2p_l1729_d5fb8267a7_5 = local_t2p_l1729_d5fb8267a7_5._value if not local_t2p_l1729_d5fb8267a7_5._state else local_t2p_l1729_d5fb8267a7_5.get()
        local_t2p_l1730_05bb28ad5a_6 = local_t2p_l1730_05bb28ad5a_6._value if not local_t2p_l1730_05bb28ad5a_6._state else local_t2p_l1730_05bb28ad5a_6.get()
        local_t2p_l1731_c24e0893ea_7 = local_t2p_l1731_c24e0893ea_7._value if not local_t2p_l1731_c24e0893ea_7._state else local_t2p_l1731_c24e0893ea_7.get()
        local_t2p_l1732_87c7f8248c_8 = local_t2p_l1732_87c7f8248c_8._value if not local_t2p_l1732_87c7f8248c_8._state else local_t2p_l1732_87c7f8248c_8.get()
        local_t2p_l1733_9f592727ef_9 = local_t2p_l1733_9f592727ef_9._value if not local_t2p_l1733_9f592727ef_9._state else local_t2p_l1733_9f592727ef_9.get()
        local_t2p_l1734_7752b93034_10 = local_t2p_l1734_7752b93034_10._value if not local_t2p_l1734_7752b93034_10._state else local_t2p_l1734_7752b93034_10.get()
        local_t2p_l1736_d5257b47c1_12 = local_t2p_l1736_d5257b47c1_12._value if not local_t2p_l1736_d5257b47c1_12._state else local_t2p_l1736_d5257b47c1_12.get()
    global _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_0561ef521c, unit_51fda80c043a, unit_9efdf695ef3d
    if not _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_0561ef521c:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_npm_immer.units.dist.immer_de4d652390.functions import part_3 as unit_9efdf695ef3d
        _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_0561ef521c = True
    try:
        value_14 = local_t2p_l1724_6f8d172757_0
        value_15 = local_t2p_l1725_8f6917fb6b_1
        value_16 = local_t2p_l1726_00abcf0e1f_2
        value_17 = local_t2p_l1727_5c9ab8bba3_3
        value_18 = local_t2p_l1728_bc9a76fea5_4
        value_19 = local_t2p_l1729_d5fb8267a7_5
        value_20 = local_t2p_l1730_05bb28ad5a_6
        value_21 = local_t2p_l1731_c24e0893ea_7
        value_22 = local_t2p_l1732_87c7f8248c_8
        value_23 = local_t2p_l1736_d5257b47c1_12
        value_24 = _Cell(value_23)
        value_25 = local_t2p_l1733_9f592727ef_9
        value_26 = _Cell(value_25)
        value_27 = local_t2p_l1734_7752b93034_10
        value_28 = _Cell(value_27)
        value_29 = local_t2p_l1736_d5257b47c1_12
        value_30 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_29, 0.0, True)
        value_31 = local_t2p_l1736_d5257b47c1_12
        value_32 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_31, 1.0, True)
        value_33 = unit_9efdf695ef3d.fn____npm_cache_packages_77ff974cddf37ce0f2_02a47c1ad2(state, value_14, value_15, value_16, value_17, value_18, value_19, value_20, value_21, value_22, value_24, value_26, value_28, value_30, value_32, True)
        return value_33
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_77ff974cddf37ce0f2_0cc2c0117c = False
def fn____npm_cache_packages_77ff974cddf37ce0f2_0cc2c0117c(state, local_t2p_l1737_c8d83a8490_0, local_t2p_l1738_b927b68822_1, local_t2p_l1739_18e2cbe73b_2, local_t2p_l1740_c799d710c8_3, local_t2p_l1741_52cb2ec999_4, local_t2p_l1742_86d2310fff_5, local_t2p_l1743_be3afb5a83_6, local_t2p_l1744_8831f91762_7, local_t2p_l1745_aac493346b_8, local_t2p_l1746_0f8e5d6a4a_9, local_t2p_l1747_13cc937230_10, local_t2p_l1748_bf64237973_11, _by_value=False):
    "Generated function: fn____npm_cache_packages_77ff974cddf37ce0f2_0cc2c0117c"
    if not _by_value:
        local_t2p_l1737_c8d83a8490_0 = local_t2p_l1737_c8d83a8490_0._value if not local_t2p_l1737_c8d83a8490_0._state else local_t2p_l1737_c8d83a8490_0.get()
        local_t2p_l1738_b927b68822_1 = local_t2p_l1738_b927b68822_1._value if not local_t2p_l1738_b927b68822_1._state else local_t2p_l1738_b927b68822_1.get()
        local_t2p_l1739_18e2cbe73b_2 = local_t2p_l1739_18e2cbe73b_2._value if not local_t2p_l1739_18e2cbe73b_2._state else local_t2p_l1739_18e2cbe73b_2.get()
        local_t2p_l1740_c799d710c8_3 = local_t2p_l1740_c799d710c8_3._value if not local_t2p_l1740_c799d710c8_3._state else local_t2p_l1740_c799d710c8_3.get()
        local_t2p_l1745_aac493346b_8 = local_t2p_l1745_aac493346b_8._value if not local_t2p_l1745_aac493346b_8._state else local_t2p_l1745_aac493346b_8.get()
        local_t2p_l1746_0f8e5d6a4a_9 = local_t2p_l1746_0f8e5d6a4a_9._value if not local_t2p_l1746_0f8e5d6a4a_9._state else local_t2p_l1746_0f8e5d6a4a_9.get()
        local_t2p_l1747_13cc937230_10 = local_t2p_l1747_13cc937230_10._value if not local_t2p_l1747_13cc937230_10._state else local_t2p_l1747_13cc937230_10.get()
        local_t2p_l1748_bf64237973_11 = local_t2p_l1748_bf64237973_11._value if not local_t2p_l1748_bf64237973_11._state else local_t2p_l1748_bf64237973_11.get()
    global _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_0cc2c0117c, unit_73e301235121, unit_978244ecfe9e, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_c3722fe670d9, unit_d79bc5f7d0bd, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_0cc2c0117c:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_npm_immer.units.dist.immer_de4d652390.functions import part_7 as unit_c3722fe670d9
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_0cc2c0117c = True
    try:
        value_13 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "base_", False, True)
        local_t2p_l1749_56fde570e9_13 = value_13
        value_15 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "copy_", False, True)
        local_t2p_l1750_e488db930d_15 = value_15
        value_17 = local_t2p_l1745_aac493346b_8
        value_18 = unit_73e301235121.fn_t2p_rt_core_ts_jsDestructurable_400083___7dbb4cf19b(state, value_17, True)
        local_t2p_l1751_5e65aafe8c_18 = value_18
        value_20 = local_t2p_l1749_56fde570e9_13
        value_21 = local_t2p_l1751_5e65aafe8c_18
        value_22 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_21, "base_", True)
        value_23 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_20, value_22, True)
        value_24 = local_t2p_l1750_e488db930d_15
        value_25 = local_t2p_l1751_5e65aafe8c_18
        value_26 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_25, "copy_", True)
        value_27 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_24, value_26, True)
        def value_28():
            def invoke(argument0, argument1, argument2, argument3):
                return unit_c3722fe670d9.fn____npm_cache_packages_77ff974cddf37ce0f2_e925f87c94(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
            def clone():
                return value_28()
            return _Function(unit_c3722fe670d9.fn____npm_cache_packages_77ff974cddf37ce0f2_e925f87c94, invoke, clone, state._function_code(unit_c3722fe670d9.fn____npm_cache_packages_77ff974cddf37ce0f2_e925f87c94), (state, ))
        value_29 = value_28()
        value_30 = unit_73e301235121.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_4417b5a705(state, "___npm_cache_packages_77ff974cddf37ce0f28ebf3d80cde63ead56357d81f2962cbbb78e462b5dc32036b01b9b9d397795a625064e2c5d8e4551ae6a4d91810cf2480956efab38e56f_package_dist_immer_mjs:3402", "each", 2.0, "", True, True, value_29, True)
        value_31 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_32 = local_t2p_l1745_aac493346b_8
        value_33 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_32, "assigned_", True)
        value_34 = _Cell(value_33)
        value_35 = local_t2p_l1737_c8d83a8490_0
        value_36 = _Cell(value_35)
        value_37 = local_t2p_l1738_b927b68822_1
        value_38 = _Cell(value_37)
        value_39 = local_t2p_l1739_18e2cbe73b_2
        value_40 = _Cell(value_39)
        value_41 = local_t2p_l1746_0f8e5d6a4a_9
        value_42 = _Cell(value_41)
        value_43 = local_t2p_l1747_13cc937230_10
        value_44 = _Cell(value_43)
        value_45 = local_t2p_l1748_bf64237973_11
        value_46 = _Cell(value_45)
        value_47 = local_t2p_l1749_56fde570e9_13
        value_48 = _Cell(value_47)
        value_49 = local_t2p_l1750_e488db930d_15
        value_50 = _Cell(value_49)
        value_51 = local_t2p_l1740_c799d710c8_3
        value_52 = _Cell(value_51)
        def value_53(capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8):
            def invoke(argument9, argument10, argument11, argument12):
                return fn____npm_cache_packages_77ff974cddf37ce0f2_0561ef521c(state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, _Cell(argument9), _Cell(argument10), _Cell(argument11), _Cell(argument12))
            def clone():
                value_54 = capture0._value if not capture0._state else capture0.get()
                value_55 = _Cell(value_54)
                value_56 = capture1._value if not capture1._state else capture1.get()
                value_57 = _Cell(value_56)
                value_58 = capture2._value if not capture2._state else capture2.get()
                value_59 = _Cell(value_58)
                value_60 = capture3._value if not capture3._state else capture3.get()
                value_61 = _storage._copy_e18b50ad06c684(value_60, True)
                value_62 = _Cell(value_61)
                value_63 = capture4._value if not capture4._state else capture4.get()
                value_64 = _storage._copy_e18b50ad06c684(value_63, True)
                value_65 = _Cell(value_64)
                value_66 = capture5._value if not capture5._state else capture5.get()
                value_67 = _storage._copy_e18b50ad06c684(value_66, True)
                value_68 = _Cell(value_67)
                value_69 = capture6._value if not capture6._state else capture6.get()
                value_70 = _Cell(value_69)
                value_71 = capture7._value if not capture7._state else capture7.get()
                value_72 = _Cell(value_71)
                value_73 = capture8._value if not capture8._state else capture8.get()
                value_74 = _Cell(value_73)
                return value_53(value_55, value_57, value_59, value_62, value_65, value_68, value_70, value_72, value_74)
            return _Function(fn____npm_cache_packages_77ff974cddf37ce0f2_0561ef521c, invoke, clone, state._function_code(fn____npm_cache_packages_77ff974cddf37ce0f2_0561ef521c), (state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8,))
        value_75 = value_53(value_36, value_38, value_40, value_42, value_44, value_46, value_48, value_50, value_52)
        value_76 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, "", 2.0, "", False, True, value_75, True)
        value_77 = _Cell(value_76)
        value_78 = _Vector([value_34, value_77], 2)
        local_t2p_l1752_a379a55461_78 = _Cell(value_78)
        value_80 = local_t2p_l1752_a379a55461_78
        value_81 = value_80
        value_82 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_30, value_31, value_81, "each", True, True)
        value_83 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_83
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_77ff974cddf37ce0f2_1a54ef812c = False
def fn____npm_cache_packages_77ff974cddf37ce0f2_1a54ef812c(state, local_t2p_l1753_86c471d44f_0, local_t2p_l1754_c6fa8987d4_1, local_t2p_l1755_fd2098fd46_2, local_t2p_l1756_25fbec2ec3_3, local_t2p_l1757_1d9acc1885_4, local_t2p_l1758_fe53652931_5, local_t2p_l1759_d77ab98d2b_6, local_t2p_l1760_a56754c5c5_7, _by_value=False):
    "Generated function: fn____npm_cache_packages_77ff974cddf37ce0f2_1a54ef812c"
    if not _by_value:
        local_t2p_l1753_86c471d44f_0 = local_t2p_l1753_86c471d44f_0._value if not local_t2p_l1753_86c471d44f_0._state else local_t2p_l1753_86c471d44f_0.get()
        local_t2p_l1754_c6fa8987d4_1 = local_t2p_l1754_c6fa8987d4_1._value if not local_t2p_l1754_c6fa8987d4_1._state else local_t2p_l1754_c6fa8987d4_1.get()
        local_t2p_l1755_fd2098fd46_2 = local_t2p_l1755_fd2098fd46_2._value if not local_t2p_l1755_fd2098fd46_2._state else local_t2p_l1755_fd2098fd46_2.get()
        local_t2p_l1756_25fbec2ec3_3 = local_t2p_l1756_25fbec2ec3_3._value if not local_t2p_l1756_25fbec2ec3_3._state else local_t2p_l1756_25fbec2ec3_3.get()
        local_t2p_l1757_1d9acc1885_4 = local_t2p_l1757_1d9acc1885_4._value if not local_t2p_l1757_1d9acc1885_4._state else local_t2p_l1757_1d9acc1885_4.get()
        local_t2p_l1758_fe53652931_5 = local_t2p_l1758_fe53652931_5._value if not local_t2p_l1758_fe53652931_5._state else local_t2p_l1758_fe53652931_5.get()
        local_t2p_l1759_d77ab98d2b_6 = local_t2p_l1759_d77ab98d2b_6._value if not local_t2p_l1759_d77ab98d2b_6._state else local_t2p_l1759_d77ab98d2b_6.get()
        local_t2p_l1760_a56754c5c5_7 = local_t2p_l1760_a56754c5c5_7._value if not local_t2p_l1760_a56754c5c5_7._state else local_t2p_l1760_a56754c5c5_7.get()
    global _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_1a54ef812c, unit_51fda80c043a
    if not _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_1a54ef812c:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_1a54ef812c = True
    try:
        value_9 = local_t2p_l1753_86c471d44f_0
        value_10 = local_t2p_l1754_c6fa8987d4_1
        value_11 = local_t2p_l1755_fd2098fd46_2
        value_12 = local_t2p_l1756_25fbec2ec3_3
        value_13 = local_t2p_l1760_a56754c5c5_7
        value_14 = _Cell(value_13)
        value_15 = local_t2p_l1757_1d9acc1885_4
        value_16 = _Cell(value_15)
        value_17 = local_t2p_l1758_fe53652931_5
        value_18 = _Cell(value_17)
        value_19 = local_t2p_l1759_d77ab98d2b_6
        value_20 = _Cell(value_19)
        value_21 = local_t2p_l1760_a56754c5c5_7
        value_22 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_21, 0.0, True)
        value_23 = local_t2p_l1760_a56754c5c5_7
        value_24 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_23, 1.0, True)
        value_25 = local_t2p_l1760_a56754c5c5_7
        value_26 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_25, 2.0, True)
        value_27 = local_t2p_l1760_a56754c5c5_7
        value_28 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_27, 3.0, True)
        value_29 = fn____npm_cache_packages_77ff974cddf37ce0f2_0cc2c0117c(state, value_9, value_10, value_11, value_12, value_14, value_16, value_18, value_20, value_22, value_24, value_26, value_28, True)
        return value_29
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_77ff974cddf37ce0f2_29f2049a12 = False
def fn____npm_cache_packages_77ff974cddf37ce0f2_29f2049a12(state, local_t2p_l1849_0bfb7e6490_0, local_t2p_l1850_2aec6ece6e_1, local_t2p_l1851_a3abf82a2e_2, local_t2p_l1852_16a853ecf2_3, local_t2p_l1853_8f5ffdd6e7_4, local_t2p_l1854_9627dafb4c_5, local_t2p_l1855_109a78123b_6, local_t2p_l1856_7b4f91d086_7, local_t2p_l1857_e754516cbe_8, local_t2p_l1858_9f52d502c9_9, _by_value=False):
    "Generated function: fn____npm_cache_packages_77ff974cddf37ce0f2_29f2049a12"
    if not _by_value:
        local_t2p_l1849_0bfb7e6490_0 = local_t2p_l1849_0bfb7e6490_0._value if not local_t2p_l1849_0bfb7e6490_0._state else local_t2p_l1849_0bfb7e6490_0.get()
        local_t2p_l1850_2aec6ece6e_1 = local_t2p_l1850_2aec6ece6e_1._value if not local_t2p_l1850_2aec6ece6e_1._state else local_t2p_l1850_2aec6ece6e_1.get()
        local_t2p_l1855_109a78123b_6 = local_t2p_l1855_109a78123b_6._value if not local_t2p_l1855_109a78123b_6._state else local_t2p_l1855_109a78123b_6.get()
        local_t2p_l1856_7b4f91d086_7 = local_t2p_l1856_7b4f91d086_7._value if not local_t2p_l1856_7b4f91d086_7._state else local_t2p_l1856_7b4f91d086_7.get()
        local_t2p_l1857_e754516cbe_8 = local_t2p_l1857_e754516cbe_8._value if not local_t2p_l1857_e754516cbe_8._state else local_t2p_l1857_e754516cbe_8.get()
        local_t2p_l1858_9f52d502c9_9 = local_t2p_l1858_9f52d502c9_9._value if not local_t2p_l1858_9f52d502c9_9._state else local_t2p_l1858_9f52d502c9_9.get()
    global _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_29f2049a12, unit_2bc0b27e3f94, unit_51fda80c043a, unit_73e301235121, unit_7b3fe7ddb961, unit_9efdf695ef3d, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_d79bc5f7d0bd, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_29f2049a12:
        from pcc_npm_immer.units.dist.immer_de4d652390.functions import part_f as unit_2bc0b27e3f94
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_npm_immer.units.dist.immer_de4d652390.functions import part_3 as unit_9efdf695ef3d
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_29f2049a12 = True
    try:
        value_11 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "base_", True, True)
        local_t2p_l1859_4515f94886_11 = value_11
        value_13 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "copy_", True, True)
        local_t2p_l1860_88df748d5e_13 = value_13
        value_15 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "i", True, True)
        local_t2p_l1861_7f3083a11d_15 = value_15
        value_17 = local_t2p_l1855_109a78123b_6
        value_18 = unit_73e301235121.fn_t2p_rt_core_ts_jsDestructurable_400083___7dbb4cf19b(state, value_17, True)
        local_t2p_l1862_6ea945241b_18 = value_18
        value_20 = local_t2p_l1859_4515f94886_11
        value_21 = local_t2p_l1862_6ea945241b_18
        value_22 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_21, "base_", True)
        value_23 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_20, value_22, True)
        value_24 = local_t2p_l1860_88df748d5e_13
        value_25 = local_t2p_l1862_6ea945241b_18
        value_26 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_25, "copy_", True)
        value_27 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_24, value_26, True)
        value_28 = local_t2p_l1861_7f3083a11d_15
        value_29 = 0.0
        value_30 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_29,))
        value_31 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_28, value_30, True)
        value_32 = local_t2p_l1859_4515f94886_11
        value_33 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_32, True)
        local_t2p_l1863_e76151f006_33 = value_33
        value_35 = local_t2p_l1863_e76151f006_33
        value_36 = "forEach"
        value_37 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_36,))
        value_38 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_35, value_37, True)
        local_t2p_l1864_a067946e3c_38 = value_38
        value_40 = local_t2p_l1863_e76151f006_33
        value_41 = local_t2p_l1864_a067946e3c_38
        value_42 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_40, value_41, True)
        local_t2p_l1865_3054ec7dc7_42 = value_42
        value_44 = local_t2p_l1865_3054ec7dc7_42
        value_45 = local_t2p_l1863_e76151f006_33
        value_46 = local_t2p_l1864_a067946e3c_38
        value_47 = local_t2p_l1849_0bfb7e6490_0
        value_48 = _Cell(value_47)
        value_49 = local_t2p_l1850_2aec6ece6e_1
        value_50 = _Cell(value_49)
        value_51 = local_t2p_l1856_7b4f91d086_7
        value_52 = _Cell(value_51)
        value_53 = local_t2p_l1857_e754516cbe_8
        value_54 = _Cell(value_53)
        value_55 = local_t2p_l1858_9f52d502c9_9
        value_56 = _Cell(value_55)
        value_57 = local_t2p_l1860_88df748d5e_13
        value_58 = _Cell(value_57)
        value_59 = local_t2p_l1861_7f3083a11d_15
        value_60 = _Cell(value_59)
        def value_61(capture0, capture1, capture2, capture3, capture4, capture5, capture6):
            def invoke(argument7, argument8, argument9, argument10):
                return unit_9efdf695ef3d.fn____npm_cache_packages_77ff974cddf37ce0f2_aa9b6d5f05(state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, _Cell(argument7), _Cell(argument8), _Cell(argument9), _Cell(argument10))
            def clone():
                value_62 = capture0._value if not capture0._state else capture0.get()
                value_63 = _Cell(value_62)
                value_64 = capture1._value if not capture1._state else capture1.get()
                value_65 = _Cell(value_64)
                value_66 = capture2._value if not capture2._state else capture2.get()
                value_67 = _storage._copy_e18b50ad06c684(value_66, True)
                value_68 = _Cell(value_67)
                value_69 = capture3._value if not capture3._state else capture3.get()
                value_70 = _storage._copy_e18b50ad06c684(value_69, True)
                value_71 = _Cell(value_70)
                value_72 = capture4._value if not capture4._state else capture4.get()
                value_73 = _storage._copy_e18b50ad06c684(value_72, True)
                value_74 = _Cell(value_73)
                value_75 = capture5._value if not capture5._state else capture5.get()
                value_76 = _Cell(value_75)
                value_77 = capture6._value if not capture6._state else capture6.get()
                value_78 = _Cell(value_77)
                return value_61(value_63, value_65, value_68, value_71, value_74, value_76, value_78)
            return _Function(unit_9efdf695ef3d.fn____npm_cache_packages_77ff974cddf37ce0f2_aa9b6d5f05, invoke, clone, state._function_code(unit_9efdf695ef3d.fn____npm_cache_packages_77ff974cddf37ce0f2_aa9b6d5f05), (state, capture0, capture1, capture2, capture3, capture4, capture5, capture6,))
        value_79 = value_61(value_48, value_50, value_52, value_54, value_56, value_58, value_60)
        value_80 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, "", 1.0, "", False, True, value_79, True)
        value_81 = _Cell(value_80)
        value_82 = _Vector([value_81], 1)
        local_t2p_l1866_e0aae943ee_82 = _Cell(value_82)
        value_84 = local_t2p_l1866_e0aae943ee_82
        value_85 = value_84
        value_86 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_44, value_45, value_46, value_85, True)
        value_87 = value_86
        value_88 = 0.0
        value_89 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_88,))
        local_t2p_l1867_e9ac9d80de_89 = value_89
        value_91 = local_t2p_l1861_7f3083a11d_15
        value_92 = local_t2p_l1867_e9ac9d80de_89
        value_93 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_91, value_92, True)
        value_94 = local_t2p_l1867_e9ac9d80de_89
        value_95 = value_94
        value_96 = value_95
        value_97 = local_t2p_l1860_88df748d5e_13
        value_98 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_97, True)
        local_t2p_l1868_f25c87dba6_98 = value_98
        value_100 = local_t2p_l1868_f25c87dba6_98
        value_101 = "forEach"
        value_102 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_101,))
        value_103 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_100, value_102, True)
        local_t2p_l1869_cfd063d77a_103 = value_103
        value_105 = local_t2p_l1868_f25c87dba6_98
        value_106 = local_t2p_l1869_cfd063d77a_103
        value_107 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_105, value_106, True)
        local_t2p_l1870_dd6130e573_107 = value_107
        value_109 = local_t2p_l1870_dd6130e573_107
        value_110 = local_t2p_l1868_f25c87dba6_98
        value_111 = local_t2p_l1869_cfd063d77a_103
        value_112 = local_t2p_l1849_0bfb7e6490_0
        value_113 = _Cell(value_112)
        value_114 = local_t2p_l1850_2aec6ece6e_1
        value_115 = _Cell(value_114)
        value_116 = local_t2p_l1856_7b4f91d086_7
        value_117 = _Cell(value_116)
        value_118 = local_t2p_l1857_e754516cbe_8
        value_119 = _Cell(value_118)
        value_120 = local_t2p_l1858_9f52d502c9_9
        value_121 = _Cell(value_120)
        value_122 = local_t2p_l1859_4515f94886_11
        value_123 = _Cell(value_122)
        value_124 = local_t2p_l1861_7f3083a11d_15
        value_125 = _Cell(value_124)
        def value_126(capture0, capture1, capture2, capture3, capture4, capture5, capture6):
            def invoke(argument7, argument8, argument9, argument10):
                return unit_2bc0b27e3f94.fn____npm_cache_packages_77ff974cddf37ce0f2_59919453dd(state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, _Cell(argument7), _Cell(argument8), _Cell(argument9), _Cell(argument10))
            def clone():
                value_127 = capture0._value if not capture0._state else capture0.get()
                value_128 = _Cell(value_127)
                value_129 = capture1._value if not capture1._state else capture1.get()
                value_130 = _Cell(value_129)
                value_131 = capture2._value if not capture2._state else capture2.get()
                value_132 = _storage._copy_e18b50ad06c684(value_131, True)
                value_133 = _Cell(value_132)
                value_134 = capture3._value if not capture3._state else capture3.get()
                value_135 = _storage._copy_e18b50ad06c684(value_134, True)
                value_136 = _Cell(value_135)
                value_137 = capture4._value if not capture4._state else capture4.get()
                value_138 = _storage._copy_e18b50ad06c684(value_137, True)
                value_139 = _Cell(value_138)
                value_140 = capture5._value if not capture5._state else capture5.get()
                value_141 = _Cell(value_140)
                value_142 = capture6._value if not capture6._state else capture6.get()
                value_143 = _Cell(value_142)
                return value_126(value_128, value_130, value_133, value_136, value_139, value_141, value_143)
            return _Function(unit_2bc0b27e3f94.fn____npm_cache_packages_77ff974cddf37ce0f2_59919453dd, invoke, clone, state._function_code(unit_2bc0b27e3f94.fn____npm_cache_packages_77ff974cddf37ce0f2_59919453dd), (state, capture0, capture1, capture2, capture3, capture4, capture5, capture6,))
        value_144 = value_126(value_113, value_115, value_117, value_119, value_121, value_123, value_125)
        value_145 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, "", 1.0, "", False, True, value_144, True)
        value_146 = _Cell(value_145)
        value_147 = _Vector([value_146], 1)
        local_t2p_l1871_31683406bd_147 = _Cell(value_147)
        value_149 = local_t2p_l1871_31683406bd_147
        value_150 = value_149
        value_151 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_109, value_110, value_111, value_150, True)
        value_152 = value_151
        value_153 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_153
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_77ff974cddf37ce0f2_7ce2d8b477 = False
def fn____npm_cache_packages_77ff974cddf37ce0f2_7ce2d8b477(state, local_t2p_l2127_9e69c2e225_0, local_t2p_l2128_b9cd7f34da_1, local_t2p_l2129_037c0c526d_2, local_t2p_l2130_58ab0aff0d_3, local_t2p_l2131_81d0144348_4, _by_value=False):
    "Generated function: fn____npm_cache_packages_77ff974cddf37ce0f2_7ce2d8b477"
    if not _by_value:
        local_t2p_l2131_81d0144348_4 = local_t2p_l2131_81d0144348_4._value if not local_t2p_l2131_81d0144348_4._state else local_t2p_l2131_81d0144348_4.get()
    global _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_7ce2d8b477, unit_978244ecfe9e, unit_d79bc5f7d0bd
    if not _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_7ce2d8b477:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_7ce2d8b477 = True
    try:
        value_6 = "Unsupported patch operation: "
        value_7 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_6,))
        value_8 = local_t2p_l2131_81d0144348_4
        value_9 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_7, value_8, True)
        return value_9
        value_10 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_10
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_77ff974cddf37ce0f2_c8c342ccbd = False
def fn____npm_cache_packages_77ff974cddf37ce0f2_c8c342ccbd(state, local_t2p_l2434_8b4f865e85_0, local_t2p_l2435_e2d637ac33_1, local_t2p_l2436_95b0ca7cbf_2, local_t2p_l2437_5a2191b9b0_3, local_t2p_l2438_489e55d1fb_4, local_t2p_l2439_76ef112ef2_5, _by_value=False):
    "Generated function: fn____npm_cache_packages_77ff974cddf37ce0f2_c8c342ccbd"
    if not _by_value:
        local_t2p_l2434_8b4f865e85_0 = local_t2p_l2434_8b4f865e85_0._value if not local_t2p_l2434_8b4f865e85_0._state else local_t2p_l2434_8b4f865e85_0.get()
        local_t2p_l2435_e2d637ac33_1 = local_t2p_l2435_e2d637ac33_1._value if not local_t2p_l2435_e2d637ac33_1._state else local_t2p_l2435_e2d637ac33_1.get()
        local_t2p_l2436_95b0ca7cbf_2 = local_t2p_l2436_95b0ca7cbf_2._value if not local_t2p_l2436_95b0ca7cbf_2._state else local_t2p_l2436_95b0ca7cbf_2.get()
        local_t2p_l2437_5a2191b9b0_3 = local_t2p_l2437_5a2191b9b0_3._value if not local_t2p_l2437_5a2191b9b0_3._state else local_t2p_l2437_5a2191b9b0_3.get()
        local_t2p_l2438_489e55d1fb_4 = local_t2p_l2438_489e55d1fb_4._value if not local_t2p_l2438_489e55d1fb_4._state else local_t2p_l2438_489e55d1fb_4.get()
        local_t2p_l2439_76ef112ef2_5 = local_t2p_l2439_76ef112ef2_5._value if not local_t2p_l2439_76ef112ef2_5._state else local_t2p_l2439_76ef112ef2_5.get()
    global _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_c8c342ccbd, unit_36bf0d881db7, unit_51fda80c043a
    if not _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_c8c342ccbd:
        from pcc_npm_immer.units.dist.immer_de4d652390.functions import part_5 as unit_36bf0d881db7
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_c8c342ccbd = True
    try:
        value_7 = local_t2p_l2434_8b4f865e85_0
        value_8 = local_t2p_l2435_e2d637ac33_1
        value_9 = _Cell(value_8)
        value_10 = local_t2p_l2436_95b0ca7cbf_2
        value_11 = _Cell(value_10)
        value_12 = local_t2p_l2438_489e55d1fb_4
        value_13 = local_t2p_l2437_5a2191b9b0_3
        value_14 = _Cell(value_13)
        value_15 = local_t2p_l2439_76ef112ef2_5
        value_16 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_15, 0.0, True)
        value_17 = local_t2p_l2439_76ef112ef2_5
        value_18 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_17, 1.0, True)
        value_19 = unit_36bf0d881db7.fn____npm_cache_packages_77ff974cddf37ce0f2_7212daa458(state, value_7, value_9, value_11, value_12, value_14, value_16, value_18, True)
        return value_19
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_77ff974cddf37ce0f2_640ef60343 = False
def fn____npm_cache_packages_77ff974cddf37ce0f2_640ef60343(state, local_t2p_l2440_51d05a4ade_0, local_t2p_l2441_ef1319cc27_1, local_t2p_l2442_d1de26613c_2, local_t2p_l2443_fea6db5a37_3, local_t2p_l2444_e63c9e0969_4, local_t2p_l2445_cfae4eb089_5, _by_value=False):
    "Generated function: fn____npm_cache_packages_77ff974cddf37ce0f2_640ef60343"
    if not _by_value:
        local_t2p_l2441_ef1319cc27_1 = local_t2p_l2441_ef1319cc27_1._value if not local_t2p_l2441_ef1319cc27_1._state else local_t2p_l2441_ef1319cc27_1.get()
        local_t2p_l2442_d1de26613c_2 = local_t2p_l2442_d1de26613c_2._value if not local_t2p_l2442_d1de26613c_2._state else local_t2p_l2442_d1de26613c_2.get()
        local_t2p_l2443_fea6db5a37_3 = local_t2p_l2443_fea6db5a37_3._value if not local_t2p_l2443_fea6db5a37_3._state else local_t2p_l2443_fea6db5a37_3.get()
        local_t2p_l2445_cfae4eb089_5 = local_t2p_l2445_cfae4eb089_5._value if not local_t2p_l2445_cfae4eb089_5._state else local_t2p_l2445_cfae4eb089_5.get()
    global _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_640ef60343, unit_014911dcc996, unit_3d0c4d3b503e, unit_51fda80c043a, unit_73e301235121, unit_76991e6ba1af, unit_7b3fe7ddb961, unit_96befe66df6e, unit_978244ecfe9e, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_c5fed1039dd5, unit_d79bc5f7d0bd, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_640ef60343:
        from pcc_npm_immer.units.dist import immer_de4d652390 as unit_014911dcc996
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_npm_immer.units.dist.immer_de4d652390.functions import part_4 as unit_76991e6ba1af
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_npm_immer.units.dist.immer_de4d652390.functions import part_9 as unit_96befe66df6e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_640ef60343 = True
    try:
        value_7 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "state", False, True)
        local_t2p_l2446_64ab0a8afa_7 = value_7
        value_9 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "value", False, True)
        local_t2p_l2447_a7ea26a893_9 = value_9
        value_11 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "draft", False, True)
        local_t2p_l2448_150f760444_11 = value_11
        value_13 = local_t2p_l2446_64ab0a8afa_7
        value_14 = local_t2p_l2443_fea6db5a37_3
        value_15 = state.global____npm_cache_packages_77ff974cddf37ce0f2_978b8cd868
        value_15 = value_15._value if not value_15._state else value_15.get()
        value_16 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_15, "DRAFT_STATE", True)
        value_17 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsGetKey_358758____d3e7ff3efc(state, value_14, value_16, True)
        value_18 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_13, value_17, True)
        value_19 = local_t2p_l2442_d1de26613c_2
        value_20 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_19, True)
        value_21 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_22 = local_t2p_l2446_64ab0a8afa_7
        value_23 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_22, True)
        value_24 = _Cell(value_23)
        value_25 = _Vector([value_24], 1)
        local_t2p_l2449_b8a9244297_25 = _Cell(value_25)
        value_27 = local_t2p_l2449_b8a9244297_25
        value_28 = value_27
        value_29 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_20, value_21, value_28, "assertUnrevoked", True, True)
        value_30 = local_t2p_l2447_a7ea26a893_9
        def value_31():
            def invoke(argument0, argument1, argument2, argument3):
                return unit_76991e6ba1af.fn____npm_cache_packages_77ff974cddf37ce0f2_188bc59231(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
            def clone():
                return value_31()
            return _Function(unit_76991e6ba1af.fn____npm_cache_packages_77ff974cddf37ce0f2_188bc59231, invoke, clone, state._function_code(unit_76991e6ba1af.fn____npm_cache_packages_77ff974cddf37ce0f2_188bc59231), (state, ))
        value_32 = value_31()
        value_33 = unit_73e301235121.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_4417b5a705(state, "___npm_cache_packages_77ff974cddf37ce0f28ebf3d80cde63ead56357d81f2962cbbb78e462b5dc32036b01b9b9d397795a625064e2c5d8e4551ae6a4d91810cf2480956efab38e56f_package_dist_immer_mjs:4647", "latest", 1.0, "", True, True, value_32, True)
        value_34 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_35 = local_t2p_l2446_64ab0a8afa_7
        value_36 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_35, True)
        value_37 = _Cell(value_36)
        value_38 = _Vector([value_37], 1)
        local_t2p_l2450_94a4688321_38 = _Cell(value_38)
        value_40 = local_t2p_l2450_94a4688321_38
        value_41 = value_40
        value_42 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_33, value_34, value_41, "latest", True, True)
        local_t2p_l2451_e67bed8ef2_42 = value_42
        value_44 = local_t2p_l2451_e67bed8ef2_42
        value_45 = "get"
        value_46 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_45,))
        value_47 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_44, value_46, True)
        local_t2p_l2452_101c308f0b_47 = value_47
        value_49 = local_t2p_l2451_e67bed8ef2_42
        value_50 = local_t2p_l2452_101c308f0b_47
        value_51 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_49, value_50, True)
        local_t2p_l2453_b3eef3dbe4_51 = value_51
        value_53 = local_t2p_l2453_b3eef3dbe4_51
        value_54 = local_t2p_l2451_e67bed8ef2_42
        value_55 = local_t2p_l2452_101c308f0b_47
        value_56 = local_t2p_l2445_cfae4eb089_5
        value_57 = _Cell(value_56)
        value_58 = _Vector([value_57], 1)
        local_t2p_l2454_9eb3b13c12_58 = _Cell(value_58)
        value_60 = local_t2p_l2454_9eb3b13c12_58
        value_61 = value_60
        value_62 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_53, value_54, value_55, value_61, True)
        value_63 = value_62
        value_64 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_30, value_63, True)
        value_65 = local_t2p_l2446_64ab0a8afa_7
        value_66 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_65, True)
        value_67 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_66, "finalized_", True)
        local_t2p_l2455_fb9c441385_67 = value_67
        value_69 = local_t2p_l2455_fb9c441385_67
        value_70 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_69, True)
        if value_70:
            value_72 = local_t2p_l2455_fb9c441385_67
            value_71 = value_72
        else:
            def value_73():
                def invoke(argument0, argument1, argument2, argument3):
                    return unit_76991e6ba1af.fn____npm_cache_packages_77ff974cddf37ce0f2_2067e6d6cd(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                def clone():
                    return value_73()
                return _Function(unit_76991e6ba1af.fn____npm_cache_packages_77ff974cddf37ce0f2_2067e6d6cd, invoke, clone, state._function_code(unit_76991e6ba1af.fn____npm_cache_packages_77ff974cddf37ce0f2_2067e6d6cd), (state, ))
            value_74 = value_73()
            value_75 = unit_73e301235121.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_4417b5a705(state, "___npm_cache_packages_77ff974cddf37ce0f28ebf3d80cde63ead56357d81f2962cbbb78e462b5dc32036b01b9b9d397795a625064e2c5d8e4551ae6a4d91810cf2480956efab38e56f_package_dist_immer_mjs:2362", "isDraftable", 1.0, "", True, True, value_74, True)
            value_76 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
            value_77 = local_t2p_l2447_a7ea26a893_9
            value_78 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_77, True)
            value_79 = _Cell(value_78)
            value_80 = _Vector([value_79], 1)
            local_t2p_l2456_4cc45a7726_80 = _Cell(value_80)
            value_82 = local_t2p_l2456_4cc45a7726_80
            value_83 = value_82
            value_84 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_75, value_76, value_83, "isDraftable", True, True)
            value_85 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_84, True)
            value_86 = not (value_85)
            value_87 = value_86
            value_88 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_87,))
            value_71 = value_88
        value_89 = value_71
        value_90 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_89, True)
        if value_90:
            value_91 = local_t2p_l2447_a7ea26a893_9
            value_92 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_91, True)
            return value_92
        else:
            pass
        value_93 = local_t2p_l2447_a7ea26a893_9
        value_94 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_93, True)
        value_95 = local_t2p_l2446_64ab0a8afa_7
        value_96 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_95, True)
        value_97 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_96, "base_", True)
        local_t2p_l2457_9f6f6f6ea3_97 = value_97
        value_99 = local_t2p_l2457_9f6f6f6ea3_97
        value_100 = "get"
        value_101 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_100,))
        value_102 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_99, value_101, True)
        local_t2p_l2458_3038aeeae7_102 = value_102
        value_104 = local_t2p_l2457_9f6f6f6ea3_97
        value_105 = local_t2p_l2458_3038aeeae7_102
        value_106 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_104, value_105, True)
        local_t2p_l2459_fbdadc2596_106 = value_106
        value_108 = local_t2p_l2459_fbdadc2596_106
        value_109 = local_t2p_l2457_9f6f6f6ea3_97
        value_110 = local_t2p_l2458_3038aeeae7_102
        value_111 = local_t2p_l2445_cfae4eb089_5
        value_112 = _Cell(value_111)
        value_113 = _Vector([value_112], 1)
        local_t2p_l2460_906edaa89e_113 = _Cell(value_113)
        value_115 = local_t2p_l2460_906edaa89e_113
        value_116 = value_115
        value_117 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_108, value_109, value_110, value_116, True)
        value_118 = value_117
        value_119 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_94, value_118, True)
        value_120 = not (value_119)
        value_121 = value_120
        value_122 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_121,))
        value_123 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_122, True)
        if value_123:
            value_124 = local_t2p_l2447_a7ea26a893_9
            value_125 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_124, True)
            return value_125
        else:
            pass
        value_126 = local_t2p_l2448_150f760444_11
        def value_127():
            def invoke(argument0, argument1, argument2, argument3):
                return unit_96befe66df6e.fn____npm_cache_packages_77ff974cddf37ce0f2_d3a6255d57(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
            def clone():
                return value_127()
            return _Function(unit_96befe66df6e.fn____npm_cache_packages_77ff974cddf37ce0f2_d3a6255d57, invoke, clone, state._function_code(unit_96befe66df6e.fn____npm_cache_packages_77ff974cddf37ce0f2_d3a6255d57), (state, ))
        value_128 = value_127()
        value_129 = unit_73e301235121.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_4417b5a705(state, "___npm_cache_packages_77ff974cddf37ce0f28ebf3d80cde63ead56357d81f2962cbbb78e462b5dc32036b01b9b9d397795a625064e2c5d8e4551ae6a4d91810cf2480956efab38e56f_package_dist_immer_mjs:22449", "createProxy", 2.0, "", True, True, value_128, True)
        value_130 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_131 = local_t2p_l2447_a7ea26a893_9
        value_132 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_131, True)
        value_133 = _Cell(value_132)
        value_134 = local_t2p_l2446_64ab0a8afa_7
        value_135 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_134, True)
        value_136 = _Cell(value_135)
        value_137 = _Vector([value_133, value_136], 2)
        local_t2p_l2461_abb745b547_137 = _Cell(value_137)
        value_139 = local_t2p_l2461_abb745b547_137
        value_140 = value_139
        value_141 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_129, value_130, value_140, "createProxy", True, True)
        value_142 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_126, value_141, True)
        value_143 = local_t2p_l2441_ef1319cc27_1
        value_144 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_143, True)
        value_145 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_146 = local_t2p_l2446_64ab0a8afa_7
        value_147 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_146, True)
        value_148 = _Cell(value_147)
        value_149 = _Vector([value_148], 1)
        local_t2p_l2462_b2c53a0912_149 = _Cell(value_149)
        value_151 = local_t2p_l2462_b2c53a0912_149
        value_152 = value_151
        value_153 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_144, value_145, value_152, "prepareMapCopy", True, True)
        value_154 = local_t2p_l2446_64ab0a8afa_7
        value_155 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_154, True)
        value_156 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_155, "copy_", True)
        local_t2p_l2463_2848b3f9ca_156 = value_156
        value_158 = local_t2p_l2463_2848b3f9ca_156
        value_159 = "set"
        value_160 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_159,))
        value_161 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_158, value_160, True)
        local_t2p_l2464_84c289acfe_161 = value_161
        value_163 = local_t2p_l2463_2848b3f9ca_156
        value_164 = local_t2p_l2464_84c289acfe_161
        value_165 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_163, value_164, True)
        local_t2p_l2465_780bb27ad6_165 = value_165
        value_167 = local_t2p_l2465_780bb27ad6_165
        value_168 = local_t2p_l2463_2848b3f9ca_156
        value_169 = local_t2p_l2464_84c289acfe_161
        value_170 = local_t2p_l2445_cfae4eb089_5
        value_171 = _Cell(value_170)
        value_172 = local_t2p_l2448_150f760444_11
        value_173 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_172, True)
        value_174 = _Cell(value_173)
        value_175 = _Vector([value_171, value_174], 2)
        local_t2p_l2466_3e6af022c2_175 = _Cell(value_175)
        value_177 = local_t2p_l2466_3e6af022c2_175
        value_178 = value_177
        value_179 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_167, value_168, value_169, value_178, True)
        value_180 = value_179
        value_181 = local_t2p_l2448_150f760444_11
        value_182 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_181, True)
        return value_182
        value_183 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_183
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_77ff974cddf37ce0f2_726f3c6b68 = False
def fn____npm_cache_packages_77ff974cddf37ce0f2_726f3c6b68(state, local_t2p_l2808_bf6e59b581_0, local_t2p_l2809_0debf99127_1, local_t2p_l2810_ed32808df7_2, local_t2p_l2811_8f06773cca_3, local_t2p_l2812_10c0989933_4, _by_value=False):
    "Generated function: fn____npm_cache_packages_77ff974cddf37ce0f2_726f3c6b68"
    if not _by_value:
        local_t2p_l2811_8f06773cca_3 = local_t2p_l2811_8f06773cca_3._value if not local_t2p_l2811_8f06773cca_3._state else local_t2p_l2811_8f06773cca_3.get()
    global _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_726f3c6b68, unit_51fda80c043a, unit_7b3fe7ddb961, unit_ac2a4879f67a, unit_d79bc5f7d0bd
    if not _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_726f3c6b68:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_726f3c6b68 = True
    try:
        value_6 = local_t2p_l2811_8f06773cca_3
        local_t2p_l2813_0e06b263a7_6 = value_6
        value_8 = local_t2p_l2813_0e06b263a7_6
        value_9 = "values"
        value_10 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_9,))
        value_11 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_8, value_10, True)
        local_t2p_l2814_3423e72b97_11 = value_11
        value_13 = local_t2p_l2813_0e06b263a7_6
        value_14 = local_t2p_l2814_3423e72b97_11
        value_15 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_13, value_14, True)
        local_t2p_l2815_762c15c3b1_15 = value_15
        value_17 = local_t2p_l2815_762c15c3b1_15
        value_18 = local_t2p_l2813_0e06b263a7_6
        value_19 = local_t2p_l2814_3423e72b97_11
        value_20 = _Vector([], 0)
        local_t2p_l2816_2b9d7cce37_20 = _Cell(value_20)
        value_22 = local_t2p_l2816_2b9d7cce37_20
        value_23 = value_22
        value_24 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_17, value_18, value_19, value_23, True)
        value_25 = value_24
        return value_25
        value_26 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_26
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_77ff974cddf37ce0f2_1cf2f433f4 = False
def fn____npm_cache_packages_77ff974cddf37ce0f2_1cf2f433f4(state):
    "Generated function: fn____npm_cache_packages_77ff974cddf37ce0f2_1cf2f433f4"
    global _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_1cf2f433f4, unit_014911dcc996
    if not _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_1cf2f433f4:
        from pcc_npm_immer.units.dist import immer_de4d652390 as unit_014911dcc996
        _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_1cf2f433f4 = True
    _leaf_result = None
    value_1 = state.global____npm_cache_packages_77ff974cddf37ce0f2_b3e974251f
    value_1 = value_1._value if not value_1._state else value_1.get()
    _leaf_result = value_1
    return _leaf_result

_linked_fn____npm_cache_packages_77ff974cddf37ce0f2_2ea7f7e691 = False
def fn____npm_cache_packages_77ff974cddf37ce0f2_2ea7f7e691(state):
    "Generated function: fn____npm_cache_packages_77ff974cddf37ce0f2_2ea7f7e691"
    global _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_2ea7f7e691, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_2ea7f7e691:
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_2ea7f7e691 = True
    try:
        value_1 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleVarCell_5723____00f4678e59(state, "produceWithPatches", True)
        return value_1
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_77ff974cddf37ce0f2_f9105dc953 = False
def fn____npm_cache_packages_77ff974cddf37ce0f2_f9105dc953(state):
    "Generated function: fn____npm_cache_packages_77ff974cddf37ce0f2_f9105dc953"
    global _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_f9105dc953, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_f9105dc953:
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_f9105dc953 = True
    try:
        value_1 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleVarCell_5723____00f4678e59(state, "createDraft", True)
        return value_1
        return None
    except _Return as returned:
        return returned.value
