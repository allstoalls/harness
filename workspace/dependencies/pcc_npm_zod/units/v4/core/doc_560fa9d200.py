# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_npm_zod._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _leave, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_npm_zod import _values as _storage
_linked_fn____npm_cache_packages_e149b34141797f1bdf_9219a27ccc = False
def fn____npm_cache_packages_e149b34141797f1bdf_9219a27ccc(state) -> None:
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_9219a27ccc"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_9219a27ccc, unit_4d89f1d7a209, unit_73e301235121, unit_a3f5c78ce292, unit_ac73ed8aef22, unit_d79bc5f7d0bd, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_9219a27ccc:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_9219a27ccc = True
    try:
        value_1 = state.global____npm_cache_packages_e149b34141797f1bdf_97b281fd1b
        value_1 = value_1._value if not value_1._state else value_1.get()
        value_2 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "Doc", False, True)
        local_t2p_l1_135d58562b_2 = value_2
        value_4 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        local_t2p_l2_2f5406a576_4 = value_4
        value_6 = local_t2p_l1_135d58562b_2
        value_7 = _Cell(value_6)
        def value_8(capture0):
            def invoke(argument1, argument2, argument3):
                return fn____npm_cache_packages_e149b34141797f1bdf_e2cec050a1(state, capture0, _Cell(argument1), _Cell(argument2), _Cell(argument3))
            def clone():
                value_9 = capture0._value if not capture0._state else capture0.get()
                value_10 = _Cell(value_9)
                return value_8(value_10)
            return _Function(fn____npm_cache_packages_e149b34141797f1bdf_e2cec050a1, invoke, clone, state._function_code(fn____npm_cache_packages_e149b34141797f1bdf_e2cec050a1), (state, capture0,))
        value_11 = value_8(value_7)
        value_12 = local_t2p_l2_2f5406a576_4
        value_13 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSourceClassNew_85784____a248521bcf(state, "Doc", value_11, value_12, True)
        local_t2p_l3_4724bf89c3_13 = value_13
        value_15 = local_t2p_l3_4724bf89c3_13
        value_16 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_15, "prototype", True)
        local_t2p_l4_683efe3e44_16 = value_16
        value_18 = local_t2p_l4_683efe3e44_16
        value_19 = local_t2p_l1_135d58562b_2
        value_20 = _Cell(value_19)
        def value_21(capture0):
            def invoke(argument1, argument2):
                return fn____npm_cache_packages_e149b34141797f1bdf_7316ddf385(state, capture0, _Cell(argument1), _Cell(argument2))
            def clone():
                value_22 = capture0._value if not capture0._state else capture0.get()
                value_23 = _Cell(value_22)
                return value_21(value_23)
            return _Function(fn____npm_cache_packages_e149b34141797f1bdf_7316ddf385, invoke, clone, state._function_code(fn____npm_cache_packages_e149b34141797f1bdf_7316ddf385), (state, capture0,))
        value_24 = value_21(value_20)
        value_25 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsSourceFunction_68971____069bac88eb(state, "indented", 1.0, value_24, True)
        value_26 = unit_73e301235121.fn_t2p_rt_core_ts_jsDefineMethod_37115____236b276657(state, value_18, "indented", value_25, True)
        value_27 = local_t2p_l4_683efe3e44_16
        value_28 = local_t2p_l1_135d58562b_2
        value_29 = _Cell(value_28)
        def value_30(capture0):
            def invoke(argument1, argument2):
                return fn____npm_cache_packages_e149b34141797f1bdf_fc9fa0d4c6(state, capture0, _Cell(argument1), _Cell(argument2))
            def clone():
                value_31 = capture0._value if not capture0._state else capture0.get()
                value_32 = _Cell(value_31)
                return value_30(value_32)
            return _Function(fn____npm_cache_packages_e149b34141797f1bdf_fc9fa0d4c6, invoke, clone, state._function_code(fn____npm_cache_packages_e149b34141797f1bdf_fc9fa0d4c6), (state, capture0,))
        value_33 = value_30(value_29)
        value_34 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsSourceFunction_68971____069bac88eb(state, "write", 1.0, value_33, True)
        value_35 = unit_73e301235121.fn_t2p_rt_core_ts_jsDefineMethod_37115____236b276657(state, value_27, "write", value_34, True)
        value_36 = local_t2p_l4_683efe3e44_16
        value_37 = local_t2p_l1_135d58562b_2
        value_38 = _Cell(value_37)
        def value_39(capture0):
            def invoke(argument1, argument2):
                return fn____npm_cache_packages_e149b34141797f1bdf_bcd344303f(state, capture0, _Cell(argument1), _Cell(argument2))
            def clone():
                value_40 = capture0._value if not capture0._state else capture0.get()
                value_41 = _Cell(value_40)
                return value_39(value_41)
            return _Function(fn____npm_cache_packages_e149b34141797f1bdf_bcd344303f, invoke, clone, state._function_code(fn____npm_cache_packages_e149b34141797f1bdf_bcd344303f), (state, capture0,))
        value_42 = value_39(value_38)
        value_43 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsSourceFunction_68971____069bac88eb(state, "compile", 0.0, value_42, True)
        value_44 = unit_73e301235121.fn_t2p_rt_core_ts_jsDefineMethod_37115____236b276657(state, value_36, "compile", value_43, True)
        value_45 = local_t2p_l1_135d58562b_2
        value_46 = local_t2p_l3_4724bf89c3_13
        value_47 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_45, value_46, True)
        value_48 = local_t2p_l3_4724bf89c3_13
        value_49 = value_48
        value_50 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_1, value_49, True)
        return None
    except _Return as returned:
        return returned.value

def fn____npm_cache_packages_e149b34141797f1bdf_ef6b71fe3c(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_ef6b71fe3c"
    try:
        value_1 = _Vector([], 0)
        local_t2p_l5_b0cb50bf84_1 = _Cell(value_1)
        value_3 = local_t2p_l5_b0cb50bf84_1
        return value_3
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_6cd4140104 = False
def fn____npm_cache_packages_e149b34141797f1bdf_6cd4140104(state) -> None:
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_6cd4140104"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_6cd4140104, unit_5f1acd6a945c, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_6cd4140104:
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_6cd4140104 = True
    try:
        value_1 = state.global____npm_cache_packages_e149b34141797f1bdf_f735a0e1ca
        value_1 = value_1._value if not value_1._state else value_1.get()
        value_2 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleSetEntry_2655___ad1e06fb20(state, value_1, True)
        value_3 = state.global____npm_cache_packages_e149b34141797f1bdf_f735a0e1ca
        value_3 = value_3._value if not value_3._state else value_3.get()
        value_4 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleLink_10_6092b55bac(state, value_3, True)
        value_5 = state.global____npm_cache_packages_e149b34141797f1bdf_f735a0e1ca
        value_5 = value_5._value if not value_5._state else value_5.get()
        value_6 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleStart_14678____e20f16cd43(state, value_5, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_055554ee01 = False
def fn____npm_cache_packages_e149b34141797f1bdf_055554ee01(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_055554ee01"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_055554ee01, unit_5f1acd6a945c
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_055554ee01:
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_055554ee01 = True
    try:
        value_1 = state.global____npm_cache_packages_e149b34141797f1bdf_f735a0e1ca
        value_1 = value_1._value if not value_1._state else value_1.get()
        def value_2():
            def invoke():
                return fn____npm_cache_packages_e149b34141797f1bdf_1f766ac01c(state)
            def clone():
                return value_2()
            return _Function(fn____npm_cache_packages_e149b34141797f1bdf_1f766ac01c, invoke, clone, state._function_code(fn____npm_cache_packages_e149b34141797f1bdf_1f766ac01c), (state, ))
        value_3 = value_2()
        value_4 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleCellExp_ec621e7623(state, "Doc", value_1, "Doc_13", value_3, True)
        value_5 = _Cell(value_4)
        value_6 = _Vector([value_5], 1)
        local_t2p_l6_67104717c4_6 = _Cell(value_6)
        value_8 = local_t2p_l6_67104717c4_6
        return value_8
        return None
    except _Return as returned:
        return returned.value

def fn____npm_cache_packages_e149b34141797f1bdf_1805b64449(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_1805b64449"
    try:
        value_1 = _Vector([], 0)
        local_t2p_l7_cf2c831fd4_1 = _Cell(value_1)
        value_3 = local_t2p_l7_cf2c831fd4_1
        return value_3
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_a3534e6963 = False
def fn____npm_cache_packages_e149b34141797f1bdf_a3534e6963(state, local_t2p_l8_73d7c64049_0, local_t2p_l9_48b1474cb7_1, local_t2p_l10_bfb1783f2d_2, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_a3534e6963"
    if not _by_value:
        local_t2p_l9_48b1474cb7_1 = local_t2p_l9_48b1474cb7_1._value if not local_t2p_l9_48b1474cb7_1._state else local_t2p_l9_48b1474cb7_1.get()
        local_t2p_l10_bfb1783f2d_2 = local_t2p_l10_bfb1783f2d_2._value if not local_t2p_l10_bfb1783f2d_2._state else local_t2p_l10_bfb1783f2d_2.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_a3534e6963, unit_3d0c4d3b503e, unit_4d89f1d7a209, unit_978244ecfe9e, unit_d79bc5f7d0bd
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_a3534e6963:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_a3534e6963 = True
    try:
        value_4 = local_t2p_l9_48b1474cb7_1
        local_t2p_l11_3de17e38ad_4 = value_4
        value_6 = "indent"
        value_7 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_6,))
        local_t2p_l12_ce5cecb714_7 = value_7
        value_9 = local_t2p_l11_3de17e38ad_4
        value_10 = local_t2p_l12_ce5cecb714_7
        value_11 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsGetKey_358758____d3e7ff3efc(state, value_9, value_10, True)
        local_t2p_l13_7c5e0b83ce_11 = value_11
        value_13 = local_t2p_l13_7c5e0b83ce_11
        value_14 = 1.0
        value_15 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_14,))
        value_16 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_13, value_15, True)
        local_t2p_l14_1e0578a88a_16 = value_16
        value_18 = local_t2p_l11_3de17e38ad_4
        value_19 = local_t2p_l12_ce5cecb714_7
        value_20 = local_t2p_l14_1e0578a88a_16
        value_21 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSetKeyMode_354490____2404afdcf5(state, value_18, value_19, value_20, True, True)
        value_22 = local_t2p_l14_1e0578a88a_16
        value_23 = value_22
        value_24 = value_23
        value_25 = value_24
        value_26 = None
        try:
            try:
                value_28 = local_t2p_l10_bfb1783f2d_2
                value_29 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                value_30 = local_t2p_l9_48b1474cb7_1
                value_31 = _Cell(value_30)
                value_32 = _Vector([value_31], 1)
                local_t2p_l15_c11a0aeb31_32 = _Cell(value_32)
                value_34 = local_t2p_l15_c11a0aeb31_32
                value_35 = value_34
                value_36 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_28, value_29, value_35, "fn", True, True)
            except _Thrown as value_27:
                raise
        except BaseException as value_27:
            value_26 = value_27
        if not isinstance(value_26, (_Exit, _Abort)):
            try:
                with _Unwinding(state, value_26):
                    value_37 = local_t2p_l9_48b1474cb7_1
                    local_t2p_l16_0ee134e0ea_37 = value_37
                    value_39 = "indent"
                    value_40 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_39,))
                    local_t2p_l17_abcbcd630c_40 = value_40
                    value_42 = local_t2p_l16_0ee134e0ea_37
                    value_43 = local_t2p_l17_abcbcd630c_40
                    value_44 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsGetKey_358758____d3e7ff3efc(state, value_42, value_43, True)
                    local_t2p_l18_8601e4b9fd_44 = value_44
                    def value_46():
                        nonlocal local_t2p_l10_bfb1783f2d_2, local_t2p_l9_48b1474cb7_1
                        value_47 = local_t2p_l18_8601e4b9fd_44
                        value_48 = 1.0
                        value_49 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_48,))
                        value_50 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsSubtract_370274____164f16eac9(state, value_47, value_49, True)
                        local_t2p_l19_4c1a73dcb3_50 = value_50
                        value_52 = local_t2p_l16_0ee134e0ea_37
                        value_53 = local_t2p_l17_abcbcd630c_40
                        value_54 = local_t2p_l19_4c1a73dcb3_50
                        value_55 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSetKeyMode_354490____2404afdcf5(state, value_52, value_53, value_54, True, True)
                        value_56 = local_t2p_l19_4c1a73dcb3_50
                        value_57 = value_56
                        return value_57
                    value_58 = value_46()
                    value_59 = value_58
                    value_60 = value_59
            except BaseException as value_27:
                value_26 = value_27
        if value_26 is not None:
            raise value_26
        value_61 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        raise _Return(value_61)
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_7316ddf385 = False
def fn____npm_cache_packages_e149b34141797f1bdf_7316ddf385(state, local_t2p_l20_414de710bd_0, local_t2p_l21_5df930dc86_1, local_t2p_l22_ac72df1520_2, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_7316ddf385"
    if not _by_value:
        local_t2p_l20_414de710bd_0 = local_t2p_l20_414de710bd_0._value if not local_t2p_l20_414de710bd_0._state else local_t2p_l20_414de710bd_0.get()
        local_t2p_l21_5df930dc86_1 = local_t2p_l21_5df930dc86_1._value if not local_t2p_l21_5df930dc86_1._state else local_t2p_l21_5df930dc86_1.get()
        local_t2p_l22_ac72df1520_2 = local_t2p_l22_ac72df1520_2._value if not local_t2p_l22_ac72df1520_2._state else local_t2p_l22_ac72df1520_2.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_7316ddf385, unit_51fda80c043a
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_7316ddf385:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_7316ddf385 = True
    try:
        value_4 = local_t2p_l20_414de710bd_0
        value_5 = _Cell(value_4)
        value_6 = local_t2p_l21_5df930dc86_1
        value_7 = local_t2p_l22_ac72df1520_2
        value_8 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_7, 0.0, True)
        value_9 = fn____npm_cache_packages_e149b34141797f1bdf_a3534e6963(state, value_5, value_6, value_8, True)
        return value_9
        return None
    except _Return as returned:
        return returned.value

def fn____npm_cache_packages_e149b34141797f1bdf_2c3a88780a(state, local_t2p_l23_70c7383ef8_0, local_t2p_l24_80c640f929_1, local_t2p_l25_e68f9c066f_2, local_t2p_l26_3953cfda15_3, local_t2p_l27_bbe1d21ecf_4, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_2c3a88780a"
    if not _by_value:
        local_t2p_l27_bbe1d21ecf_4 = local_t2p_l27_bbe1d21ecf_4._value if not local_t2p_l27_bbe1d21ecf_4._state else local_t2p_l27_bbe1d21ecf_4.get()
    _leaf_result = None
    value_6 = local_t2p_l27_bbe1d21ecf_4
    _leaf_result = value_6
    return _leaf_result

_linked_fn____npm_cache_packages_e149b34141797f1bdf_55c0f950d1 = False
def fn____npm_cache_packages_e149b34141797f1bdf_55c0f950d1(state, local_t2p_l28_fa5f01525c_0, local_t2p_l29_4c5d1997b2_1, local_t2p_l30_f4b3324412_2, local_t2p_l31_c45a39a612_3, local_t2p_l32_adacdc6612_4, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_55c0f950d1"
    if not _by_value:
        local_t2p_l28_fa5f01525c_0 = local_t2p_l28_fa5f01525c_0._value if not local_t2p_l28_fa5f01525c_0._state else local_t2p_l28_fa5f01525c_0.get()
        local_t2p_l29_4c5d1997b2_1 = local_t2p_l29_4c5d1997b2_1._value if not local_t2p_l29_4c5d1997b2_1._state else local_t2p_l29_4c5d1997b2_1.get()
        local_t2p_l30_f4b3324412_2 = local_t2p_l30_f4b3324412_2._value if not local_t2p_l30_f4b3324412_2._state else local_t2p_l30_f4b3324412_2.get()
        local_t2p_l32_adacdc6612_4 = local_t2p_l32_adacdc6612_4._value if not local_t2p_l32_adacdc6612_4._state else local_t2p_l32_adacdc6612_4.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_55c0f950d1, unit_51fda80c043a
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_55c0f950d1:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_55c0f950d1 = True
    try:
        value_6 = local_t2p_l28_fa5f01525c_0
        value_7 = _Cell(value_6)
        value_8 = local_t2p_l32_adacdc6612_4
        value_9 = _Cell(value_8)
        value_10 = local_t2p_l29_4c5d1997b2_1
        value_11 = _Cell(value_10)
        value_12 = local_t2p_l30_f4b3324412_2
        value_13 = _Cell(value_12)
        value_14 = local_t2p_l32_adacdc6612_4
        value_15 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_14, 0.0, True)
        value_16 = fn____npm_cache_packages_e149b34141797f1bdf_2c3a88780a(state, value_7, value_9, value_11, value_13, value_15, True)
        return value_16
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_ad98f270d2 = False
def fn____npm_cache_packages_e149b34141797f1bdf_ad98f270d2(state, local_t2p_l33_2273933e52_0, local_t2p_l34_ff37ecc8ca_1, local_t2p_l35_b2aa569bbd_2, local_t2p_l36_817f2a98e4_3, local_t2p_l37_91a9f6584d_4, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_ad98f270d2"
    if not _by_value:
        local_t2p_l37_91a9f6584d_4 = local_t2p_l37_91a9f6584d_4._value if not local_t2p_l37_91a9f6584d_4._state else local_t2p_l37_91a9f6584d_4.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_ad98f270d2, unit_51fda80c043a, unit_7b3fe7ddb961, unit_978244ecfe9e, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_d79bc5f7d0bd
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_ad98f270d2:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_ad98f270d2 = True
    try:
        value_6 = local_t2p_l37_91a9f6584d_4
        value_7 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_6, "length", True)
        value_8 = local_t2p_l37_91a9f6584d_4
        local_t2p_l38_1ba6fabe56_8 = value_8
        value_10 = local_t2p_l38_1ba6fabe56_8
        value_11 = "trimStart"
        value_12 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_11,))
        value_13 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_10, value_12, True)
        local_t2p_l39_f5e4bdac94_13 = value_13
        value_15 = local_t2p_l38_1ba6fabe56_8
        value_16 = local_t2p_l39_f5e4bdac94_13
        value_17 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_15, value_16, True)
        local_t2p_l40_8779ef86a9_17 = value_17
        value_19 = local_t2p_l40_8779ef86a9_17
        value_20 = local_t2p_l38_1ba6fabe56_8
        value_21 = local_t2p_l39_f5e4bdac94_13
        value_22 = _Vector([], 0)
        local_t2p_l41_2e65edf862_22 = _Cell(value_22)
        value_24 = local_t2p_l41_2e65edf862_22
        value_25 = value_24
        value_26 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_19, value_20, value_21, value_25, True)
        value_27 = value_26
        value_28 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_27, "length", True)
        value_29 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsSubtract_370274____164f16eac9(state, value_7, value_28, True)
        return value_29
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_77ddd65a75 = False
def fn____npm_cache_packages_e149b34141797f1bdf_77ddd65a75(state, local_t2p_l42_cf6373f4d7_0, local_t2p_l43_afdf41e8b9_1, local_t2p_l44_98e87f3811_2, local_t2p_l45_43479e4ff3_3, local_t2p_l46_1d7e83e9bb_4, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_77ddd65a75"
    if not _by_value:
        local_t2p_l42_cf6373f4d7_0 = local_t2p_l42_cf6373f4d7_0._value if not local_t2p_l42_cf6373f4d7_0._state else local_t2p_l42_cf6373f4d7_0.get()
        local_t2p_l43_afdf41e8b9_1 = local_t2p_l43_afdf41e8b9_1._value if not local_t2p_l43_afdf41e8b9_1._state else local_t2p_l43_afdf41e8b9_1.get()
        local_t2p_l44_98e87f3811_2 = local_t2p_l44_98e87f3811_2._value if not local_t2p_l44_98e87f3811_2._state else local_t2p_l44_98e87f3811_2.get()
        local_t2p_l46_1d7e83e9bb_4 = local_t2p_l46_1d7e83e9bb_4._value if not local_t2p_l46_1d7e83e9bb_4._state else local_t2p_l46_1d7e83e9bb_4.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_77ddd65a75, unit_51fda80c043a
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_77ddd65a75:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_77ddd65a75 = True
    try:
        value_6 = local_t2p_l42_cf6373f4d7_0
        value_7 = _Cell(value_6)
        value_8 = local_t2p_l46_1d7e83e9bb_4
        value_9 = _Cell(value_8)
        value_10 = local_t2p_l43_afdf41e8b9_1
        value_11 = _Cell(value_10)
        value_12 = local_t2p_l44_98e87f3811_2
        value_13 = _Cell(value_12)
        value_14 = local_t2p_l46_1d7e83e9bb_4
        value_15 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_14, 0.0, True)
        value_16 = fn____npm_cache_packages_e149b34141797f1bdf_ad98f270d2(state, value_7, value_9, value_11, value_13, value_15, True)
        return value_16
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_8b435e6d28 = False
def fn____npm_cache_packages_e149b34141797f1bdf_8b435e6d28(state, local_t2p_l47_e24738c294_0, local_t2p_l48_6e13c3f6c3_1, local_t2p_l49_dfa465f779_2, local_t2p_l50_a93244f920_3, local_t2p_l51_495981ac44_4, local_t2p_l52_4223434bf1_5, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_8b435e6d28"
    if not _by_value:
        local_t2p_l48_6e13c3f6c3_1 = local_t2p_l48_6e13c3f6c3_1._value if not local_t2p_l48_6e13c3f6c3_1._state else local_t2p_l48_6e13c3f6c3_1.get()
        local_t2p_l52_4223434bf1_5 = local_t2p_l52_4223434bf1_5._value if not local_t2p_l52_4223434bf1_5._state else local_t2p_l52_4223434bf1_5.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_8b435e6d28, unit_51fda80c043a, unit_7b3fe7ddb961, unit_a28d0c353178, unit_ac2a4879f67a, unit_d79bc5f7d0bd
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_8b435e6d28:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_8b435e6d28 = True
    try:
        value_7 = local_t2p_l52_4223434bf1_5
        local_t2p_l53_5fc9cb59f5_7 = value_7
        value_9 = local_t2p_l53_5fc9cb59f5_7
        value_10 = "slice"
        value_11 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_10,))
        value_12 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_9, value_11, True)
        local_t2p_l54_0591951947_12 = value_12
        value_14 = local_t2p_l53_5fc9cb59f5_7
        value_15 = local_t2p_l54_0591951947_12
        value_16 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_14, value_15, True)
        local_t2p_l55_88de113ff7_16 = value_16
        value_18 = local_t2p_l55_88de113ff7_16
        value_19 = local_t2p_l53_5fc9cb59f5_7
        value_20 = local_t2p_l54_0591951947_12
        value_21 = local_t2p_l48_6e13c3f6c3_1
        value_22 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_21, True)
        value_23 = _Cell(value_22)
        value_24 = _Vector([value_23], 1)
        local_t2p_l56_3eec12e389_24 = _Cell(value_24)
        value_26 = local_t2p_l56_3eec12e389_24
        value_27 = value_26
        value_28 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_18, value_19, value_20, value_27, True)
        value_29 = value_28
        return value_29
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_ab20c543cc = False
def fn____npm_cache_packages_e149b34141797f1bdf_ab20c543cc(state, local_t2p_l57_b6d032597d_0, local_t2p_l58_6c79e4146d_1, local_t2p_l59_1390630493_2, local_t2p_l60_9f8a8b22eb_3, local_t2p_l61_2f58a2b6a6_4, local_t2p_l62_b3013a9588_5, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_ab20c543cc"
    if not _by_value:
        local_t2p_l57_b6d032597d_0 = local_t2p_l57_b6d032597d_0._value if not local_t2p_l57_b6d032597d_0._state else local_t2p_l57_b6d032597d_0.get()
        local_t2p_l58_6c79e4146d_1 = local_t2p_l58_6c79e4146d_1._value if not local_t2p_l58_6c79e4146d_1._state else local_t2p_l58_6c79e4146d_1.get()
        local_t2p_l59_1390630493_2 = local_t2p_l59_1390630493_2._value if not local_t2p_l59_1390630493_2._state else local_t2p_l59_1390630493_2.get()
        local_t2p_l60_9f8a8b22eb_3 = local_t2p_l60_9f8a8b22eb_3._value if not local_t2p_l60_9f8a8b22eb_3._state else local_t2p_l60_9f8a8b22eb_3.get()
        local_t2p_l62_b3013a9588_5 = local_t2p_l62_b3013a9588_5._value if not local_t2p_l62_b3013a9588_5._state else local_t2p_l62_b3013a9588_5.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_ab20c543cc, unit_51fda80c043a
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_ab20c543cc:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_ab20c543cc = True
    try:
        value_7 = local_t2p_l57_b6d032597d_0
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l58_6c79e4146d_1
        value_10 = local_t2p_l62_b3013a9588_5
        value_11 = _Cell(value_10)
        value_12 = local_t2p_l59_1390630493_2
        value_13 = _Cell(value_12)
        value_14 = local_t2p_l60_9f8a8b22eb_3
        value_15 = _Cell(value_14)
        value_16 = local_t2p_l62_b3013a9588_5
        value_17 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_16, 0.0, True)
        value_18 = fn____npm_cache_packages_e149b34141797f1bdf_8b435e6d28(state, value_8, value_9, value_11, value_13, value_15, value_17, True)
        return value_18
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_09d64f0059 = False
def fn____npm_cache_packages_e149b34141797f1bdf_09d64f0059(state, local_t2p_l63_db453540ac_0, local_t2p_l64_adcd6ff785_1, local_t2p_l65_f9c133897b_2, local_t2p_l66_5e235f308e_3, local_t2p_l67_c324e1f797_4, local_t2p_l68_7c1e8a52bd_5, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_09d64f0059"
    if not _by_value:
        local_t2p_l64_adcd6ff785_1 = local_t2p_l64_adcd6ff785_1._value if not local_t2p_l64_adcd6ff785_1._state else local_t2p_l64_adcd6ff785_1.get()
        local_t2p_l68_7c1e8a52bd_5 = local_t2p_l68_7c1e8a52bd_5._value if not local_t2p_l68_7c1e8a52bd_5._state else local_t2p_l68_7c1e8a52bd_5.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_09d64f0059, unit_51fda80c043a, unit_7b3fe7ddb961, unit_978244ecfe9e, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_d79bc5f7d0bd, unit_de618a50001c
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_09d64f0059:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_09d64f0059 = True
    try:
        value_7 = " "
        value_8 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_7,))
        local_t2p_l69_b7c6e616fa_8 = value_8
        value_10 = local_t2p_l69_b7c6e616fa_8
        value_11 = "repeat"
        value_12 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_11,))
        value_13 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_10, value_12, True)
        local_t2p_l70_df915044d4_13 = value_13
        value_15 = local_t2p_l69_b7c6e616fa_8
        value_16 = local_t2p_l70_df915044d4_13
        value_17 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_15, value_16, True)
        local_t2p_l71_410ee583b3_17 = value_17
        value_19 = local_t2p_l71_410ee583b3_17
        value_20 = local_t2p_l69_b7c6e616fa_8
        value_21 = local_t2p_l70_df915044d4_13
        value_22 = local_t2p_l64_adcd6ff785_1
        value_23 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_22, "indent", True)
        value_24 = 2.0
        value_25 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_24,))
        value_26 = unit_de618a50001c.fn_t2p_rt_core_ts_jsMultiply_370511____61f7abd00d(state, value_23, value_25, True)
        value_27 = _Cell(value_26)
        value_28 = _Vector([value_27], 1)
        local_t2p_l72_8a8b358134_28 = _Cell(value_28)
        value_30 = local_t2p_l72_8a8b358134_28
        value_31 = value_30
        value_32 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_19, value_20, value_21, value_31, True)
        value_33 = value_32
        value_34 = local_t2p_l68_7c1e8a52bd_5
        value_35 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_33, value_34, True)
        return value_35
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_7ac2dec5b0 = False
def fn____npm_cache_packages_e149b34141797f1bdf_7ac2dec5b0(state, local_t2p_l73_0c46b7f83c_0, local_t2p_l74_dfd2936577_1, local_t2p_l75_8904cfc5f1_2, local_t2p_l76_7abea40ec6_3, local_t2p_l77_93acd82ba8_4, local_t2p_l78_74f2c69a00_5, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_7ac2dec5b0"
    if not _by_value:
        local_t2p_l73_0c46b7f83c_0 = local_t2p_l73_0c46b7f83c_0._value if not local_t2p_l73_0c46b7f83c_0._state else local_t2p_l73_0c46b7f83c_0.get()
        local_t2p_l74_dfd2936577_1 = local_t2p_l74_dfd2936577_1._value if not local_t2p_l74_dfd2936577_1._state else local_t2p_l74_dfd2936577_1.get()
        local_t2p_l75_8904cfc5f1_2 = local_t2p_l75_8904cfc5f1_2._value if not local_t2p_l75_8904cfc5f1_2._state else local_t2p_l75_8904cfc5f1_2.get()
        local_t2p_l76_7abea40ec6_3 = local_t2p_l76_7abea40ec6_3._value if not local_t2p_l76_7abea40ec6_3._state else local_t2p_l76_7abea40ec6_3.get()
        local_t2p_l78_74f2c69a00_5 = local_t2p_l78_74f2c69a00_5._value if not local_t2p_l78_74f2c69a00_5._state else local_t2p_l78_74f2c69a00_5.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_7ac2dec5b0, unit_51fda80c043a
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_7ac2dec5b0:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_7ac2dec5b0 = True
    try:
        value_7 = local_t2p_l73_0c46b7f83c_0
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l74_dfd2936577_1
        value_10 = local_t2p_l78_74f2c69a00_5
        value_11 = _Cell(value_10)
        value_12 = local_t2p_l75_8904cfc5f1_2
        value_13 = _Cell(value_12)
        value_14 = local_t2p_l76_7abea40ec6_3
        value_15 = _Cell(value_14)
        value_16 = local_t2p_l78_74f2c69a00_5
        value_17 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_16, 0.0, True)
        value_18 = fn____npm_cache_packages_e149b34141797f1bdf_09d64f0059(state, value_8, value_9, value_11, value_13, value_15, value_17, True)
        return value_18
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_39d58676d9 = False
def fn____npm_cache_packages_e149b34141797f1bdf_39d58676d9(state, local_t2p_l79_e582939d8a_0, local_t2p_l80_57d75c6e32_1, local_t2p_l81_ac80d6242e_2, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_39d58676d9"
    if not _by_value:
        local_t2p_l79_e582939d8a_0 = local_t2p_l79_e582939d8a_0._value if not local_t2p_l79_e582939d8a_0._state else local_t2p_l79_e582939d8a_0.get()
        local_t2p_l80_57d75c6e32_1 = local_t2p_l80_57d75c6e32_1._value if not local_t2p_l80_57d75c6e32_1._state else local_t2p_l80_57d75c6e32_1.get()
        local_t2p_l81_ac80d6242e_2 = local_t2p_l81_ac80d6242e_2._value if not local_t2p_l81_ac80d6242e_2._state else local_t2p_l81_ac80d6242e_2.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_39d58676d9, unit_232313f05355, unit_3d0c4d3b503e, unit_4d89f1d7a209, unit_51fda80c043a, unit_7b3fe7ddb961, unit_978244ecfe9e, unit_9cf40e83cb9a, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_c5fed1039dd5, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_39d58676d9:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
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
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_39d58676d9 = True
    try:
        value_4 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "content", False, True)
        local_t2p_l82_620cd159b2_4 = value_4
        value_6 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "lines", False, True)
        local_t2p_l83_8862fa430a_6 = value_6
        value_8 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "minIndent", False, True)
        local_t2p_l84_b80febd6a6_8 = value_8
        value_10 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "dedented", False, True)
        local_t2p_l85_d19e62c43f_10 = value_10
        value_12 = local_t2p_l81_ac80d6242e_2
        value_13 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsTypeof_133334____fcc7812e26(state, value_12, True)
        value_14 = value_13
        value_15 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_14,))
        value_16 = "function"
        value_17 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_16,))
        value_18 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_15, value_17, True)
        value_19 = value_18
        value_20 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_19,))
        value_21 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_20, True)
        if value_21:
            value_22 = local_t2p_l81_ac80d6242e_2
            value_23 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
            value_24 = local_t2p_l80_57d75c6e32_1
            value_25 = _Cell(value_24)
            value_26 = unit_232313f05355.fn_t2p_rt_core_ts_jsObjectNew_21134____b62172c965(state)
            local_t2p_l86_e42fdd540d_26 = value_26
            value_28 = local_t2p_l86_e42fdd540d_26
            value_29 = "sync"
            value_30 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_29,))
            value_31 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_28, "execution", value_30, True)
            value_32 = local_t2p_l86_e42fdd540d_26
            value_33 = value_32
            value_34 = _Cell(value_33)
            value_35 = _Vector([value_25, value_34], 2)
            local_t2p_l87_b8501ed3b0_35 = _Cell(value_35)
            value_37 = local_t2p_l87_b8501ed3b0_35
            value_38 = value_37
            value_39 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_22, value_23, value_38, "arg", True, True)
            value_40 = local_t2p_l81_ac80d6242e_2
            value_41 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
            value_42 = local_t2p_l80_57d75c6e32_1
            value_43 = _Cell(value_42)
            value_44 = unit_232313f05355.fn_t2p_rt_core_ts_jsObjectNew_21134____b62172c965(state)
            local_t2p_l88_53a4f681e3_44 = value_44
            value_46 = local_t2p_l88_53a4f681e3_44
            value_47 = "async"
            value_48 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_47,))
            value_49 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_46, "execution", value_48, True)
            value_50 = local_t2p_l88_53a4f681e3_44
            value_51 = value_50
            value_52 = _Cell(value_51)
            value_53 = _Vector([value_43, value_52], 2)
            local_t2p_l89_8ab40717a2_53 = _Cell(value_53)
            value_55 = local_t2p_l89_8ab40717a2_53
            value_56 = value_55
            value_57 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_40, value_41, value_56, "arg", True, True)
            value_58 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
            raise _Return(value_58)
        else:
            pass
        value_59 = local_t2p_l82_620cd159b2_4
        value_60 = local_t2p_l81_ac80d6242e_2
        value_61 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_59, value_60, True)
        value_62 = local_t2p_l83_8862fa430a_6
        value_63 = local_t2p_l82_620cd159b2_4
        value_64 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_63, True)
        local_t2p_l90_7eadb0def4_64 = value_64
        value_66 = local_t2p_l90_7eadb0def4_64
        value_67 = "split"
        value_68 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_67,))
        value_69 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_66, value_68, True)
        local_t2p_l91_73f9084c56_69 = value_69
        value_71 = local_t2p_l90_7eadb0def4_64
        value_72 = local_t2p_l91_73f9084c56_69
        value_73 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_71, value_72, True)
        local_t2p_l92_887e886a3b_73 = value_73
        value_75 = local_t2p_l92_887e886a3b_73
        value_76 = local_t2p_l90_7eadb0def4_64
        value_77 = local_t2p_l91_73f9084c56_69
        value_78 = "\n"
        value_79 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_78,))
        value_80 = _Cell(value_79)
        value_81 = _Vector([value_80], 1)
        local_t2p_l93_bae8f70828_81 = _Cell(value_81)
        value_83 = local_t2p_l93_bae8f70828_81
        value_84 = value_83
        value_85 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_75, value_76, value_77, value_84, True)
        value_86 = value_85
        local_t2p_l94_457d2acd90_86 = value_86
        value_88 = local_t2p_l94_457d2acd90_86
        value_89 = "filter"
        value_90 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_89,))
        value_91 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_88, value_90, True)
        local_t2p_l95_83189293b8_91 = value_91
        value_93 = local_t2p_l94_457d2acd90_86
        value_94 = local_t2p_l95_83189293b8_91
        value_95 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_93, value_94, True)
        local_t2p_l96_15cb31a92e_95 = value_95
        value_97 = local_t2p_l96_15cb31a92e_95
        value_98 = local_t2p_l94_457d2acd90_86
        value_99 = local_t2p_l95_83189293b8_91
        value_100 = local_t2p_l79_e582939d8a_0
        value_101 = _Cell(value_100)
        def value_102(capture0):
            def invoke(argument1, argument2, argument3, argument4):
                return fn____npm_cache_packages_e149b34141797f1bdf_55c0f950d1(state, capture0, _Cell(argument1), _Cell(argument2), _Cell(argument3), _Cell(argument4))
            def clone():
                value_103 = capture0._value if not capture0._state else capture0.get()
                value_104 = _Cell(value_103)
                return value_102(value_104)
            return _Function(fn____npm_cache_packages_e149b34141797f1bdf_55c0f950d1, invoke, clone, state._function_code(fn____npm_cache_packages_e149b34141797f1bdf_55c0f950d1), (state, capture0,))
        value_105 = value_102(value_101)
        value_106 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, "", 1.0, "(x) => x", False, True, value_105, True)
        value_107 = _Cell(value_106)
        value_108 = _Vector([value_107], 1)
        local_t2p_l97_710aa6b62f_108 = _Cell(value_108)
        value_110 = local_t2p_l97_710aa6b62f_108
        value_111 = value_110
        value_112 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_97, value_98, value_99, value_111, True)
        value_113 = value_112
        value_114 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_62, value_113, True)
        value_115 = local_t2p_l84_b80febd6a6_8
        value_116 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "Math", True, True)
        local_t2p_l98_fb80d8a83a_116 = value_116
        value_118 = local_t2p_l98_fb80d8a83a_116
        value_119 = "min"
        value_120 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_119,))
        value_121 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_118, value_120, True)
        local_t2p_l99_92f082e013_121 = value_121
        value_123 = local_t2p_l98_fb80d8a83a_116
        value_124 = local_t2p_l99_92f082e013_121
        value_125 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_123, value_124, True)
        local_t2p_l100_b145b592de_125 = value_125
        value_127 = local_t2p_l100_b145b592de_125
        value_128 = local_t2p_l98_fb80d8a83a_116
        value_129 = local_t2p_l99_92f082e013_121
        value_130 = _Vector([], 0)
        local_t2p_l101_11840e347f_130 = _Cell(value_130)
        value_132 = local_t2p_l101_11840e347f_130
        value_133 = local_t2p_l83_8862fa430a_6
        value_134 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_133, True)
        local_t2p_l102_cfdbf1cea5_134 = value_134
        value_136 = local_t2p_l102_cfdbf1cea5_134
        value_137 = "map"
        value_138 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_137,))
        value_139 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_136, value_138, True)
        local_t2p_l103_c6600a5705_139 = value_139
        value_141 = local_t2p_l102_cfdbf1cea5_134
        value_142 = local_t2p_l103_c6600a5705_139
        value_143 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_141, value_142, True)
        local_t2p_l104_7e36effbcb_143 = value_143
        value_145 = local_t2p_l104_7e36effbcb_143
        value_146 = local_t2p_l102_cfdbf1cea5_134
        value_147 = local_t2p_l103_c6600a5705_139
        value_148 = local_t2p_l79_e582939d8a_0
        value_149 = _Cell(value_148)
        def value_150(capture0):
            def invoke(argument1, argument2, argument3, argument4):
                return fn____npm_cache_packages_e149b34141797f1bdf_77ddd65a75(state, capture0, _Cell(argument1), _Cell(argument2), _Cell(argument3), _Cell(argument4))
            def clone():
                value_151 = capture0._value if not capture0._state else capture0.get()
                value_152 = _Cell(value_151)
                return value_150(value_152)
            return _Function(fn____npm_cache_packages_e149b34141797f1bdf_77ddd65a75, invoke, clone, state._function_code(fn____npm_cache_packages_e149b34141797f1bdf_77ddd65a75), (state, capture0,))
        value_153 = value_150(value_149)
        value_154 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, "", 1.0, "(x) => x.length - x.trimStart().length", False, True, value_153, True)
        value_155 = _Cell(value_154)
        value_156 = _Vector([value_155], 1)
        local_t2p_l105_94afa48e74_156 = _Cell(value_156)
        value_158 = local_t2p_l105_94afa48e74_156
        value_159 = value_158
        value_160 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_145, value_146, value_147, value_159, True)
        value_161 = value_160
        value_162 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsSpreadInto_290131____204991c9a2(state, value_132, value_161, True)
        value_163 = local_t2p_l101_11840e347f_130
        value_164 = value_163
        value_165 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_127, value_128, value_129, value_164, True)
        value_166 = value_165
        value_167 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_115, value_166, True)
        value_168 = local_t2p_l85_d19e62c43f_10
        value_169 = local_t2p_l83_8862fa430a_6
        value_170 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_169, True)
        local_t2p_l106_ce297db04e_170 = value_170
        value_172 = local_t2p_l106_ce297db04e_170
        value_173 = "map"
        value_174 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_173,))
        value_175 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_172, value_174, True)
        local_t2p_l107_4e12ac27c8_175 = value_175
        value_177 = local_t2p_l106_ce297db04e_170
        value_178 = local_t2p_l107_4e12ac27c8_175
        value_179 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_177, value_178, True)
        local_t2p_l108_d9cd7b3475_179 = value_179
        value_181 = local_t2p_l108_d9cd7b3475_179
        value_182 = local_t2p_l106_ce297db04e_170
        value_183 = local_t2p_l107_4e12ac27c8_175
        value_184 = local_t2p_l79_e582939d8a_0
        value_185 = _Cell(value_184)
        value_186 = local_t2p_l84_b80febd6a6_8
        value_187 = _Cell(value_186)
        def value_188(capture0, capture1):
            def invoke(argument2, argument3, argument4, argument5):
                return fn____npm_cache_packages_e149b34141797f1bdf_ab20c543cc(state, capture0, capture1, _Cell(argument2), _Cell(argument3), _Cell(argument4), _Cell(argument5))
            def clone():
                value_189 = capture0._value if not capture0._state else capture0.get()
                value_190 = _Cell(value_189)
                value_191 = capture1._value if not capture1._state else capture1.get()
                value_192 = _Cell(value_191)
                return value_188(value_190, value_192)
            return _Function(fn____npm_cache_packages_e149b34141797f1bdf_ab20c543cc, invoke, clone, state._function_code(fn____npm_cache_packages_e149b34141797f1bdf_ab20c543cc), (state, capture0, capture1,))
        value_193 = value_188(value_185, value_187)
        value_194 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, "", 1.0, "(x) => x.slice(minIndent)", False, True, value_193, True)
        value_195 = _Cell(value_194)
        value_196 = _Vector([value_195], 1)
        local_t2p_l109_9cb708f1bd_196 = _Cell(value_196)
        value_198 = local_t2p_l109_9cb708f1bd_196
        value_199 = value_198
        value_200 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_181, value_182, value_183, value_199, True)
        value_201 = value_200
        local_t2p_l110_ea352cdc7a_201 = value_201
        value_203 = local_t2p_l110_ea352cdc7a_201
        value_204 = "map"
        value_205 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_204,))
        value_206 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_203, value_205, True)
        local_t2p_l111_90fcc95819_206 = value_206
        value_208 = local_t2p_l110_ea352cdc7a_201
        value_209 = local_t2p_l111_90fcc95819_206
        value_210 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_208, value_209, True)
        local_t2p_l112_d2555c70f0_210 = value_210
        value_212 = local_t2p_l112_d2555c70f0_210
        value_213 = local_t2p_l110_ea352cdc7a_201
        value_214 = local_t2p_l111_90fcc95819_206
        value_215 = local_t2p_l79_e582939d8a_0
        value_216 = _Cell(value_215)
        value_217 = local_t2p_l80_57d75c6e32_1
        value_218 = _Cell(value_217)
        def value_219(capture0, capture1):
            def invoke(argument2, argument3, argument4, argument5):
                return fn____npm_cache_packages_e149b34141797f1bdf_7ac2dec5b0(state, capture0, capture1, _Cell(argument2), _Cell(argument3), _Cell(argument4), _Cell(argument5))
            def clone():
                value_220 = capture0._value if not capture0._state else capture0.get()
                value_221 = _Cell(value_220)
                value_222 = capture1._value if not capture1._state else capture1.get()
                value_223 = _storage._copy_e18b50ad06c684(value_222, True)
                value_224 = _Cell(value_223)
                return value_219(value_221, value_224)
            return _Function(fn____npm_cache_packages_e149b34141797f1bdf_7ac2dec5b0, invoke, clone, state._function_code(fn____npm_cache_packages_e149b34141797f1bdf_7ac2dec5b0), (state, capture0, capture1,))
        value_225 = value_219(value_216, value_218)
        value_226 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, "", 1.0, "(x) => \" \".repeat(this.indent * 2) + x", False, True, value_225, True)
        value_227 = _Cell(value_226)
        value_228 = _Vector([value_227], 1)
        local_t2p_l113_2af19f2002_228 = _Cell(value_228)
        value_230 = local_t2p_l113_2af19f2002_228
        value_231 = value_230
        value_232 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_212, value_213, value_214, value_231, True)
        value_233 = value_232
        value_234 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_168, value_233, True)
        value_235 = local_t2p_l85_d19e62c43f_10
        value_236 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_235, True)
        value_237 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsForOfStart_284206____aeeee07127(state, value_236, True)
        local_t2p_l114_c1b047f1d0_237 = value_237
        value_239 = local_t2p_l114_c1b047f1d0_237
        value_240 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsForOfNext_287520____888bf17603(state, value_239, 0.0, True)
        local_t2p_l115_7d3eede67d_240 = value_240
        value_242 = None
        try:
            try:
                while True:
                    value_244 = local_t2p_l115_7d3eede67d_240
                    value_245 = value_244 >= 0.0
                    value_246 = value_245
                    if not value_246:
                        break
                    try:
                        def value_247():
                            nonlocal local_t2p_l115_7d3eede67d_240, local_t2p_l79_e582939d8a_0, local_t2p_l80_57d75c6e32_1, local_t2p_l81_ac80d6242e_2
                            value_248 = local_t2p_l114_c1b047f1d0_237
                            value_249 = local_t2p_l115_7d3eede67d_240
                            value_250 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsForOfAt_289047____56f5fc81da(state, value_248, value_249, True)
                            local_t2p_l116_1b5eaeac14_250 = value_250
                            value_252 = local_t2p_l80_57d75c6e32_1
                            value_253 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_252, "content", True)
                            local_t2p_l117_eddef7ff3e_253 = value_253
                            value_255 = local_t2p_l117_eddef7ff3e_253
                            value_256 = "push"
                            value_257 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_256,))
                            value_258 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_255, value_257, True)
                            local_t2p_l118_0f6ac37989_258 = value_258
                            value_260 = local_t2p_l117_eddef7ff3e_253
                            value_261 = local_t2p_l118_0f6ac37989_258
                            value_262 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_260, value_261, True)
                            local_t2p_l119_ee62bc8e3f_262 = value_262
                            value_264 = local_t2p_l119_ee62bc8e3f_262
                            value_265 = local_t2p_l117_eddef7ff3e_253
                            value_266 = local_t2p_l118_0f6ac37989_258
                            value_267 = local_t2p_l116_1b5eaeac14_250
                            value_268 = _Cell(value_267)
                            value_269 = _Vector([value_268], 1)
                            local_t2p_l120_83e9545801_269 = _Cell(value_269)
                            value_271 = local_t2p_l120_83e9545801_269
                            value_272 = value_271
                            value_273 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_264, value_265, value_266, value_272, True)
                            value_274 = value_273
                        value_247()
                    except _Continue:
                        pass
                    except _Break:
                        break
                    try:
                        def value_275():
                            nonlocal local_t2p_l115_7d3eede67d_240, local_t2p_l79_e582939d8a_0, local_t2p_l80_57d75c6e32_1, local_t2p_l81_ac80d6242e_2
                            value_276 = local_t2p_l114_c1b047f1d0_237
                            value_277 = local_t2p_l115_7d3eede67d_240
                            value_278 = value_277 + 1.0
                            value_279 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsForOfNext_287520____888bf17603(state, value_276, value_278, True)
                            local_t2p_l115_7d3eede67d_240 = value_279
                        value_275()
                    except _Continue:
                        continue
                    except _Break:
                        break
            except _Thrown as value_243:
                if value_243.type_key == "_exception_e18b50ad06c684":
                    local_t2p_l121_e79894b9e9_279 = _Cell(value_243.value)
                    value_281 = None
                    try:
                        try:
                            def value_283():
                                nonlocal local_t2p_l115_7d3eede67d_240, local_t2p_l79_e582939d8a_0, local_t2p_l80_57d75c6e32_1, local_t2p_l81_ac80d6242e_2
                                value_284 = local_t2p_l114_c1b047f1d0_237
                                value_285 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsForOfClose_286668____964b5bc6b7(state, value_284, True)
                            value_283()
                        except _Thrown as value_282:
                            if value_282.type_key == "_exception_e18b50ad06c684":
                                local_t2p_l122_6062ad4e09_285 = _Cell(value_282.value)
                            else:
                                raise
                    except BaseException as value_282:
                        value_281 = value_282
                    if not isinstance(value_281, (_Exit, _Abort)):
                        try:
                            with _Unwinding(state, value_281):
                                pass
                        except BaseException as value_282:
                            value_281 = value_282
                    if value_281 is not None:
                        raise value_281
                    value_287 = local_t2p_l121_e79894b9e9_279._value if not local_t2p_l121_e79894b9e9_279._state else local_t2p_l121_e79894b9e9_279.get()
                    raise _Thrown("_exception_e18b50ad06c684", value_287, True)
                else:
                    raise
        except BaseException as value_243:
            value_242 = value_243
        if not isinstance(value_242, (_Exit, _Abort)):
            try:
                with _Unwinding(state, value_242):
                    value_288 = local_t2p_l114_c1b047f1d0_237
                    value_289 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsForOfClose_286668____964b5bc6b7(state, value_288, True)
            except BaseException as value_243:
                value_242 = value_243
        if value_242 is not None:
            raise value_242
        value_290 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        raise _Return(value_290)
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_fc9fa0d4c6 = False
def fn____npm_cache_packages_e149b34141797f1bdf_fc9fa0d4c6(state, local_t2p_l123_b768544202_0, local_t2p_l124_90f030d837_1, local_t2p_l125_dfc203f750_2, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_fc9fa0d4c6"
    if not _by_value:
        local_t2p_l123_b768544202_0 = local_t2p_l123_b768544202_0._value if not local_t2p_l123_b768544202_0._state else local_t2p_l123_b768544202_0.get()
        local_t2p_l124_90f030d837_1 = local_t2p_l124_90f030d837_1._value if not local_t2p_l124_90f030d837_1._state else local_t2p_l124_90f030d837_1.get()
        local_t2p_l125_dfc203f750_2 = local_t2p_l125_dfc203f750_2._value if not local_t2p_l125_dfc203f750_2._state else local_t2p_l125_dfc203f750_2.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_fc9fa0d4c6, unit_51fda80c043a
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_fc9fa0d4c6:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_fc9fa0d4c6 = True
    try:
        value_4 = local_t2p_l123_b768544202_0
        value_5 = local_t2p_l124_90f030d837_1
        value_6 = local_t2p_l125_dfc203f750_2
        value_7 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_6, 0.0, True)
        value_8 = fn____npm_cache_packages_e149b34141797f1bdf_39d58676d9(state, value_4, value_5, value_7, True)
        return value_8
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_b8a44d3008 = False
def fn____npm_cache_packages_e149b34141797f1bdf_b8a44d3008(state, local_t2p_l126_a538c967b7_0, local_t2p_l127_ca7e0756c7_1, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_b8a44d3008"
    if not _by_value:
        local_t2p_l127_ca7e0756c7_1 = local_t2p_l127_ca7e0756c7_1._value if not local_t2p_l127_ca7e0756c7_1._state else local_t2p_l127_ca7e0756c7_1.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_b8a44d3008, unit_51fda80c043a, unit_73e301235121, unit_7b3fe7ddb961, unit_978244ecfe9e, unit_9cf40e83cb9a, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_b8a44d3008:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_b8a44d3008 = True
    try:
        value_3 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "F", False, True)
        local_t2p_l128_3a025aedb1_3 = value_3
        value_5 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "content", False, True)
        local_t2p_l129_56603719a4_5 = value_5
        value_7 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "factory", False, True)
        local_t2p_l130_57da4bd172_7 = value_7
        value_9 = local_t2p_l128_3a025aedb1_3
        value_10 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "Function", True, True)
        value_11 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_9, value_10, True)
        value_12 = local_t2p_l129_56603719a4_5
        value_13 = local_t2p_l127_ca7e0756c7_1
        local_t2p_l131_8161343142_13 = value_13
        value_15 = local_t2p_l131_8161343142_13
        value_16 = value_15.tag
        value_17 = value_16 == 0
        value_18 = value_17
        if not value_17:
            value_19 = local_t2p_l131_8161343142_13
            value_20 = value_19.tag
            value_21 = value_20 == 1
            value_18 = value_21
        if value_18:
            value_23 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
            value_22 = value_23
        else:
            value_24 = local_t2p_l131_8161343142_13
            value_25 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_24, "content", True)
            value_22 = value_25
        value_26 = value_22
        local_t2p_l132_5f21fb8a24_26 = value_26
        value_28 = local_t2p_l132_5f21fb8a24_26
        value_29 = value_28.tag
        value_30 = value_29 == 0
        value_31 = value_30
        if not value_30:
            value_32 = local_t2p_l132_5f21fb8a24_26
            value_33 = value_32.tag
            value_34 = value_33 == 1
            value_31 = value_34
        if value_31:
            value_36 = ""
            value_37 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_36,))
            value_38 = _Cell(value_37)
            value_39 = _Vector([value_38], 1)
            local_t2p_l133_93c8fd8dd5_39 = _Cell(value_39)
            value_41 = local_t2p_l133_93c8fd8dd5_39
            value_42 = value_41
            value_43 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArrayNew_64670____2ea65cc3ef(state, value_42, True)
            value_35 = value_43
        else:
            value_44 = local_t2p_l132_5f21fb8a24_26
            value_35 = value_44
        value_45 = value_35
        value_46 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_12, value_45, True)
        value_47 = local_t2p_l130_57da4bd172_7
        value_48 = local_t2p_l128_3a025aedb1_3
        value_49 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_48, True)
        value_50 = _Vector([], 0)
        local_t2p_l134_a802cd0be7_50 = _Cell(value_50)
        value_52 = local_t2p_l134_a802cd0be7_50
        value_53 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "Object", True, True)
        local_t2p_l135_096085a258_53 = value_53
        value_55 = local_t2p_l135_096085a258_53
        value_56 = "keys"
        value_57 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_56,))
        value_58 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_55, value_57, True)
        local_t2p_l136_ae846fa7aa_58 = value_58
        value_60 = local_t2p_l135_096085a258_53
        value_61 = local_t2p_l136_ae846fa7aa_58
        value_62 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_60, value_61, True)
        local_t2p_l137_81d478ef98_62 = value_62
        value_64 = local_t2p_l137_81d478ef98_62
        value_65 = local_t2p_l135_096085a258_53
        value_66 = local_t2p_l136_ae846fa7aa_58
        value_67 = local_t2p_l127_ca7e0756c7_1
        value_68 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_67, "closed", True)
        value_69 = _Cell(value_68)
        value_70 = _Vector([value_69], 1)
        local_t2p_l138_ca7e7b6362_70 = _Cell(value_70)
        value_72 = local_t2p_l138_ca7e7b6362_70
        value_73 = value_72
        value_74 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_64, value_65, value_66, value_73, True)
        value_75 = value_74
        value_76 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsSpreadInto_290131____204991c9a2(state, value_52, value_75, True)
        value_77 = local_t2p_l134_a802cd0be7_50._value if not local_t2p_l134_a802cd0be7_50._state else local_t2p_l134_a802cd0be7_50.get()
        value_78 = "return function ("
        value_79 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_78,))
        value_80 = local_t2p_l127_ca7e0756c7_1
        value_81 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_80, "args", True)
        local_t2p_l139_5521bc3a57_81 = value_81
        value_83 = local_t2p_l139_5521bc3a57_81
        value_84 = "join"
        value_85 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_84,))
        value_86 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_83, value_85, True)
        local_t2p_l140_e536a2cffc_86 = value_86
        value_88 = local_t2p_l139_5521bc3a57_81
        value_89 = local_t2p_l140_e536a2cffc_86
        value_90 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_88, value_89, True)
        local_t2p_l141_870182163f_90 = value_90
        value_92 = local_t2p_l141_870182163f_90
        value_93 = local_t2p_l139_5521bc3a57_81
        value_94 = local_t2p_l140_e536a2cffc_86
        value_95 = ", "
        value_96 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_95,))
        value_97 = _Cell(value_96)
        value_98 = _Vector([value_97], 1)
        local_t2p_l142_7614050236_98 = _Cell(value_98)
        value_100 = local_t2p_l142_7614050236_98
        value_101 = value_100
        value_102 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_92, value_93, value_94, value_101, True)
        value_103 = value_102
        value_104 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTemplateText_160751____a35373537a(state, value_103, True)
        value_105 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_79, value_104, True)
        value_106 = ") {\n"
        value_107 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_106,))
        value_108 = local_t2p_l129_56603719a4_5
        value_109 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_108, True)
        local_t2p_l143_6d81c35155_109 = value_109
        value_111 = local_t2p_l143_6d81c35155_109
        value_112 = "join"
        value_113 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_112,))
        value_114 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_111, value_113, True)
        local_t2p_l144_afba9a0f90_114 = value_114
        value_116 = local_t2p_l143_6d81c35155_109
        value_117 = local_t2p_l144_afba9a0f90_114
        value_118 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_116, value_117, True)
        local_t2p_l145_0cd52f4c23_118 = value_118
        value_120 = local_t2p_l145_0cd52f4c23_118
        value_121 = local_t2p_l143_6d81c35155_109
        value_122 = local_t2p_l144_afba9a0f90_114
        value_123 = "\n"
        value_124 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_123,))
        value_125 = _Cell(value_124)
        value_126 = _Vector([value_125], 1)
        local_t2p_l146_e0c98ecf34_126 = _Cell(value_126)
        value_128 = local_t2p_l146_e0c98ecf34_126
        value_129 = value_128
        value_130 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_120, value_121, value_122, value_129, True)
        value_131 = value_130
        value_132 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTemplateText_160751____a35373537a(state, value_131, True)
        value_133 = "\n};"
        value_134 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_133,))
        value_135 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_132, value_134, True)
        value_136 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_107, value_135, True)
        value_137 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_105, value_136, True)
        value_138 = value_77.capacity
        try:
            value_77.cells.append(_Cell(value_137))
            value_139 = len(value_77.cells)
            value_77.capacity = value_138 if value_139 <= value_138 else max(value_139, max(1, value_138 * 2))
            if value_77.capacity != value_138:
                value_77.owner = object()
        except (MemoryError, OverflowError):
            raise PortableFault(1, None)
        value_140 = local_t2p_l134_a802cd0be7_50
        value_141 = value_140
        value_142 = unit_73e301235121.fn_t2p_rt_core_ts_jsConstruct_93262____3fd04064d5(state, value_49, value_141, True)
        value_143 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_47, value_142, True)
        value_144 = local_t2p_l130_57da4bd172_7
        value_145 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_144, True)
        value_146 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_147 = _Vector([], 0)
        local_t2p_l147_f90dc91665_147 = _Cell(value_147)
        value_149 = local_t2p_l147_f90dc91665_147
        value_150 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "Object", True, True)
        local_t2p_l148_6d4368a803_150 = value_150
        value_152 = local_t2p_l148_6d4368a803_150
        value_153 = "values"
        value_154 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_153,))
        value_155 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_152, value_154, True)
        local_t2p_l149_a3697c3e83_155 = value_155
        value_157 = local_t2p_l148_6d4368a803_150
        value_158 = local_t2p_l149_a3697c3e83_155
        value_159 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_157, value_158, True)
        local_t2p_l150_e87f8ce08f_159 = value_159
        value_161 = local_t2p_l150_e87f8ce08f_159
        value_162 = local_t2p_l148_6d4368a803_150
        value_163 = local_t2p_l149_a3697c3e83_155
        value_164 = local_t2p_l127_ca7e0756c7_1
        value_165 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_164, "closed", True)
        value_166 = _Cell(value_165)
        value_167 = _Vector([value_166], 1)
        local_t2p_l151_9fc4f6207a_167 = _Cell(value_167)
        value_169 = local_t2p_l151_9fc4f6207a_167
        value_170 = value_169
        value_171 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_161, value_162, value_163, value_170, True)
        value_172 = value_171
        value_173 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsSpreadInto_290131____204991c9a2(state, value_149, value_172, True)
        value_174 = local_t2p_l147_f90dc91665_147
        value_175 = value_174
        value_176 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_145, value_146, value_175, "factory", True, True)
        return value_176
        value_177 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_177
        return None
    except _Return as returned:
        return returned.value

def fn____npm_cache_packages_e149b34141797f1bdf_bcd344303f(state, local_t2p_l152_3241db987f_0, local_t2p_l153_32630c5be0_1, local_t2p_l154_d6377fcd0c_2, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_bcd344303f"
    if not _by_value:
        local_t2p_l152_3241db987f_0 = local_t2p_l152_3241db987f_0._value if not local_t2p_l152_3241db987f_0._state else local_t2p_l152_3241db987f_0.get()
        local_t2p_l153_32630c5be0_1 = local_t2p_l153_32630c5be0_1._value if not local_t2p_l153_32630c5be0_1._state else local_t2p_l153_32630c5be0_1.get()
    try:
        value_4 = local_t2p_l152_3241db987f_0
        value_5 = _Cell(value_4)
        value_6 = local_t2p_l153_32630c5be0_1
        value_7 = fn____npm_cache_packages_e149b34141797f1bdf_b8a44d3008(state, value_5, value_6, True)
        return value_7
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_dd1672f1a4 = False
def fn____npm_cache_packages_e149b34141797f1bdf_dd1672f1a4(state, local_t2p_l155_a896252f35_0, local_t2p_l156_cfe87aebb9_1, local_t2p_l157_50fb04dc1b_2, local_t2p_l158_d72a5b5a82_3, local_t2p_l159_6525af1b89_4, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_dd1672f1a4"
    if not _by_value:
        local_t2p_l156_cfe87aebb9_1 = local_t2p_l156_cfe87aebb9_1._value if not local_t2p_l156_cfe87aebb9_1._state else local_t2p_l156_cfe87aebb9_1.get()
        local_t2p_l157_50fb04dc1b_2 = local_t2p_l157_50fb04dc1b_2._value if not local_t2p_l157_50fb04dc1b_2._state else local_t2p_l157_50fb04dc1b_2.get()
        local_t2p_l158_d72a5b5a82_3 = local_t2p_l158_d72a5b5a82_3._value if not local_t2p_l158_d72a5b5a82_3._state else local_t2p_l158_d72a5b5a82_3.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_dd1672f1a4, unit_232313f05355, unit_4d89f1d7a209, unit_51fda80c043a, unit_d79bc5f7d0bd
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_dd1672f1a4:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_dd1672f1a4 = True
    try:
        value_6 = local_t2p_l157_50fb04dc1b_2
        local_t2p_l160_dba3228c45_6 = value_6
        value_8 = local_t2p_l160_dba3228c45_6
        value_9 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_10 = _storage._equal_e18b50ad06c684(value_8, value_9)
        if value_10:
            value_12 = _Vector([], 0)
            local_t2p_l161_56399994a4_12 = _Cell(value_12)
            value_14 = local_t2p_l161_56399994a4_12
            value_15 = value_14
            value_16 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArrayNew_64670____2ea65cc3ef(state, value_15, True)
            value_11 = value_16
        else:
            value_17 = local_t2p_l160_dba3228c45_6
            value_11 = value_17
        value_18 = value_11
        local_t2p_l162_8080691cd2_18 = value_18
        value_20 = local_t2p_l158_d72a5b5a82_3
        local_t2p_l163_2b47db7f96_20 = value_20
        value_22 = local_t2p_l163_2b47db7f96_20
        value_23 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_24 = _storage._equal_e18b50ad06c684(value_22, value_23)
        if value_24:
            value_26 = unit_232313f05355.fn_t2p_rt_core_ts_jsObjectNew_21134____b62172c965(state)
            local_t2p_l164_eedf7b2887_26 = value_26
            value_28 = local_t2p_l164_eedf7b2887_26
            value_29 = value_28
            value_25 = value_29
        else:
            value_30 = local_t2p_l163_2b47db7f96_20
            value_25 = value_30
        value_31 = value_25
        local_t2p_l165_e9f40e69ab_31 = value_31
        value_33 = local_t2p_l156_cfe87aebb9_1
        local_t2p_l166_17780fbaaa_33 = value_33
        value_35 = "content"
        value_36 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_35,))
        local_t2p_l167_539316a31d_36 = value_36
        value_38 = _Vector([], 0)
        local_t2p_l168_b0cb593167_38 = _Cell(value_38)
        value_40 = local_t2p_l168_b0cb593167_38
        value_41 = value_40
        value_42 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArrayNew_64670____2ea65cc3ef(state, value_41, True)
        local_t2p_l169_cfb1510321_42 = value_42
        value_44 = local_t2p_l166_17780fbaaa_33
        value_45 = local_t2p_l167_539316a31d_36
        value_46 = local_t2p_l169_cfb1510321_42
        value_47 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSetKeyMode_354490____2404afdcf5(state, value_44, value_45, value_46, True, True)
        value_48 = local_t2p_l169_cfb1510321_42
        value_49 = value_48
        value_50 = value_49
        value_51 = local_t2p_l156_cfe87aebb9_1
        local_t2p_l170_ee05324780_51 = value_51
        value_53 = "indent"
        value_54 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_53,))
        local_t2p_l171_a234491217_54 = value_54
        value_56 = 0.0
        value_57 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_56,))
        local_t2p_l172_329f1406cf_57 = value_57
        value_59 = local_t2p_l170_ee05324780_51
        value_60 = local_t2p_l171_a234491217_54
        value_61 = local_t2p_l172_329f1406cf_57
        value_62 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSetKeyMode_354490____2404afdcf5(state, value_59, value_60, value_61, True, True)
        value_63 = local_t2p_l172_329f1406cf_57
        value_64 = value_63
        value_65 = value_64
        value_66 = local_t2p_l156_cfe87aebb9_1
        local_t2p_l173_06567c6827_66 = value_66
        value_68 = "args"
        value_69 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_68,))
        local_t2p_l174_40543aba3e_69 = value_69
        value_71 = local_t2p_l162_8080691cd2_18
        local_t2p_l175_9a4619eb6b_71 = value_71
        value_73 = local_t2p_l173_06567c6827_66
        value_74 = local_t2p_l174_40543aba3e_69
        value_75 = local_t2p_l175_9a4619eb6b_71
        value_76 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSetKeyMode_354490____2404afdcf5(state, value_73, value_74, value_75, True, True)
        value_77 = local_t2p_l175_9a4619eb6b_71
        value_78 = value_77
        value_79 = value_78
        value_80 = local_t2p_l156_cfe87aebb9_1
        local_t2p_l176_e12fe5541c_80 = value_80
        value_82 = "closed"
        value_83 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_82,))
        local_t2p_l177_6943ff4e80_83 = value_83
        value_85 = local_t2p_l165_e9f40e69ab_31
        local_t2p_l178_3fae759af4_85 = value_85
        value_87 = local_t2p_l176_e12fe5541c_80
        value_88 = local_t2p_l177_6943ff4e80_83
        value_89 = local_t2p_l178_3fae759af4_85
        value_90 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSetKeyMode_354490____2404afdcf5(state, value_87, value_88, value_89, True, True)
        value_91 = local_t2p_l178_3fae759af4_85
        value_92 = value_91
        value_93 = value_92
        value_94 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_94
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_e2cec050a1 = False
def fn____npm_cache_packages_e149b34141797f1bdf_e2cec050a1(state, local_t2p_l179_3f91bb9e57_0, local_t2p_l180_1b5db7117d_1, local_t2p_l181_d33c509333_2, local_t2p_l182_cadb927072_3, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_e2cec050a1"
    if not _by_value:
        local_t2p_l179_3f91bb9e57_0 = local_t2p_l179_3f91bb9e57_0._value if not local_t2p_l179_3f91bb9e57_0._state else local_t2p_l179_3f91bb9e57_0.get()
        local_t2p_l180_1b5db7117d_1 = local_t2p_l180_1b5db7117d_1._value if not local_t2p_l180_1b5db7117d_1._state else local_t2p_l180_1b5db7117d_1.get()
        local_t2p_l181_d33c509333_2 = local_t2p_l181_d33c509333_2._value if not local_t2p_l181_d33c509333_2._state else local_t2p_l181_d33c509333_2.get()
        local_t2p_l182_cadb927072_3 = local_t2p_l182_cadb927072_3._value if not local_t2p_l182_cadb927072_3._state else local_t2p_l182_cadb927072_3.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_e2cec050a1, unit_51fda80c043a
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_e2cec050a1:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_e2cec050a1 = True
    try:
        value_5 = local_t2p_l179_3f91bb9e57_0
        value_6 = _Cell(value_5)
        value_7 = local_t2p_l180_1b5db7117d_1
        value_8 = local_t2p_l181_d33c509333_2
        value_9 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_8, 0.0, True)
        value_10 = local_t2p_l181_d33c509333_2
        value_11 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_10, 1.0, True)
        value_12 = local_t2p_l182_cadb927072_3
        value_13 = _Cell(value_12)
        value_14 = fn____npm_cache_packages_e149b34141797f1bdf_dd1672f1a4(state, value_6, value_7, value_9, value_11, value_13, True)
        return value_14
        return None
    except _Return as returned:
        return returned.value

def fn____npm_cache_packages_e149b34141797f1bdf_1f8e0d3199(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_1f8e0d3199"
    _leaf_result = None
    value_1 = state.global____npm_cache_packages_e149b34141797f1bdf_f735a0e1ca
    value_1 = value_1._value if not value_1._state else value_1.get()
    _leaf_result = value_1
    return _leaf_result

def fn____npm_cache_packages_e149b34141797f1bdf_1f766ac01c(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_1f766ac01c"
    _leaf_result = None
    value_1 = state.global____npm_cache_packages_e149b34141797f1bdf_97b281fd1b
    value_1 = value_1._value if not value_1._state else value_1.get()
    _leaf_result = value_1
    return _leaf_result

_linked_fn____npm_cache_packages_e149b34141797f1bdf_ccde176f80 = False
def fn____npm_cache_packages_e149b34141797f1bdf_ccde176f80(state) -> None:
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_ccde176f80"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_ccde176f80, unit_5f1acd6a945c, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_ccde176f80:
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_ccde176f80 = True
    try:
        value_1 = state.global____npm_cache_packages_e149b34141797f1bdf_f735a0e1ca
        value_1 = value_1._value if not value_1._state else value_1.get()
        def value_2():
            def invoke():
                return fn____npm_cache_packages_e149b34141797f1bdf_ef6b71fe3c(state)
            def clone():
                return value_2()
            return _Function(fn____npm_cache_packages_e149b34141797f1bdf_ef6b71fe3c, invoke, clone, state._function_code(fn____npm_cache_packages_e149b34141797f1bdf_ef6b71fe3c), (state, ))
        value_3 = value_2()
        def value_4():
            def invoke():
                return fn____npm_cache_packages_e149b34141797f1bdf_9219a27ccc(state)
            def clone():
                return value_4()
            return _Function(fn____npm_cache_packages_e149b34141797f1bdf_9219a27ccc, invoke, clone, state._function_code(fn____npm_cache_packages_e149b34141797f1bdf_9219a27ccc), (state, ))
        value_5 = value_4()
        value_6 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleConfigure_4875__aba4a9a57c(state, value_1, value_3, value_5, True)
        value_7 = state.global____npm_cache_packages_e149b34141797f1bdf_f735a0e1ca
        value_7 = value_7._value if not value_7._state else value_7.get()
        def value_8():
            def invoke():
                return fn____npm_cache_packages_e149b34141797f1bdf_055554ee01(state)
            def clone():
                return value_8()
            return _Function(fn____npm_cache_packages_e149b34141797f1bdf_055554ee01, invoke, clone, state._function_code(fn____npm_cache_packages_e149b34141797f1bdf_055554ee01), (state, ))
        value_9 = value_8()
        def value_10():
            def invoke():
                return fn____npm_cache_packages_e149b34141797f1bdf_1805b64449(state)
            def clone():
                return value_10()
            return _Function(fn____npm_cache_packages_e149b34141797f1bdf_1805b64449, invoke, clone, state._function_code(fn____npm_cache_packages_e149b34141797f1bdf_1805b64449), (state, ))
        value_11 = value_10()
        value_12 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleExports_e8b085077c(state, value_7, value_9, value_11, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_95055ebcbf = False
def fn____npm_cache_packages_e149b34141797f1bdf_95055ebcbf(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_95055ebcbf"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_95055ebcbf, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_95055ebcbf:
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_95055ebcbf = True
    try:
        value_1 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "Doc", True, True)
        return value_1
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_6d93b35ad1 = False
def fn____npm_cache_packages_e149b34141797f1bdf_6d93b35ad1(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_6d93b35ad1"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_6d93b35ad1, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_6d93b35ad1:
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_6d93b35ad1 = True
    try:
        value_1 = _Vector([], 0)
        local_t2p_l0_f2d30b3280_1 = _Cell(value_1)
        value_3 = local_t2p_l0_f2d30b3280_1
        value_4 = value_3
        value_5 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleNew_2069____adae88c456(state, value_4, True)
        return value_5
        return None
    except _Return as returned:
        return returned.value

def fn____npm_cache_packages_e149b34141797f1bdf_6d06a9ab6b(state) -> None:
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_6d06a9ab6b"
    try:
        value_1 = fn____npm_cache_packages_e149b34141797f1bdf_ccde176f80(state)
        return value_1
        return None
    except _Return as returned:
        return returned.value
