# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from harness._translated._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _leave, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from harness._translated import _values as _storage
_linked_fn_vendor_cordis_src_registry_ts_isApplicab_acf7889cbd = False
def fn_vendor_cordis_src_registry_ts_isApplicab_acf7889cbd(state, local_t2p_l1_135d58562b_0, local_t2p_l2_2f5406a576_1, local_t2p_l3_4724bf89c3_2, local_t2p_l4_683efe3e44_3, _by_value=False):
    "Generated function: fn_vendor_cordis_src_registry_ts_isApplicab_acf7889cbd"
    if not _by_value:
        local_t2p_l4_683efe3e44_3 = local_t2p_l4_683efe3e44_3._value if not local_t2p_l4_683efe3e44_3._state else local_t2p_l4_683efe3e44_3.get()
    global _linked_fn_vendor_cordis_src_registry_ts_isApplicab_acf7889cbd, unit_a3f5c78ce292, unit_c5fed1039dd5, unit_d79bc5f7d0bd, unit_eb829ee37b31
    if not _linked_fn_vendor_cordis_src_registry_ts_isApplicab_acf7889cbd:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        _linked_fn_vendor_cordis_src_registry_ts_isApplicab_acf7889cbd = True
    try:
        value_5 = local_t2p_l4_683efe3e44_3
        local_t2p_l5_b0cb50bf84_5 = _Cell(value_5)
        while True:
            value_7 = True
            if not value_7:
                break
            try:
                value_8 = local_t2p_l5_b0cb50bf84_5._value if not local_t2p_l5_b0cb50bf84_5._state else local_t2p_l5_b0cb50bf84_5.get()
                value_9 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_8, True)
                if value_9:
                    value_10 = local_t2p_l4_683efe3e44_3
                    value_11 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsTypeof_133334____fcc7812e26(state, value_10, True)
                    value_12 = value_11
                    value_13 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_12,))
                    value_14 = "object"
                    value_15 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_14,))
                    value_16 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_13, value_15, True)
                    value_17 = value_16
                    value_18 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_17,))
                    local_t2p_l5_b0cb50bf84_5._value = value_18
                    local_t2p_l5_b0cb50bf84_5._state = 0
                else:
                    raise _Break()
                value_19 = local_t2p_l5_b0cb50bf84_5._value if not local_t2p_l5_b0cb50bf84_5._state else local_t2p_l5_b0cb50bf84_5.get()
                value_20 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_19, True)
                if value_20:
                    value_21 = local_t2p_l4_683efe3e44_3
                    value_22 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_21, "apply", True)
                    value_23 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsTypeof_133334____fcc7812e26(state, value_22, True)
                    value_24 = value_23
                    value_25 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_24,))
                    value_26 = "function"
                    value_27 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_26,))
                    value_28 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_25, value_27, True)
                    value_29 = value_28
                    value_30 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_29,))
                    local_t2p_l5_b0cb50bf84_5._value = value_30
                    local_t2p_l5_b0cb50bf84_5._state = 0
                else:
                    raise _Break()
                raise _Break()
            except _Continue:
                pass
            except _Break:
                break
            try:
                pass
            except _Continue:
                continue
            except _Break:
                break
        value_31 = local_t2p_l5_b0cb50bf84_5._value if not local_t2p_l5_b0cb50bf84_5._state else local_t2p_l5_b0cb50bf84_5.get()
        value_32 = value_31
        return value_32
        value_33 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_33
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_cordis_src_registry_ts_Inject_141_2ff3e7c425 = False
def fn_vendor_cordis_src_registry_ts_Inject_141_2ff3e7c425(state, local_t2p_l6_67104717c4_0, local_t2p_l7_cf2c831fd4_1, local_t2p_l8_73d7c64049_2, local_t2p_l9_48b1474cb7_3, local_t2p_l10_bfb1783f2d_4, _by_value=False):
    "Generated function: fn_vendor_cordis_src_registry_ts_Inject_141_2ff3e7c425"
    if not _by_value:
        local_t2p_l9_48b1474cb7_3 = local_t2p_l9_48b1474cb7_3._value if not local_t2p_l9_48b1474cb7_3._state else local_t2p_l9_48b1474cb7_3.get()
        local_t2p_l10_bfb1783f2d_4 = local_t2p_l10_bfb1783f2d_4._value if not local_t2p_l10_bfb1783f2d_4._state else local_t2p_l10_bfb1783f2d_4.get()
    global _linked_fn_vendor_cordis_src_registry_ts_Inject_141_2ff3e7c425, unit_ac2a4879f67a, unit_d79bc5f7d0bd
    if not _linked_fn_vendor_cordis_src_registry_ts_Inject_141_2ff3e7c425:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_vendor_cordis_src_registry_ts_Inject_141_2ff3e7c425 = True
    try:
        value_6 = local_t2p_l9_48b1474cb7_3
        value_7 = _Cell(value_6)
        value_8 = local_t2p_l10_bfb1783f2d_4
        value_9 = _Cell(value_8)
        def value_10(capture0, capture1):
            def invoke(argument2, argument3, argument4, argument5):
                return fn_vendor_cordis_src_registry_ts_t2p_call_1_be713d491d(state, capture0, capture1, _Cell(argument2), _Cell(argument3), _Cell(argument4), _Cell(argument5))
            def clone():
                value_11 = capture0._value if not capture0._state else capture0.get()
                value_12 = _storage._copy_e18b50ad06c684(value_11, True)
                value_13 = _Cell(value_12)
                value_14 = capture1._value if not capture1._state else capture1.get()
                value_15 = _storage._copy_e18b50ad06c684(value_14, True)
                value_16 = _Cell(value_15)
                return value_10(value_13, value_16)
            return _Function(fn_vendor_cordis_src_registry_ts_t2p_call_1_be713d491d, invoke, clone, state._function_code(fn_vendor_cordis_src_registry_ts_t2p_call_1_be713d491d), (state, capture0, capture1,))
        value_17 = value_10(value_7, value_9)
        value_18 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, "", 2.0, "", True, True, value_17, True)
        return value_18
        value_19 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_19
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_cordis_src_registry_ts_t2p_module_46ca8a3c8f = False
def fn_vendor_cordis_src_registry_ts_t2p_module_46ca8a3c8f(state) -> None:
    "Generated function: fn_vendor_cordis_src_registry_ts_t2p_module_46ca8a3c8f"
    global _linked_fn_vendor_cordis_src_registry_ts_t2p_module_46ca8a3c8f, unit_4d89f1d7a209, unit_51fda80c043a, unit_73e301235121, unit_978244ecfe9e, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_ac73ed8aef22, unit_d79bc5f7d0bd, unit_fa6768f26563
    if not _linked_fn_vendor_cordis_src_registry_ts_t2p_module_46ca8a3c8f:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_vendor_cordis_src_registry_ts_t2p_module_46ca8a3c8f = True
    try:
        def value_1():
            def invoke(argument0, argument1, argument2, argument3):
                return fn_vendor_cordis_src_registry_ts_t2p_call_v_ff954cc6e4(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
            def clone():
                return value_1()
            return _Function(fn_vendor_cordis_src_registry_ts_t2p_call_v_ff954cc6e4, invoke, clone, state._function_code(fn_vendor_cordis_src_registry_ts_t2p_call_v_ff954cc6e4), (state, ))
        value_2 = value_1()
        value_3 = unit_73e301235121.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_4417b5a705(state, "vendor_cordis_src_registry_ts:1411", "Inject", 2.0, "", True, True, value_2, True)
        local_t2p_l11_3de17e38ad_3 = value_3
        value_5 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "resolve", True, True)
        local_t2p_l12_ce5cecb714_5 = value_5
        value_7 = local_t2p_l12_ce5cecb714_5
        value_8 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_9 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_7, value_8, True)
        value_10 = local_t2p_l12_ce5cecb714_5
        value_11 = local_t2p_l12_ce5cecb714_5
        value_12 = _Cell(value_11)
        def value_13(capture0):
            def invoke(argument1, argument2, argument3, argument4):
                return fn_vendor_cordis_src_registry_ts_t2p_call_2_e9ebbb2670(state, capture0, _Cell(argument1), _Cell(argument2), _Cell(argument3), _Cell(argument4))
            def clone():
                value_14 = capture0._value if not capture0._state else capture0.get()
                value_15 = _Cell(value_14)
                return value_13(value_15)
            return _Function(fn_vendor_cordis_src_registry_ts_t2p_call_2_e9ebbb2670, invoke, clone, state._function_code(fn_vendor_cordis_src_registry_ts_t2p_call_2_e9ebbb2670), (state, capture0,))
        value_16 = value_13(value_12)
        value_17 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, "resolve", 1.0, "", True, True, value_16, True)
        value_18 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_10, value_17, True)
        value_19 = local_t2p_l11_3de17e38ad_3
        value_20 = local_t2p_l12_ce5cecb714_5
        value_21 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_20, True)
        value_22 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsSet_44749____416c63e2ff(state, value_19, "resolve", value_21, True)
        value_23 = local_t2p_l11_3de17e38ad_3
        value_24 = value_23
        local_t2p_l13_7c5e0b83ce_24 = value_24
        value_26 = state.global_vendor_cordis_src_registry_ts_RegistrySe_38665c8c82
        value_26 = value_26._value if not value_26._state else value_26.get()
        value_27 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "RegistryService", False, True)
        local_t2p_l14_1e0578a88a_27 = value_27
        value_29 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        local_t2p_l15_c11a0aeb31_29 = value_29
        value_31 = local_t2p_l14_1e0578a88a_27
        value_32 = _Cell(value_31)
        def value_33(capture0):
            def invoke(argument1, argument2, argument3):
                return fn_vendor_cordis_src_registry_ts_t2p_constr_cdf6b5bc00(state, capture0, _Cell(argument1), _Cell(argument2), _Cell(argument3))
            def clone():
                value_34 = capture0._value if not capture0._state else capture0.get()
                value_35 = _Cell(value_34)
                return value_33(value_35)
            return _Function(fn_vendor_cordis_src_registry_ts_t2p_constr_cdf6b5bc00, invoke, clone, state._function_code(fn_vendor_cordis_src_registry_ts_t2p_constr_cdf6b5bc00), (state, capture0,))
        value_36 = value_33(value_32)
        value_37 = local_t2p_l15_c11a0aeb31_29
        value_38 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSourceClassNew_85784____a248521bcf(state, "RegistryService", value_36, value_37, True)
        local_t2p_l16_0ee134e0ea_38 = value_38
        value_40 = local_t2p_l16_0ee134e0ea_38
        value_41 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_40, "prototype", True)
        local_t2p_l17_abcbcd630c_41 = value_41
        value_43 = local_t2p_l17_abcbcd630c_41
        value_44 = local_t2p_l14_1e0578a88a_27
        value_45 = _Cell(value_44)
        def value_46(capture0):
            def invoke(argument1, argument2):
                return fn_vendor_cordis_src_registry_ts_t2p_call_8_a6b4184f0f(state, capture0, _Cell(argument1), _Cell(argument2))
            def clone():
                value_47 = capture0._value if not capture0._state else capture0.get()
                value_48 = _Cell(value_47)
                return value_46(value_48)
            return _Function(fn_vendor_cordis_src_registry_ts_t2p_call_8_a6b4184f0f, invoke, clone, state._function_code(fn_vendor_cordis_src_registry_ts_t2p_call_8_a6b4184f0f), (state, capture0,))
        value_49 = value_46(value_45)
        value_50 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFunctionNew_68592____12882e8dfb(state, "", value_49, True)
        value_51 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_52 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsDefineAccessor_37359____c568f5ba71(state, value_43, "counter", value_50, value_51, False, True)
        value_53 = local_t2p_l17_abcbcd630c_41
        value_54 = local_t2p_l14_1e0578a88a_27
        value_55 = _Cell(value_54)
        def value_56(capture0):
            def invoke(argument1, argument2):
                return fn_vendor_cordis_src_registry_ts_t2p_call_8_3e14f779b3(state, capture0, _Cell(argument1), _Cell(argument2))
            def clone():
                value_57 = capture0._value if not capture0._state else capture0.get()
                value_58 = _Cell(value_57)
                return value_56(value_58)
            return _Function(fn_vendor_cordis_src_registry_ts_t2p_call_8_3e14f779b3, invoke, clone, state._function_code(fn_vendor_cordis_src_registry_ts_t2p_call_8_3e14f779b3), (state, capture0,))
        value_59 = value_56(value_55)
        value_60 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFunctionNew_68592____12882e8dfb(state, "", value_59, True)
        value_61 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_62 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsDefineAccessor_37359____c568f5ba71(state, value_53, "size", value_60, value_61, False, True)
        value_63 = local_t2p_l17_abcbcd630c_41
        value_64 = local_t2p_l14_1e0578a88a_27
        value_65 = _Cell(value_64)
        def value_66(capture0):
            def invoke(argument1, argument2):
                return fn_vendor_cordis_src_registry_ts_t2p_call_8_f5942ecc88(state, capture0, _Cell(argument1), _Cell(argument2))
            def clone():
                value_67 = capture0._value if not capture0._state else capture0.get()
                value_68 = _Cell(value_67)
                return value_66(value_68)
            return _Function(fn_vendor_cordis_src_registry_ts_t2p_call_8_f5942ecc88, invoke, clone, state._function_code(fn_vendor_cordis_src_registry_ts_t2p_call_8_f5942ecc88), (state, capture0,))
        value_69 = value_66(value_65)
        value_70 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsSourceFunction_68971____069bac88eb(state, "resolve", 1.0, value_69, True)
        value_71 = unit_73e301235121.fn_t2p_rt_core_ts_jsDefineMethod_37115____236b276657(state, value_63, "resolve", value_70, True)
        value_72 = local_t2p_l17_abcbcd630c_41
        value_73 = local_t2p_l14_1e0578a88a_27
        value_74 = _Cell(value_73)
        def value_75(capture0):
            def invoke(argument1, argument2):
                return fn_vendor_cordis_src_registry_ts_t2p_call_8_5cb51755f4(state, capture0, _Cell(argument1), _Cell(argument2))
            def clone():
                value_76 = capture0._value if not capture0._state else capture0.get()
                value_77 = _Cell(value_76)
                return value_75(value_77)
            return _Function(fn_vendor_cordis_src_registry_ts_t2p_call_8_5cb51755f4, invoke, clone, state._function_code(fn_vendor_cordis_src_registry_ts_t2p_call_8_5cb51755f4), (state, capture0,))
        value_78 = value_75(value_74)
        value_79 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsSourceFunction_68971____069bac88eb(state, "get", 1.0, value_78, True)
        value_80 = unit_73e301235121.fn_t2p_rt_core_ts_jsDefineMethod_37115____236b276657(state, value_72, "get", value_79, True)
        value_81 = local_t2p_l17_abcbcd630c_41
        value_82 = local_t2p_l14_1e0578a88a_27
        value_83 = _Cell(value_82)
        def value_84(capture0):
            def invoke(argument1, argument2):
                return fn_vendor_cordis_src_registry_ts_t2p_call_9_6a7da09dbf(state, capture0, _Cell(argument1), _Cell(argument2))
            def clone():
                value_85 = capture0._value if not capture0._state else capture0.get()
                value_86 = _Cell(value_85)
                return value_84(value_86)
            return _Function(fn_vendor_cordis_src_registry_ts_t2p_call_9_6a7da09dbf, invoke, clone, state._function_code(fn_vendor_cordis_src_registry_ts_t2p_call_9_6a7da09dbf), (state, capture0,))
        value_87 = value_84(value_83)
        value_88 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsSourceFunction_68971____069bac88eb(state, "has", 1.0, value_87, True)
        value_89 = unit_73e301235121.fn_t2p_rt_core_ts_jsDefineMethod_37115____236b276657(state, value_81, "has", value_88, True)
        value_90 = local_t2p_l17_abcbcd630c_41
        value_91 = local_t2p_l14_1e0578a88a_27
        value_92 = _Cell(value_91)
        def value_93(capture0):
            def invoke(argument1, argument2):
                return fn_vendor_cordis_src_registry_ts_t2p_call_9_c22e5eac9a(state, capture0, _Cell(argument1), _Cell(argument2))
            def clone():
                value_94 = capture0._value if not capture0._state else capture0.get()
                value_95 = _Cell(value_94)
                return value_93(value_95)
            return _Function(fn_vendor_cordis_src_registry_ts_t2p_call_9_c22e5eac9a, invoke, clone, state._function_code(fn_vendor_cordis_src_registry_ts_t2p_call_9_c22e5eac9a), (state, capture0,))
        value_96 = value_93(value_92)
        value_97 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsSourceFunction_68971____069bac88eb(state, "delete", 1.0, value_96, True)
        value_98 = unit_73e301235121.fn_t2p_rt_core_ts_jsDefineMethod_37115____236b276657(state, value_90, "delete", value_97, True)
        value_99 = local_t2p_l17_abcbcd630c_41
        value_100 = local_t2p_l14_1e0578a88a_27
        value_101 = _Cell(value_100)
        def value_102(capture0):
            def invoke(argument1, argument2):
                return fn_vendor_cordis_src_registry_ts_t2p_call_9_3fdc5b6532(state, capture0, _Cell(argument1), _Cell(argument2))
            def clone():
                value_103 = capture0._value if not capture0._state else capture0.get()
                value_104 = _Cell(value_103)
                return value_102(value_104)
            return _Function(fn_vendor_cordis_src_registry_ts_t2p_call_9_3fdc5b6532, invoke, clone, state._function_code(fn_vendor_cordis_src_registry_ts_t2p_call_9_3fdc5b6532), (state, capture0,))
        value_105 = value_102(value_101)
        value_106 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsSourceFunction_68971____069bac88eb(state, "keys", 0.0, value_105, True)
        value_107 = unit_73e301235121.fn_t2p_rt_core_ts_jsDefineMethod_37115____236b276657(state, value_99, "keys", value_106, True)
        value_108 = local_t2p_l17_abcbcd630c_41
        value_109 = local_t2p_l14_1e0578a88a_27
        value_110 = _Cell(value_109)
        def value_111(capture0):
            def invoke(argument1, argument2):
                return fn_vendor_cordis_src_registry_ts_t2p_call_9_9ba4e6b2b7(state, capture0, _Cell(argument1), _Cell(argument2))
            def clone():
                value_112 = capture0._value if not capture0._state else capture0.get()
                value_113 = _Cell(value_112)
                return value_111(value_113)
            return _Function(fn_vendor_cordis_src_registry_ts_t2p_call_9_9ba4e6b2b7, invoke, clone, state._function_code(fn_vendor_cordis_src_registry_ts_t2p_call_9_9ba4e6b2b7), (state, capture0,))
        value_114 = value_111(value_110)
        value_115 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsSourceFunction_68971____069bac88eb(state, "values", 0.0, value_114, True)
        value_116 = unit_73e301235121.fn_t2p_rt_core_ts_jsDefineMethod_37115____236b276657(state, value_108, "values", value_115, True)
        value_117 = local_t2p_l17_abcbcd630c_41
        value_118 = local_t2p_l14_1e0578a88a_27
        value_119 = _Cell(value_118)
        def value_120(capture0):
            def invoke(argument1, argument2):
                return fn_vendor_cordis_src_registry_ts_t2p_call_1_37d2cbf12d(state, capture0, _Cell(argument1), _Cell(argument2))
            def clone():
                value_121 = capture0._value if not capture0._state else capture0.get()
                value_122 = _Cell(value_121)
                return value_120(value_122)
            return _Function(fn_vendor_cordis_src_registry_ts_t2p_call_1_37d2cbf12d, invoke, clone, state._function_code(fn_vendor_cordis_src_registry_ts_t2p_call_1_37d2cbf12d), (state, capture0,))
        value_123 = value_120(value_119)
        value_124 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsSourceFunction_68971____069bac88eb(state, "entries", 0.0, value_123, True)
        value_125 = unit_73e301235121.fn_t2p_rt_core_ts_jsDefineMethod_37115____236b276657(state, value_117, "entries", value_124, True)
        value_126 = local_t2p_l17_abcbcd630c_41
        value_127 = local_t2p_l14_1e0578a88a_27
        value_128 = _Cell(value_127)
        def value_129(capture0):
            def invoke(argument1, argument2):
                return fn_vendor_cordis_src_registry_ts_t2p_call_1_b67985feaa(state, capture0, _Cell(argument1), _Cell(argument2))
            def clone():
                value_130 = capture0._value if not capture0._state else capture0.get()
                value_131 = _Cell(value_130)
                return value_129(value_131)
            return _Function(fn_vendor_cordis_src_registry_ts_t2p_call_1_b67985feaa, invoke, clone, state._function_code(fn_vendor_cordis_src_registry_ts_t2p_call_1_b67985feaa), (state, capture0,))
        value_132 = value_129(value_128)
        value_133 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsSourceFunction_68971____069bac88eb(state, "forEach", 1.0, value_132, True)
        value_134 = unit_73e301235121.fn_t2p_rt_core_ts_jsDefineMethod_37115____236b276657(state, value_126, "forEach", value_133, True)
        value_135 = local_t2p_l17_abcbcd630c_41
        value_136 = local_t2p_l14_1e0578a88a_27
        value_137 = _Cell(value_136)
        def value_138(capture0):
            def invoke(argument1, argument2):
                return fn_vendor_cordis_src_registry_ts_t2p_call_1_5208fcd884(state, capture0, _Cell(argument1), _Cell(argument2))
            def clone():
                value_139 = capture0._value if not capture0._state else capture0.get()
                value_140 = _Cell(value_139)
                return value_138(value_140)
            return _Function(fn_vendor_cordis_src_registry_ts_t2p_call_1_5208fcd884, invoke, clone, state._function_code(fn_vendor_cordis_src_registry_ts_t2p_call_1_5208fcd884), (state, capture0,))
        value_141 = value_138(value_137)
        value_142 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsSourceFunction_68971____069bac88eb(state, "inject", 2.0, value_141, True)
        value_143 = unit_73e301235121.fn_t2p_rt_core_ts_jsDefineMethod_37115____236b276657(state, value_135, "inject", value_142, True)
        value_144 = local_t2p_l17_abcbcd630c_41
        value_145 = local_t2p_l14_1e0578a88a_27
        value_146 = _Cell(value_145)
        def value_147(capture0):
            def invoke(argument1, argument2):
                return fn_vendor_cordis_src_registry_ts_t2p_call_1_a0bcf57fe4(state, capture0, _Cell(argument1), _Cell(argument2))
            def clone():
                value_148 = capture0._value if not capture0._state else capture0.get()
                value_149 = _Cell(value_148)
                return value_147(value_149)
            return _Function(fn_vendor_cordis_src_registry_ts_t2p_call_1_a0bcf57fe4, invoke, clone, state._function_code(fn_vendor_cordis_src_registry_ts_t2p_call_1_a0bcf57fe4), (state, capture0,))
        value_150 = value_147(value_146)
        value_151 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsSourceFunction_68971____069bac88eb(state, "use", 2.0, value_150, True)
        value_152 = unit_73e301235121.fn_t2p_rt_core_ts_jsDefineMethod_37115____236b276657(state, value_144, "use", value_151, True)
        value_153 = local_t2p_l17_abcbcd630c_41
        value_154 = local_t2p_l14_1e0578a88a_27
        value_155 = _Cell(value_154)
        def value_156(capture0):
            def invoke(argument1, argument2):
                return fn_vendor_cordis_src_registry_ts_t2p_call_1_43b9f72f23(state, capture0, _Cell(argument1), _Cell(argument2))
            def clone():
                value_157 = capture0._value if not capture0._state else capture0.get()
                value_158 = _Cell(value_157)
                return value_156(value_158)
            return _Function(fn_vendor_cordis_src_registry_ts_t2p_call_1_43b9f72f23, invoke, clone, state._function_code(fn_vendor_cordis_src_registry_ts_t2p_call_1_43b9f72f23), (state, capture0,))
        value_159 = value_156(value_155)
        value_160 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsSourceFunction_68971____069bac88eb(state, "plugin", 2.0, value_159, True)
        value_161 = unit_73e301235121.fn_t2p_rt_core_ts_jsDefineMethod_37115____236b276657(state, value_153, "plugin", value_160, True)
        value_162 = local_t2p_l14_1e0578a88a_27
        value_163 = local_t2p_l16_0ee134e0ea_38
        value_164 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_162, value_163, True)
        value_165 = local_t2p_l16_0ee134e0ea_38
        value_166 = value_165
        value_167 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_26, value_166, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_cordis_src_registry_ts_t2p_module_776dcce4f0 = False
def fn_vendor_cordis_src_registry_ts_t2p_module_776dcce4f0(state):
    "Generated function: fn_vendor_cordis_src_registry_ts_t2p_module_776dcce4f0"
    global _linked_fn_vendor_cordis_src_registry_ts_t2p_module_776dcce4f0, unit_5b13a77dc822, unit_5eff9a3dc39c, unit_adc6ddd27694
    if not _linked_fn_vendor_cordis_src_registry_ts_t2p_module_776dcce4f0:
        from harness._translated.units.vendor.cordis.src import utils_462e68b147 as unit_5b13a77dc822
        from harness._translated.units.vendor.cosmokit.src import index_58ce598c87 as unit_5eff9a3dc39c
        from harness._translated.units.vendor.cordis.src import fiber_fb95c41cd4 as unit_adc6ddd27694
        _linked_fn_vendor_cordis_src_registry_ts_t2p_module_776dcce4f0 = True
    try:
        value_1 = state.global_vendor_cosmokit_src_index_ts_t2p_module__15ef790459
        value_1 = value_1._value if not value_1._state else value_1.get()
        value_2 = _Cell(value_1)
        value_3 = state.global_vendor_cordis_src_fiber_ts_t2p_module_re_f7771feba9
        value_3 = value_3._value if not value_3._state else value_3.get()
        value_4 = _Cell(value_3)
        value_5 = state.global_vendor_cordis_src_utils_ts_t2p_module_re_41c0cdd69f
        value_5 = value_5._value if not value_5._state else value_5.get()
        value_6 = _Cell(value_5)
        value_7 = _Vector([value_2, value_4, value_6], 3)
        local_t2p_l18_8601e4b9fd_7 = _Cell(value_7)
        value_9 = local_t2p_l18_8601e4b9fd_7
        return value_9
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_cordis_src_registry_ts_t2p_module_bb92bc4e24 = False
def fn_vendor_cordis_src_registry_ts_t2p_module_bb92bc4e24(state) -> None:
    "Generated function: fn_vendor_cordis_src_registry_ts_t2p_module_bb92bc4e24"
    global _linked_fn_vendor_cordis_src_registry_ts_t2p_module_bb92bc4e24, unit_5f1acd6a945c, unit_fa6768f26563
    if not _linked_fn_vendor_cordis_src_registry_ts_t2p_module_bb92bc4e24:
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_vendor_cordis_src_registry_ts_t2p_module_bb92bc4e24 = True
    try:
        value_1 = state.global_vendor_cordis_src_registry_ts_t2p_module_8ac6f7519d
        value_1 = value_1._value if not value_1._state else value_1.get()
        value_2 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleSetEntry_2655___ad1e06fb20(state, value_1, True)
        value_3 = state.global_vendor_cordis_src_registry_ts_t2p_module_8ac6f7519d
        value_3 = value_3._value if not value_3._state else value_3.get()
        value_4 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleLink_10_6092b55bac(state, value_3, True)
        value_5 = state.global_vendor_cordis_src_registry_ts_t2p_module_8ac6f7519d
        value_5 = value_5._value if not value_5._state else value_5.get()
        value_6 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleStart_14678____e20f16cd43(state, value_5, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_cordis_src_registry_ts_t2p_module_663b803873 = False
def fn_vendor_cordis_src_registry_ts_t2p_module_663b803873(state):
    "Generated function: fn_vendor_cordis_src_registry_ts_t2p_module_663b803873"
    global _linked_fn_vendor_cordis_src_registry_ts_t2p_module_663b803873, unit_5f1acd6a945c
    if not _linked_fn_vendor_cordis_src_registry_ts_t2p_module_663b803873:
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        _linked_fn_vendor_cordis_src_registry_ts_t2p_module_663b803873 = True
    try:
        value_1 = state.global_vendor_cordis_src_registry_ts_t2p_module_8ac6f7519d
        value_1 = value_1._value if not value_1._state else value_1.get()
        def value_2():
            def invoke():
                return fn_vendor_cordis_src_registry_ts_t2p_export_ad8c6e7cf7(state)
            def clone():
                return value_2()
            return _Function(fn_vendor_cordis_src_registry_ts_t2p_export_ad8c6e7cf7, invoke, clone, state._function_code(fn_vendor_cordis_src_registry_ts_t2p_export_ad8c6e7cf7), (state, ))
        value_3 = value_2()
        value_4 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleValueEx_3cda2e1f20(state, "Inject", value_1, "Inject_1411", value_3, True)
        value_5 = _Cell(value_4)
        value_6 = state.global_vendor_cordis_src_registry_ts_t2p_module_8ac6f7519d
        value_6 = value_6._value if not value_6._state else value_6.get()
        def value_7():
            def invoke():
                return fn_vendor_cordis_src_registry_ts_t2p_export_d87fd05d45(state)
            def clone():
                return value_7()
            return _Function(fn_vendor_cordis_src_registry_ts_t2p_export_d87fd05d45, invoke, clone, state._function_code(fn_vendor_cordis_src_registry_ts_t2p_export_d87fd05d45), (state, ))
        value_8 = value_7()
        value_9 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleCellExp_ec621e7623(state, "RegistryService", value_6, "RegistryService_7834", value_8, True)
        value_10 = _Cell(value_9)
        value_11 = _Vector([value_5, value_10], 2)
        local_t2p_l19_4c1a73dcb3_11 = _Cell(value_11)
        value_13 = local_t2p_l19_4c1a73dcb3_11
        return value_13
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_cordis_src_registry_ts_t2p_module_955e5ff217 = False
def fn_vendor_cordis_src_registry_ts_t2p_module_955e5ff217(state):
    "Generated function: fn_vendor_cordis_src_registry_ts_t2p_module_955e5ff217"
    global _linked_fn_vendor_cordis_src_registry_ts_t2p_module_955e5ff217, unit_5f1acd6a945c
    if not _linked_fn_vendor_cordis_src_registry_ts_t2p_module_955e5ff217:
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        _linked_fn_vendor_cordis_src_registry_ts_t2p_module_955e5ff217 = True
    try:
        def value_1():
            def invoke():
                return fn_vendor_cordis_src_registry_ts_t2p_module_a9525921b2(state)
            def clone():
                return value_1()
            return _Function(fn_vendor_cordis_src_registry_ts_t2p_module_a9525921b2, invoke, clone, state._function_code(fn_vendor_cordis_src_registry_ts_t2p_module_a9525921b2), (state, ))
        value_2 = value_1()
        value_3 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleImportB_f4146a38f0(state, "defineProperty", "@deepseek-ai/cosmokit", value_2, True)
        value_4 = _Cell(value_3)
        def value_5():
            def invoke():
                return fn_vendor_cordis_src_registry_ts_t2p_module_c2b3382940(state)
            def clone():
                return value_5()
            return _Function(fn_vendor_cordis_src_registry_ts_t2p_module_c2b3382940, invoke, clone, state._function_code(fn_vendor_cordis_src_registry_ts_t2p_module_c2b3382940), (state, ))
        value_6 = value_5()
        value_7 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleImportB_f4146a38f0(state, "Fiber", "./fiber.ts", value_6, True)
        value_8 = _Cell(value_7)
        def value_9():
            def invoke():
                return fn_vendor_cordis_src_registry_ts_t2p_module_76be69e6b2(state)
            def clone():
                return value_9()
            return _Function(fn_vendor_cordis_src_registry_ts_t2p_module_76be69e6b2, invoke, clone, state._function_code(fn_vendor_cordis_src_registry_ts_t2p_module_76be69e6b2), (state, ))
        value_10 = value_9()
        value_11 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleImportB_f4146a38f0(state, "buildOuterStack", "./utils.ts", value_10, True)
        value_12 = _Cell(value_11)
        def value_13():
            def invoke():
                return fn_vendor_cordis_src_registry_ts_t2p_module_76be69e6b2(state)
            def clone():
                return value_13()
            return _Function(fn_vendor_cordis_src_registry_ts_t2p_module_76be69e6b2, invoke, clone, state._function_code(fn_vendor_cordis_src_registry_ts_t2p_module_76be69e6b2), (state, ))
        value_14 = value_13()
        value_15 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleImportB_f4146a38f0(state, "normalizeServiceName", "./utils.ts", value_14, True)
        value_16 = _Cell(value_15)
        def value_17():
            def invoke():
                return fn_vendor_cordis_src_registry_ts_t2p_module_76be69e6b2(state)
            def clone():
                return value_17()
            return _Function(fn_vendor_cordis_src_registry_ts_t2p_module_76be69e6b2, invoke, clone, state._function_code(fn_vendor_cordis_src_registry_ts_t2p_module_76be69e6b2), (state, ))
        value_18 = value_17()
        value_19 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleImportB_f4146a38f0(state, "symbols", "./utils.ts", value_18, True)
        value_20 = _Cell(value_19)
        def value_21():
            def invoke():
                return fn_vendor_cordis_src_registry_ts_t2p_module_76be69e6b2(state)
            def clone():
                return value_21()
            return _Function(fn_vendor_cordis_src_registry_ts_t2p_module_76be69e6b2, invoke, clone, state._function_code(fn_vendor_cordis_src_registry_ts_t2p_module_76be69e6b2), (state, ))
        value_22 = value_21()
        value_23 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleImportB_f4146a38f0(state, "withProps", "./utils.ts", value_22, True)
        value_24 = _Cell(value_23)
        value_25 = _Vector([value_4, value_8, value_12, value_16, value_20, value_24], 6)
        local_t2p_l20_414de710bd_25 = _Cell(value_25)
        value_27 = local_t2p_l20_414de710bd_25
        return value_27
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_cordis_src_registry_ts_t2p_module_a9525921b2 = False
def fn_vendor_cordis_src_registry_ts_t2p_module_a9525921b2(state):
    "Generated function: fn_vendor_cordis_src_registry_ts_t2p_module_a9525921b2"
    global _linked_fn_vendor_cordis_src_registry_ts_t2p_module_a9525921b2, unit_5eff9a3dc39c
    if not _linked_fn_vendor_cordis_src_registry_ts_t2p_module_a9525921b2:
        from harness._translated.units.vendor.cosmokit.src import index_58ce598c87 as unit_5eff9a3dc39c
        _linked_fn_vendor_cordis_src_registry_ts_t2p_module_a9525921b2 = True
    _leaf_result = None
    value_1 = state.global_vendor_cosmokit_src_index_ts_t2p_module__15ef790459
    value_1 = value_1._value if not value_1._state else value_1.get()
    _leaf_result = value_1
    return _leaf_result

_linked_fn_vendor_cordis_src_registry_ts_t2p_module_c2b3382940 = False
def fn_vendor_cordis_src_registry_ts_t2p_module_c2b3382940(state):
    "Generated function: fn_vendor_cordis_src_registry_ts_t2p_module_c2b3382940"
    global _linked_fn_vendor_cordis_src_registry_ts_t2p_module_c2b3382940, unit_adc6ddd27694
    if not _linked_fn_vendor_cordis_src_registry_ts_t2p_module_c2b3382940:
        from harness._translated.units.vendor.cordis.src import fiber_fb95c41cd4 as unit_adc6ddd27694
        _linked_fn_vendor_cordis_src_registry_ts_t2p_module_c2b3382940 = True
    _leaf_result = None
    value_1 = state.global_vendor_cordis_src_fiber_ts_t2p_module_re_f7771feba9
    value_1 = value_1._value if not value_1._state else value_1.get()
    _leaf_result = value_1
    return _leaf_result

_linked_fn_vendor_cordis_src_registry_ts_t2p_module_76be69e6b2 = False
def fn_vendor_cordis_src_registry_ts_t2p_module_76be69e6b2(state):
    "Generated function: fn_vendor_cordis_src_registry_ts_t2p_module_76be69e6b2"
    global _linked_fn_vendor_cordis_src_registry_ts_t2p_module_76be69e6b2, unit_5b13a77dc822
    if not _linked_fn_vendor_cordis_src_registry_ts_t2p_module_76be69e6b2:
        from harness._translated.units.vendor.cordis.src import utils_462e68b147 as unit_5b13a77dc822
        _linked_fn_vendor_cordis_src_registry_ts_t2p_module_76be69e6b2 = True
    _leaf_result = None
    value_1 = state.global_vendor_cordis_src_utils_ts_t2p_module_re_41c0cdd69f
    value_1 = value_1._value if not value_1._state else value_1.get()
    _leaf_result = value_1
    return _leaf_result

_linked_fn_vendor_cordis_src_registry_ts_t2p_fn_228_c8fa56b41e = False
def fn_vendor_cordis_src_registry_ts_t2p_fn_228_c8fa56b41e(state, local_t2p_l21_5df930dc86_0, local_t2p_l22_ac72df1520_1, local_t2p_l23_70c7383ef8_2, local_t2p_l24_80c640f929_3, local_t2p_l25_e68f9c066f_4, local_t2p_l26_3953cfda15_5, local_t2p_l27_bbe1d21ecf_6, _by_value=False):
    "Generated function: fn_vendor_cordis_src_registry_ts_t2p_fn_228_c8fa56b41e"
    if not _by_value:
        local_t2p_l21_5df930dc86_0 = local_t2p_l21_5df930dc86_0._value if not local_t2p_l21_5df930dc86_0._state else local_t2p_l21_5df930dc86_0.get()
        local_t2p_l22_ac72df1520_1 = local_t2p_l22_ac72df1520_1._value if not local_t2p_l22_ac72df1520_1._state else local_t2p_l22_ac72df1520_1.get()
        local_t2p_l23_70c7383ef8_2 = local_t2p_l23_70c7383ef8_2._value if not local_t2p_l23_70c7383ef8_2._state else local_t2p_l23_70c7383ef8_2.get()
        local_t2p_l27_bbe1d21ecf_6 = local_t2p_l27_bbe1d21ecf_6._value if not local_t2p_l27_bbe1d21ecf_6._state else local_t2p_l27_bbe1d21ecf_6.get()
    global _linked_fn_vendor_cordis_src_registry_ts_t2p_fn_228_c8fa56b41e, unit_232313f05355, unit_51fda80c043a, unit_5b13a77dc822, unit_5f1acd6a945c, unit_7b3fe7ddb961, unit_978244ecfe9e, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_d79bc5f7d0bd, unit_de618a50001c
    if not _linked_fn_vendor_cordis_src_registry_ts_t2p_fn_228_c8fa56b41e:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from harness._translated.units.vendor.cordis.src import utils_462e68b147 as unit_5b13a77dc822
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        _linked_fn_vendor_cordis_src_registry_ts_t2p_fn_228_c8fa56b41e = True
    try:
        value_8 = local_t2p_l22_ac72df1520_1
        local_t2p_l28_fa5f01525c_8 = value_8
        value_10 = local_t2p_l28_fa5f01525c_8
        value_11 = "call"
        value_12 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_11,))
        value_13 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_10, value_12, True)
        local_t2p_l29_4c5d1997b2_13 = value_13
        value_15 = local_t2p_l28_fa5f01525c_8
        value_16 = local_t2p_l29_4c5d1997b2_13
        value_17 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_15, value_16, True)
        local_t2p_l30_f4b3324412_17 = value_17
        value_19 = local_t2p_l30_f4b3324412_17
        value_20 = local_t2p_l28_fa5f01525c_8
        value_21 = local_t2p_l29_4c5d1997b2_13
        value_22 = local_t2p_l23_70c7383ef8_2
        value_23 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_22, True)
        value_24 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_23, True)
        if value_24:
            value_26 = state.global_vendor_cordis_src_utils_ts_t2p_module_re_41c0cdd69f
            value_26 = value_26._value if not value_26._state else value_26.get()
            value_27 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleReadImp_0de124bd2a(state, value_26, "withProps", "withProps", True)
            value_28 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
            value_29 = local_t2p_l21_5df930dc86_0
            value_30 = _Cell(value_29)
            value_31 = unit_232313f05355.fn_t2p_rt_core_ts_jsObjectNew_21134____b62172c965(state)
            local_t2p_l31_c45a39a612_31 = value_31
            value_33 = local_t2p_l31_c45a39a612_31
            value_34 = local_t2p_l23_70c7383ef8_2
            value_35 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_34, True)
            value_36 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsToOwnKey_126605____a31bdbe7e5(state, value_35, True)
            value_37 = local_t2p_l27_bbe1d21ecf_6
            value_38 = unit_de618a50001c.fn_t2p_rt_core_ts_jsDefineKeyValue_127885___141f6158e2(state, value_33, value_36, value_37, True)
            value_39 = local_t2p_l31_c45a39a612_31
            value_40 = value_39
            value_41 = _Cell(value_40)
            value_42 = _Vector([value_30, value_41], 2)
            local_t2p_l32_adacdc6612_42 = _Cell(value_42)
            value_44 = local_t2p_l32_adacdc6612_42
            value_45 = value_44
            value_46 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_27, value_28, value_45, "withProps", True, True)
            value_25 = value_46
        else:
            value_47 = local_t2p_l21_5df930dc86_0
            value_25 = value_47
        value_48 = _Cell(value_25)
        value_49 = _Vector([value_48], 1)
        local_t2p_l33_2273933e52_49 = _Cell(value_49)
        value_51 = local_t2p_l33_2273933e52_49
        value_52 = value_51
        value_53 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_19, value_20, value_21, value_52, True)
        value_54 = value_53
        return value_54
        value_55 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_55
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_cordis_src_registry_ts_t2p_call_2_7da67a2dfc = False
def fn_vendor_cordis_src_registry_ts_t2p_call_2_7da67a2dfc(state, local_t2p_l34_ff37ecc8ca_0, local_t2p_l35_b2aa569bbd_1, local_t2p_l36_817f2a98e4_2, local_t2p_l37_91a9f6584d_3, local_t2p_l38_1ba6fabe56_4, local_t2p_l39_f5e4bdac94_5, local_t2p_l40_8779ef86a9_6, _by_value=False):
    "Generated function: fn_vendor_cordis_src_registry_ts_t2p_call_2_7da67a2dfc"
    if not _by_value:
        local_t2p_l34_ff37ecc8ca_0 = local_t2p_l34_ff37ecc8ca_0._value if not local_t2p_l34_ff37ecc8ca_0._state else local_t2p_l34_ff37ecc8ca_0.get()
        local_t2p_l35_b2aa569bbd_1 = local_t2p_l35_b2aa569bbd_1._value if not local_t2p_l35_b2aa569bbd_1._state else local_t2p_l35_b2aa569bbd_1.get()
        local_t2p_l36_817f2a98e4_2 = local_t2p_l36_817f2a98e4_2._value if not local_t2p_l36_817f2a98e4_2._state else local_t2p_l36_817f2a98e4_2.get()
        local_t2p_l37_91a9f6584d_3 = local_t2p_l37_91a9f6584d_3._value if not local_t2p_l37_91a9f6584d_3._state else local_t2p_l37_91a9f6584d_3.get()
        local_t2p_l38_1ba6fabe56_4 = local_t2p_l38_1ba6fabe56_4._value if not local_t2p_l38_1ba6fabe56_4._state else local_t2p_l38_1ba6fabe56_4.get()
        local_t2p_l40_8779ef86a9_6 = local_t2p_l40_8779ef86a9_6._value if not local_t2p_l40_8779ef86a9_6._state else local_t2p_l40_8779ef86a9_6.get()
    global _linked_fn_vendor_cordis_src_registry_ts_t2p_call_2_7da67a2dfc, unit_51fda80c043a
    if not _linked_fn_vendor_cordis_src_registry_ts_t2p_call_2_7da67a2dfc:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        _linked_fn_vendor_cordis_src_registry_ts_t2p_call_2_7da67a2dfc = True
    try:
        value_8 = local_t2p_l34_ff37ecc8ca_0
        value_9 = local_t2p_l35_b2aa569bbd_1
        value_10 = local_t2p_l36_817f2a98e4_2
        value_11 = local_t2p_l40_8779ef86a9_6
        value_12 = _Cell(value_11)
        value_13 = local_t2p_l37_91a9f6584d_3
        value_14 = _Cell(value_13)
        value_15 = local_t2p_l38_1ba6fabe56_4
        value_16 = _Cell(value_15)
        value_17 = local_t2p_l40_8779ef86a9_6
        value_18 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_17, 0.0, True)
        value_19 = fn_vendor_cordis_src_registry_ts_t2p_fn_228_c8fa56b41e(state, value_8, value_9, value_10, value_12, value_14, value_16, value_18, True)
        return value_19
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_cordis_src_registry_ts_t2p_fn_222_fc0a0eab46 = False
def fn_vendor_cordis_src_registry_ts_t2p_fn_222_fc0a0eab46(state, local_t2p_l41_2e65edf862_0, local_t2p_l42_cf6373f4d7_1, local_t2p_l43_afdf41e8b9_2, local_t2p_l44_98e87f3811_3, local_t2p_l45_43479e4ff3_4, local_t2p_l46_1d7e83e9bb_5, local_t2p_l47_e24738c294_6, _by_value=False):
    "Generated function: fn_vendor_cordis_src_registry_ts_t2p_fn_222_fc0a0eab46"
    if not _by_value:
        local_t2p_l41_2e65edf862_0 = local_t2p_l41_2e65edf862_0._value if not local_t2p_l41_2e65edf862_0._state else local_t2p_l41_2e65edf862_0.get()
        local_t2p_l42_cf6373f4d7_1 = local_t2p_l42_cf6373f4d7_1._value if not local_t2p_l42_cf6373f4d7_1._state else local_t2p_l42_cf6373f4d7_1.get()
        local_t2p_l43_afdf41e8b9_2 = local_t2p_l43_afdf41e8b9_2._value if not local_t2p_l43_afdf41e8b9_2._state else local_t2p_l43_afdf41e8b9_2.get()
        local_t2p_l44_98e87f3811_3 = local_t2p_l44_98e87f3811_3._value if not local_t2p_l44_98e87f3811_3._state else local_t2p_l44_98e87f3811_3.get()
    global _linked_fn_vendor_cordis_src_registry_ts_t2p_fn_222_fc0a0eab46, unit_51fda80c043a, unit_7b3fe7ddb961, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_d79bc5f7d0bd
    if not _linked_fn_vendor_cordis_src_registry_ts_t2p_fn_222_fc0a0eab46:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_vendor_cordis_src_registry_ts_t2p_fn_222_fc0a0eab46 = True
    try:
        value_8 = local_t2p_l41_2e65edf862_0
        value_9 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_8, "ctx", True)
        local_t2p_l48_6e13c3f6c3_9 = value_9
        value_11 = local_t2p_l48_6e13c3f6c3_9
        value_12 = "inject"
        value_13 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_12,))
        value_14 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_11, value_13, True)
        local_t2p_l49_dfa465f779_14 = value_14
        value_16 = local_t2p_l48_6e13c3f6c3_9
        value_17 = local_t2p_l49_dfa465f779_14
        value_18 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_16, value_17, True)
        local_t2p_l50_a93244f920_18 = value_18
        value_20 = local_t2p_l50_a93244f920_18
        value_21 = local_t2p_l48_6e13c3f6c3_9
        value_22 = local_t2p_l49_dfa465f779_14
        value_23 = local_t2p_l43_afdf41e8b9_2
        value_24 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_23, True)
        value_25 = _Cell(value_24)
        value_26 = local_t2p_l41_2e65edf862_0
        value_27 = _Cell(value_26)
        value_28 = local_t2p_l42_cf6373f4d7_1
        value_29 = _Cell(value_28)
        value_30 = local_t2p_l44_98e87f3811_3
        value_31 = _Cell(value_30)
        def value_32(capture0, capture1, capture2):
            def invoke(argument3, argument4, argument5, argument6):
                return fn_vendor_cordis_src_registry_ts_t2p_call_2_7da67a2dfc(state, capture0, capture1, capture2, _Cell(argument3), _Cell(argument4), _Cell(argument5), _Cell(argument6))
            def clone():
                value_33 = capture0._value if not capture0._state else capture0.get()
                value_34 = _storage._copy_e18b50ad06c684(value_33, True)
                value_35 = _Cell(value_34)
                value_36 = capture1._value if not capture1._state else capture1.get()
                value_37 = _storage._copy_e18b50ad06c684(value_36, True)
                value_38 = _Cell(value_37)
                value_39 = capture2._value if not capture2._state else capture2.get()
                value_40 = _Cell(value_39)
                return value_32(value_35, value_38, value_40)
            return _Function(fn_vendor_cordis_src_registry_ts_t2p_call_2_7da67a2dfc, invoke, clone, state._function_code(fn_vendor_cordis_src_registry_ts_t2p_call_2_7da67a2dfc), (state, capture0, capture1, capture2,))
        value_41 = value_32(value_27, value_29, value_31)
        value_42 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, "", 1.0, "", False, True, value_41, True)
        value_43 = _Cell(value_42)
        value_44 = _Vector([value_25, value_43], 2)
        local_t2p_l51_495981ac44_44 = _Cell(value_44)
        value_46 = local_t2p_l51_495981ac44_44
        value_47 = value_46
        value_48 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_20, value_21, value_22, value_47, True)
        value_49 = value_48
        value_50 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_50
        return None
    except _Return as returned:
        return returned.value

def fn_vendor_cordis_src_registry_ts_t2p_call_2_6efa566c35(state, local_t2p_l52_4223434bf1_0, local_t2p_l53_5fc9cb59f5_1, local_t2p_l54_0591951947_2, local_t2p_l55_88de113ff7_3, local_t2p_l56_3eec12e389_4, local_t2p_l57_b6d032597d_5, local_t2p_l58_6c79e4146d_6, local_t2p_l59_1390630493_7, _by_value=False):
    "Generated function: fn_vendor_cordis_src_registry_ts_t2p_call_2_6efa566c35"
    if not _by_value:
        local_t2p_l52_4223434bf1_0 = local_t2p_l52_4223434bf1_0._value if not local_t2p_l52_4223434bf1_0._state else local_t2p_l52_4223434bf1_0.get()
        local_t2p_l53_5fc9cb59f5_1 = local_t2p_l53_5fc9cb59f5_1._value if not local_t2p_l53_5fc9cb59f5_1._state else local_t2p_l53_5fc9cb59f5_1.get()
        local_t2p_l54_0591951947_2 = local_t2p_l54_0591951947_2._value if not local_t2p_l54_0591951947_2._state else local_t2p_l54_0591951947_2.get()
        local_t2p_l55_88de113ff7_3 = local_t2p_l55_88de113ff7_3._value if not local_t2p_l55_88de113ff7_3._state else local_t2p_l55_88de113ff7_3.get()
        local_t2p_l56_3eec12e389_4 = local_t2p_l56_3eec12e389_4._value if not local_t2p_l56_3eec12e389_4._state else local_t2p_l56_3eec12e389_4.get()
        local_t2p_l57_b6d032597d_5 = local_t2p_l57_b6d032597d_5._value if not local_t2p_l57_b6d032597d_5._state else local_t2p_l57_b6d032597d_5.get()
        local_t2p_l59_1390630493_7 = local_t2p_l59_1390630493_7._value if not local_t2p_l59_1390630493_7._state else local_t2p_l59_1390630493_7.get()
    try:
        value_9 = local_t2p_l52_4223434bf1_0
        value_10 = local_t2p_l53_5fc9cb59f5_1
        value_11 = local_t2p_l54_0591951947_2
        value_12 = local_t2p_l55_88de113ff7_3
        value_13 = local_t2p_l59_1390630493_7
        value_14 = _Cell(value_13)
        value_15 = local_t2p_l56_3eec12e389_4
        value_16 = _Cell(value_15)
        value_17 = local_t2p_l57_b6d032597d_5
        value_18 = _Cell(value_17)
        value_19 = fn_vendor_cordis_src_registry_ts_t2p_fn_222_fc0a0eab46(state, value_9, value_10, value_11, value_12, value_14, value_16, value_18, True)
        return value_19
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_cordis_src_registry_ts_t2p_fn_210_ae8b4267a5 = False
def fn_vendor_cordis_src_registry_ts_t2p_fn_210_ae8b4267a5(state, local_t2p_l60_9f8a8b22eb_0, local_t2p_l61_2f58a2b6a6_1, local_t2p_l62_b3013a9588_2, local_t2p_l63_db453540ac_3, local_t2p_l64_adcd6ff785_4, local_t2p_l65_f9c133897b_5, _by_value=False):
    "Generated function: fn_vendor_cordis_src_registry_ts_t2p_fn_210_ae8b4267a5"
    if not _by_value:
        local_t2p_l60_9f8a8b22eb_0 = local_t2p_l60_9f8a8b22eb_0._value if not local_t2p_l60_9f8a8b22eb_0._state else local_t2p_l60_9f8a8b22eb_0.get()
        local_t2p_l61_2f58a2b6a6_1 = local_t2p_l61_2f58a2b6a6_1._value if not local_t2p_l61_2f58a2b6a6_1._state else local_t2p_l61_2f58a2b6a6_1.get()
        local_t2p_l65_f9c133897b_5 = local_t2p_l65_f9c133897b_5._value if not local_t2p_l65_f9c133897b_5._state else local_t2p_l65_f9c133897b_5.get()
    global _linked_fn_vendor_cordis_src_registry_ts_t2p_fn_210_ae8b4267a5, unit_3d0c4d3b503e, unit_4d89f1d7a209, unit_51fda80c043a, unit_5b13a77dc822, unit_5f1acd6a945c, unit_7b3fe7ddb961, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_d79bc5f7d0bd, unit_fa6768f26563
    if not _linked_fn_vendor_cordis_src_registry_ts_t2p_fn_210_ae8b4267a5:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from harness._translated.units.vendor.cordis.src import utils_462e68b147 as unit_5b13a77dc822
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_vendor_cordis_src_registry_ts_t2p_fn_210_ae8b4267a5 = True
    try:
        value_7 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "property", False, True)
        local_t2p_l66_5e235f308e_7 = value_7
        value_9 = local_t2p_l66_5e235f308e_7
        value_10 = local_t2p_l65_f9c133897b_5
        value_11 = state.global_vendor_cordis_src_utils_ts_t2p_module_re_41c0cdd69f
        value_11 = value_11._value if not value_11._state else value_11.get()
        value_12 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleReadImp_0de124bd2a(state, value_11, "symbols", "symbols", True)
        value_13 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_12, "tracker", True)
        value_14 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsGetKey_358758____d3e7ff3efc(state, value_10, value_13, True)
        local_t2p_l67_c324e1f797_14 = value_14
        value_16 = local_t2p_l67_c324e1f797_14
        value_17 = value_16.tag
        value_18 = value_17 == 0
        value_19 = value_18
        if not value_18:
            value_20 = local_t2p_l67_c324e1f797_14
            value_21 = value_20.tag
            value_22 = value_21 == 1
            value_19 = value_22
        if value_19:
            value_24 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
            value_23 = value_24
        else:
            value_25 = local_t2p_l67_c324e1f797_14
            value_26 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_25, "property", True)
            value_23 = value_26
        value_27 = value_23
        value_28 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_9, value_27, True)
        value_29 = local_t2p_l65_f9c133897b_5
        local_t2p_l68_7c1e8a52bd_29 = value_29
        value_31 = state.global_vendor_cordis_src_utils_ts_t2p_module_re_41c0cdd69f
        value_31 = value_31._value if not value_31._state else value_31.get()
        value_32 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleReadImp_0de124bd2a(state, value_31, "symbols", "symbols", True)
        value_33 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_32, "initHooks", True)
        local_t2p_l69_b7c6e616fa_33 = value_33
        value_35 = local_t2p_l68_7c1e8a52bd_29
        value_36 = local_t2p_l69_b7c6e616fa_33
        value_37 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsGetKey_358758____d3e7ff3efc(state, value_35, value_36, True)
        local_t2p_l70_df915044d4_37 = value_37
        value_39 = local_t2p_l70_df915044d4_37
        value_40 = value_39.tag
        value_41 = value_40 == 0
        value_42 = value_41
        if not value_41:
            value_43 = local_t2p_l70_df915044d4_37
            value_44 = value_43.tag
            value_45 = value_44 == 1
            value_42 = value_45
        if value_42:
            value_47 = _Vector([], 0)
            local_t2p_l71_410ee583b3_47 = _Cell(value_47)
            value_49 = local_t2p_l71_410ee583b3_47
            value_50 = value_49
            value_51 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArrayNew_64670____2ea65cc3ef(state, value_50, True)
            local_t2p_l72_8a8b358134_51 = value_51
            value_53 = local_t2p_l68_7c1e8a52bd_29
            value_54 = local_t2p_l69_b7c6e616fa_33
            value_55 = local_t2p_l72_8a8b358134_51
            value_56 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSetKeyMode_354490____2404afdcf5(state, value_53, value_54, value_55, True, True)
            value_57 = local_t2p_l72_8a8b358134_51
            value_58 = value_57
            value_46 = value_58
        else:
            value_59 = local_t2p_l70_df915044d4_37
            value_46 = value_59
        value_60 = value_46
        value_61 = value_60
        local_t2p_l73_0c46b7f83c_61 = value_61
        value_63 = local_t2p_l73_0c46b7f83c_61
        value_64 = "push"
        value_65 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_64,))
        value_66 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_63, value_65, True)
        local_t2p_l74_dfd2936577_66 = value_66
        value_68 = local_t2p_l73_0c46b7f83c_61
        value_69 = local_t2p_l74_dfd2936577_66
        value_70 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_68, value_69, True)
        local_t2p_l75_8904cfc5f1_70 = value_70
        value_72 = local_t2p_l75_8904cfc5f1_70
        value_73 = local_t2p_l73_0c46b7f83c_61
        value_74 = local_t2p_l74_dfd2936577_66
        value_75 = local_t2p_l65_f9c133897b_5
        value_76 = _Cell(value_75)
        value_77 = local_t2p_l60_9f8a8b22eb_0
        value_78 = _Cell(value_77)
        value_79 = local_t2p_l61_2f58a2b6a6_1
        value_80 = _Cell(value_79)
        value_81 = local_t2p_l66_5e235f308e_7
        value_82 = _Cell(value_81)
        def value_83(capture0, capture1, capture2, capture3):
            def invoke(argument4, argument5, argument6, argument7):
                return fn_vendor_cordis_src_registry_ts_t2p_call_2_6efa566c35(state, capture0, capture1, capture2, capture3, _Cell(argument4), _Cell(argument5), _Cell(argument6), _Cell(argument7))
            def clone():
                value_84 = capture0._value if not capture0._state else capture0.get()
                value_85 = _storage._copy_e18b50ad06c684(value_84, True)
                value_86 = _Cell(value_85)
                value_87 = capture1._value if not capture1._state else capture1.get()
                value_88 = _storage._copy_e18b50ad06c684(value_87, True)
                value_89 = _Cell(value_88)
                value_90 = capture2._value if not capture2._state else capture2.get()
                value_91 = _Cell(value_90)
                value_92 = capture3._value if not capture3._state else capture3.get()
                value_93 = _Cell(value_92)
                return value_83(value_86, value_89, value_91, value_93)
            return _Function(fn_vendor_cordis_src_registry_ts_t2p_call_2_6efa566c35, invoke, clone, state._function_code(fn_vendor_cordis_src_registry_ts_t2p_call_2_6efa566c35), (state, capture0, capture1, capture2, capture3,))
        value_94 = value_83(value_76, value_78, value_80, value_82)
        value_95 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, "", 0.0, "", False, True, value_94, True)
        value_96 = _Cell(value_95)
        value_97 = _Vector([value_96], 1)
        local_t2p_l76_7abea40ec6_97 = _Cell(value_97)
        value_99 = local_t2p_l76_7abea40ec6_97
        value_100 = value_99
        value_101 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_72, value_73, value_74, value_100, True)
        value_102 = value_101
        value_103 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_103
        return None
    except _Return as returned:
        return returned.value

def fn_vendor_cordis_src_registry_ts_t2p_call_2_e9e827c7ed(state, local_t2p_l77_93acd82ba8_0, local_t2p_l78_74f2c69a00_1, local_t2p_l79_e582939d8a_2, local_t2p_l80_57d75c6e32_3, local_t2p_l81_ac80d6242e_4, local_t2p_l82_620cd159b2_5, _by_value=False):
    "Generated function: fn_vendor_cordis_src_registry_ts_t2p_call_2_e9e827c7ed"
    if not _by_value:
        local_t2p_l77_93acd82ba8_0 = local_t2p_l77_93acd82ba8_0._value if not local_t2p_l77_93acd82ba8_0._state else local_t2p_l77_93acd82ba8_0.get()
        local_t2p_l78_74f2c69a00_1 = local_t2p_l78_74f2c69a00_1._value if not local_t2p_l78_74f2c69a00_1._state else local_t2p_l78_74f2c69a00_1.get()
        local_t2p_l79_e582939d8a_2 = local_t2p_l79_e582939d8a_2._value if not local_t2p_l79_e582939d8a_2._state else local_t2p_l79_e582939d8a_2.get()
        local_t2p_l80_57d75c6e32_3 = local_t2p_l80_57d75c6e32_3._value if not local_t2p_l80_57d75c6e32_3._state else local_t2p_l80_57d75c6e32_3.get()
        local_t2p_l81_ac80d6242e_4 = local_t2p_l81_ac80d6242e_4._value if not local_t2p_l81_ac80d6242e_4._state else local_t2p_l81_ac80d6242e_4.get()
        local_t2p_l82_620cd159b2_5 = local_t2p_l82_620cd159b2_5._value if not local_t2p_l82_620cd159b2_5._state else local_t2p_l82_620cd159b2_5.get()
    try:
        value_7 = local_t2p_l77_93acd82ba8_0
        value_8 = local_t2p_l78_74f2c69a00_1
        value_9 = local_t2p_l82_620cd159b2_5
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l79_e582939d8a_2
        value_12 = _Cell(value_11)
        value_13 = local_t2p_l80_57d75c6e32_3
        value_14 = _Cell(value_13)
        value_15 = local_t2p_l81_ac80d6242e_4
        value_16 = fn_vendor_cordis_src_registry_ts_t2p_fn_210_ae8b4267a5(state, value_7, value_8, value_10, value_12, value_14, value_15, True)
        return value_16
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_cordis_src_registry_ts_t2p_fn_153_1a53b60602 = False
def fn_vendor_cordis_src_registry_ts_t2p_fn_153_1a53b60602(state, local_t2p_l83_8862fa430a_0, local_t2p_l84_b80febd6a6_1, local_t2p_l85_d19e62c43f_2, local_t2p_l86_e42fdd540d_3, local_t2p_l87_b8501ed3b0_4, local_t2p_l88_53a4f681e3_5, local_t2p_l89_8ab40717a2_6, local_t2p_l90_7eadb0def4_7, _by_value=False):
    "Generated function: fn_vendor_cordis_src_registry_ts_t2p_fn_153_1a53b60602"
    if not _by_value:
        local_t2p_l83_8862fa430a_0 = local_t2p_l83_8862fa430a_0._value if not local_t2p_l83_8862fa430a_0._state else local_t2p_l83_8862fa430a_0.get()
        local_t2p_l84_b80febd6a6_1 = local_t2p_l84_b80febd6a6_1._value if not local_t2p_l84_b80febd6a6_1._state else local_t2p_l84_b80febd6a6_1.get()
        local_t2p_l89_8ab40717a2_6 = local_t2p_l89_8ab40717a2_6._value if not local_t2p_l89_8ab40717a2_6._state else local_t2p_l89_8ab40717a2_6.get()
        local_t2p_l90_7eadb0def4_7 = local_t2p_l90_7eadb0def4_7._value if not local_t2p_l90_7eadb0def4_7._state else local_t2p_l90_7eadb0def4_7.get()
    global _linked_fn_vendor_cordis_src_registry_ts_t2p_fn_153_1a53b60602, unit_232313f05355, unit_3d0c4d3b503e, unit_4d89f1d7a209, unit_51fda80c043a, unit_5b13a77dc822, unit_5eff9a3dc39c, unit_5f1acd6a945c, unit_73e301235121, unit_7b3fe7ddb961, unit_978244ecfe9e, unit_9cf40e83cb9a, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_c5fed1039dd5, unit_d79bc5f7d0bd, unit_fa6768f26563
    if not _linked_fn_vendor_cordis_src_registry_ts_t2p_fn_153_1a53b60602:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from harness._translated.units.vendor.cordis.src import utils_462e68b147 as unit_5b13a77dc822
        from harness._translated.units.vendor.cosmokit.src import index_58ce598c87 as unit_5eff9a3dc39c
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_vendor_cordis_src_registry_ts_t2p_fn_153_1a53b60602 = True
    try:
        value_9 = local_t2p_l90_7eadb0def4_7
        value_10 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_9, "kind", True)
        value_11 = "class"
        value_12 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_11,))
        value_13 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_10, value_12, True)
        value_14 = value_13
        value_15 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_14,))
        value_16 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_15, True)
        if value_16:
            value_17 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "Object", True, True)
            local_t2p_l91_73f9084c56_17 = value_17
            value_19 = local_t2p_l91_73f9084c56_17
            value_20 = "hasOwn"
            value_21 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_20,))
            value_22 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_19, value_21, True)
            local_t2p_l92_887e886a3b_22 = value_22
            value_24 = local_t2p_l91_73f9084c56_17
            value_25 = local_t2p_l92_887e886a3b_22
            value_26 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_24, value_25, True)
            local_t2p_l93_bae8f70828_26 = value_26
            value_28 = local_t2p_l93_bae8f70828_26
            value_29 = local_t2p_l91_73f9084c56_17
            value_30 = local_t2p_l92_887e886a3b_22
            value_31 = local_t2p_l89_8ab40717a2_6
            value_32 = _Cell(value_31)
            value_33 = "inject"
            value_34 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_33,))
            value_35 = _Cell(value_34)
            value_36 = _Vector([value_32, value_35], 2)
            local_t2p_l94_457d2acd90_36 = _Cell(value_36)
            value_38 = local_t2p_l94_457d2acd90_36
            value_39 = value_38
            value_40 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_28, value_29, value_30, value_39, True)
            value_41 = value_40
            value_42 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_41, True)
            value_43 = not (value_42)
            value_44 = value_43
            value_45 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_44,))
            value_46 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_45, True)
            if value_46:
                value_47 = state.global_vendor_cosmokit_src_index_ts_t2p_module__15ef790459
                value_47 = value_47._value if not value_47._state else value_47.get()
                value_48 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleReadImp_0de124bd2a(state, value_47, "defineProperty", "defineProperty", True)
                value_49 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                value_50 = local_t2p_l89_8ab40717a2_6
                value_51 = _Cell(value_50)
                value_52 = "inject"
                value_53 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_52,))
                value_54 = _Cell(value_53)
                def value_55():
                    nonlocal local_t2p_l83_8862fa430a_0, local_t2p_l84_b80febd6a6_1, local_t2p_l89_8ab40717a2_6, local_t2p_l90_7eadb0def4_7
                    value_56 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "Object", True, True)
                    local_t2p_l95_83189293b8_56 = value_56
                    value_58 = local_t2p_l95_83189293b8_56
                    value_59 = "create"
                    value_60 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_59,))
                    value_61 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_58, value_60, True)
                    local_t2p_l96_15cb31a92e_61 = value_61
                    value_63 = local_t2p_l95_83189293b8_56
                    value_64 = local_t2p_l96_15cb31a92e_61
                    value_65 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_63, value_64, True)
                    local_t2p_l97_710aa6b62f_65 = value_65
                    value_67 = local_t2p_l97_710aa6b62f_65
                    value_68 = local_t2p_l95_83189293b8_56
                    value_69 = local_t2p_l96_15cb31a92e_61
                    value_70 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "Object", True, True)
                    local_t2p_l98_fb80d8a83a_70 = value_70
                    value_72 = local_t2p_l98_fb80d8a83a_70
                    value_73 = "getPrototypeOf"
                    value_74 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_73,))
                    value_75 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_72, value_74, True)
                    local_t2p_l99_92f082e013_75 = value_75
                    value_77 = local_t2p_l98_fb80d8a83a_70
                    value_78 = local_t2p_l99_92f082e013_75
                    value_79 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_77, value_78, True)
                    local_t2p_l100_b145b592de_79 = value_79
                    value_81 = local_t2p_l100_b145b592de_79
                    value_82 = local_t2p_l98_fb80d8a83a_70
                    value_83 = local_t2p_l99_92f082e013_75
                    value_84 = local_t2p_l89_8ab40717a2_6
                    value_85 = _Cell(value_84)
                    value_86 = _Vector([value_85], 1)
                    local_t2p_l101_11840e347f_86 = _Cell(value_86)
                    value_88 = local_t2p_l101_11840e347f_86
                    value_89 = value_88
                    value_90 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_81, value_82, value_83, value_89, True)
                    value_91 = value_90
                    value_92 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_91, "inject", True)
                    local_t2p_l102_cfdbf1cea5_92 = value_92
                    value_94 = local_t2p_l102_cfdbf1cea5_92
                    value_95 = value_94.tag
                    value_96 = value_95 == 0
                    value_97 = value_96
                    if not value_96:
                        value_98 = local_t2p_l102_cfdbf1cea5_92
                        value_99 = value_98.tag
                        value_100 = value_99 == 1
                        value_97 = value_100
                    if value_97:
                        value_102 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_1
                        value_101 = value_102
                    else:
                        value_103 = local_t2p_l102_cfdbf1cea5_92
                        value_101 = value_103
                    value_104 = value_101
                    value_105 = _Cell(value_104)
                    value_106 = _Vector([value_105], 1)
                    local_t2p_l103_c6600a5705_106 = _Cell(value_106)
                    value_108 = local_t2p_l103_c6600a5705_106
                    value_109 = value_108
                    value_110 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_67, value_68, value_69, value_109, True)
                    value_111 = value_110
                    return value_111
                value_112 = value_55()
                value_113 = _Cell(value_112)
                value_114 = _Vector([value_51, value_54, value_113], 3)
                local_t2p_l104_7e36effbcb_114 = _Cell(value_114)
                value_116 = local_t2p_l104_7e36effbcb_114
                value_117 = value_116
                value_118 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_48, value_49, value_117, "defineProperty", True, True)
                value_119 = state.global_vendor_cosmokit_src_index_ts_t2p_module__15ef790459
                value_119 = value_119._value if not value_119._state else value_119.get()
                value_120 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleReadImp_0de124bd2a(state, value_119, "defineProperty", "defineProperty", True)
                value_121 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                value_122 = local_t2p_l89_8ab40717a2_6
                value_123 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_122, "inject", True)
                value_124 = _Cell(value_123)
                value_125 = state.global_vendor_cordis_src_utils_ts_t2p_module_re_41c0cdd69f
                value_125 = value_125._value if not value_125._state else value_125.get()
                value_126 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleReadImp_0de124bd2a(state, value_125, "symbols", "symbols", True)
                value_127 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_126, "checkProto", True)
                value_128 = _Cell(value_127)
                value_129 = True
                value_130 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_129,))
                value_131 = _Cell(value_130)
                value_132 = _Vector([value_124, value_128, value_131], 3)
                local_t2p_l105_94afa48e74_132 = _Cell(value_132)
                value_134 = local_t2p_l105_94afa48e74_132
                value_135 = value_134
                value_136 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_120, value_121, value_135, "defineProperty", True, True)
            else:
                pass
            value_137 = local_t2p_l89_8ab40717a2_6
            value_138 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_137, "inject", True)
            local_t2p_l106_ce297db04e_138 = value_138
            value_140 = local_t2p_l83_8862fa430a_0
            local_t2p_l107_4e12ac27c8_140 = value_140
            value_142 = local_t2p_l84_b80febd6a6_1
            local_t2p_l108_d9cd7b3475_142 = value_142
            value_144 = local_t2p_l106_ce297db04e_138
            value_145 = local_t2p_l107_4e12ac27c8_140
            value_146 = local_t2p_l108_d9cd7b3475_142
            value_147 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSetKeyMode_354490____2404afdcf5(state, value_144, value_145, value_146, True, True)
            value_148 = local_t2p_l108_d9cd7b3475_142
            value_149 = value_148
            value_150 = value_149
        else:
            value_151 = local_t2p_l90_7eadb0def4_7
            value_152 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_151, "kind", True)
            value_153 = "method"
            value_154 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_153,))
            value_155 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_152, value_154, True)
            value_156 = value_155
            value_157 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_156,))
            value_158 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_157, True)
            if value_158:
                value_159 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "inject", False, True)
                local_t2p_l109_9cb708f1bd_159 = value_159
                value_161 = local_t2p_l109_9cb708f1bd_159
                def value_162():
                    nonlocal local_t2p_l83_8862fa430a_0, local_t2p_l84_b80febd6a6_1, local_t2p_l89_8ab40717a2_6, local_t2p_l90_7eadb0def4_7
                    value_163 = local_t2p_l89_8ab40717a2_6
                    local_t2p_l110_ea352cdc7a_163 = value_163
                    value_165 = state.global_vendor_cordis_src_utils_ts_t2p_module_re_41c0cdd69f
                    value_165 = value_165._value if not value_165._state else value_165.get()
                    value_166 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleReadImp_0de124bd2a(state, value_165, "symbols", "symbols", True)
                    value_167 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_166, "decorator", True)
                    local_t2p_l111_90fcc95819_167 = value_167
                    value_169 = local_t2p_l110_ea352cdc7a_163
                    value_170 = local_t2p_l111_90fcc95819_167
                    value_171 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsGetKey_358758____d3e7ff3efc(state, value_169, value_170, True)
                    local_t2p_l112_d2555c70f0_171 = value_171
                    value_173 = local_t2p_l112_d2555c70f0_171
                    value_174 = value_173.tag
                    value_175 = value_174 == 0
                    value_176 = value_175
                    if not value_175:
                        value_177 = local_t2p_l112_d2555c70f0_171
                        value_178 = value_177.tag
                        value_179 = value_178 == 1
                        value_176 = value_179
                    if value_176:
                        value_181 = unit_232313f05355.fn_t2p_rt_core_ts_jsObjectNew_21134____b62172c965(state)
                        local_t2p_l113_2af19f2002_181 = value_181
                        value_183 = local_t2p_l113_2af19f2002_181
                        value_184 = value_183
                        local_t2p_l114_c1b047f1d0_184 = value_184
                        value_186 = local_t2p_l110_ea352cdc7a_163
                        value_187 = local_t2p_l111_90fcc95819_167
                        value_188 = local_t2p_l114_c1b047f1d0_184
                        value_189 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSetKeyMode_354490____2404afdcf5(state, value_186, value_187, value_188, True, True)
                        value_190 = local_t2p_l114_c1b047f1d0_184
                        value_191 = value_190
                        value_180 = value_191
                    else:
                        value_192 = local_t2p_l112_d2555c70f0_171
                        value_180 = value_192
                    value_193 = value_180
                    value_194 = value_193
                    return value_194
                value_195 = value_162()
                local_t2p_l115_7d3eede67d_195 = value_195
                value_197 = "inject"
                value_198 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_197,))
                local_t2p_l116_1b5eaeac14_198 = value_198
                def value_200():
                    nonlocal local_t2p_l83_8862fa430a_0, local_t2p_l84_b80febd6a6_1, local_t2p_l89_8ab40717a2_6, local_t2p_l90_7eadb0def4_7
                    value_201 = local_t2p_l115_7d3eede67d_195
                    value_202 = local_t2p_l116_1b5eaeac14_198
                    value_203 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsGetKey_358758____d3e7ff3efc(state, value_201, value_202, True)
                    local_t2p_l117_eddef7ff3e_203 = value_203
                    value_205 = local_t2p_l117_eddef7ff3e_203
                    value_206 = value_205.tag
                    value_207 = value_206 == 0
                    value_208 = value_207
                    if not value_207:
                        value_209 = local_t2p_l117_eddef7ff3e_203
                        value_210 = value_209.tag
                        value_211 = value_210 == 1
                        value_208 = value_211
                    if value_208:
                        value_213 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "Object", True, True)
                        local_t2p_l118_0f6ac37989_213 = value_213
                        value_215 = local_t2p_l118_0f6ac37989_213
                        value_216 = "create"
                        value_217 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_216,))
                        value_218 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_215, value_217, True)
                        local_t2p_l119_ee62bc8e3f_218 = value_218
                        value_220 = local_t2p_l118_0f6ac37989_213
                        value_221 = local_t2p_l119_ee62bc8e3f_218
                        value_222 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_220, value_221, True)
                        local_t2p_l120_83e9545801_222 = value_222
                        value_224 = local_t2p_l120_83e9545801_222
                        value_225 = local_t2p_l118_0f6ac37989_213
                        value_226 = local_t2p_l119_ee62bc8e3f_218
                        value_227 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_1
                        value_228 = _Cell(value_227)
                        value_229 = _Vector([value_228], 1)
                        local_t2p_l121_e79894b9e9_229 = _Cell(value_229)
                        value_231 = local_t2p_l121_e79894b9e9_229
                        value_232 = value_231
                        value_233 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_224, value_225, value_226, value_232, True)
                        value_234 = value_233
                        local_t2p_l122_6062ad4e09_234 = value_234
                        value_236 = local_t2p_l115_7d3eede67d_195
                        value_237 = local_t2p_l116_1b5eaeac14_198
                        value_238 = local_t2p_l122_6062ad4e09_234
                        value_239 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSetKeyMode_354490____2404afdcf5(state, value_236, value_237, value_238, True, True)
                        value_240 = local_t2p_l122_6062ad4e09_234
                        value_241 = value_240
                        value_212 = value_241
                    else:
                        value_242 = local_t2p_l117_eddef7ff3e_203
                        value_212 = value_242
                    value_243 = value_212
                    return value_243
                value_244 = value_200()
                value_245 = value_244
                value_246 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_161, value_245, True)
                value_247 = local_t2p_l109_9cb708f1bd_159
                value_248 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_247, True)
                local_t2p_l123_b768544202_248 = value_248
                value_250 = local_t2p_l83_8862fa430a_0
                local_t2p_l124_90f030d837_250 = value_250
                def value_252():
                    nonlocal local_t2p_l83_8862fa430a_0, local_t2p_l84_b80febd6a6_1, local_t2p_l89_8ab40717a2_6, local_t2p_l90_7eadb0def4_7
                    value_253 = local_t2p_l84_b80febd6a6_1
                    local_t2p_l125_dfc203f750_253 = value_253
                    value_255 = local_t2p_l123_b768544202_248
                    value_256 = local_t2p_l124_90f030d837_250
                    value_257 = local_t2p_l125_dfc203f750_253
                    value_258 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSetKeyMode_354490____2404afdcf5(state, value_255, value_256, value_257, True, True)
                    value_259 = local_t2p_l125_dfc203f750_253
                    value_260 = value_259
                    return value_260
                value_261 = value_252()
                value_262 = value_261
                value_263 = local_t2p_l90_7eadb0def4_7
                local_t2p_l126_a538c967b7_263 = value_263
                value_265 = local_t2p_l126_a538c967b7_263
                value_266 = "addInitializer"
                value_267 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_266,))
                value_268 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_265, value_267, True)
                local_t2p_l127_ca7e0756c7_268 = value_268
                value_270 = local_t2p_l126_a538c967b7_263
                value_271 = local_t2p_l127_ca7e0756c7_268
                value_272 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_270, value_271, True)
                local_t2p_l128_3a025aedb1_272 = value_272
                value_274 = local_t2p_l128_3a025aedb1_272
                value_275 = local_t2p_l126_a538c967b7_263
                value_276 = local_t2p_l127_ca7e0756c7_268
                def value_277():
                    nonlocal local_t2p_l83_8862fa430a_0, local_t2p_l84_b80febd6a6_1, local_t2p_l89_8ab40717a2_6, local_t2p_l90_7eadb0def4_7
                    value_278 = local_t2p_l89_8ab40717a2_6
                    value_279 = _Cell(value_278)
                    value_280 = local_t2p_l109_9cb708f1bd_159
                    value_281 = _Cell(value_280)
                    def value_282(capture0, capture1):
                        def invoke(argument2, argument3, argument4, argument5):
                            return fn_vendor_cordis_src_registry_ts_t2p_call_2_e9e827c7ed(state, capture0, capture1, _Cell(argument2), _Cell(argument3), _Cell(argument4), _Cell(argument5))
                        def clone():
                            value_283 = capture0._value if not capture0._state else capture0.get()
                            value_284 = _storage._copy_e18b50ad06c684(value_283, True)
                            value_285 = _Cell(value_284)
                            value_286 = capture1._value if not capture1._state else capture1.get()
                            value_287 = _Cell(value_286)
                            return value_282(value_285, value_287)
                        return _Function(fn_vendor_cordis_src_registry_ts_t2p_call_2_e9e827c7ed, invoke, clone, state._function_code(fn_vendor_cordis_src_registry_ts_t2p_call_2_e9e827c7ed), (state, capture0, capture1,))
                    value_288 = value_282(value_279, value_281)
                    value_289 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, "", 0.0, "", True, True, value_288, True)
                    value_290 = _Cell(value_289)
                    value_291 = _Vector([value_290], 1)
                    local_t2p_l129_56603719a4_291 = _Cell(value_291)
                    value_293 = local_t2p_l129_56603719a4_291
                    value_294 = value_293
                    return value_294
                value_295 = value_277()
                value_296 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_274, value_275, value_276, value_295, True)
                value_297 = value_296
            else:
                value_298 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "Error", True, True)
                value_299 = "@Inject() can only be used on class or class methods"
                value_300 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_299,))
                value_301 = _Cell(value_300)
                value_302 = _Vector([value_301], 1)
                local_t2p_l130_57da4bd172_302 = _Cell(value_302)
                value_304 = local_t2p_l130_57da4bd172_302
                value_305 = value_304
                value_306 = unit_73e301235121.fn_t2p_rt_core_ts_jsConstruct_93262____3fd04064d5(state, value_298, value_305, True)
                raise _Thrown("_exception_e18b50ad06c684", value_306, True)
        value_307 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        raise _Return(value_307)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_cordis_src_registry_ts_t2p_call_1_be713d491d = False
def fn_vendor_cordis_src_registry_ts_t2p_call_1_be713d491d(state, local_t2p_l131_8161343142_0, local_t2p_l132_5f21fb8a24_1, local_t2p_l133_93c8fd8dd5_2, local_t2p_l134_a802cd0be7_3, local_t2p_l135_096085a258_4, local_t2p_l136_ae846fa7aa_5, _by_value=False):
    "Generated function: fn_vendor_cordis_src_registry_ts_t2p_call_1_be713d491d"
    if not _by_value:
        local_t2p_l131_8161343142_0 = local_t2p_l131_8161343142_0._value if not local_t2p_l131_8161343142_0._state else local_t2p_l131_8161343142_0.get()
        local_t2p_l132_5f21fb8a24_1 = local_t2p_l132_5f21fb8a24_1._value if not local_t2p_l132_5f21fb8a24_1._state else local_t2p_l132_5f21fb8a24_1.get()
        local_t2p_l133_93c8fd8dd5_2 = local_t2p_l133_93c8fd8dd5_2._value if not local_t2p_l133_93c8fd8dd5_2._state else local_t2p_l133_93c8fd8dd5_2.get()
        local_t2p_l134_a802cd0be7_3 = local_t2p_l134_a802cd0be7_3._value if not local_t2p_l134_a802cd0be7_3._state else local_t2p_l134_a802cd0be7_3.get()
        local_t2p_l135_096085a258_4 = local_t2p_l135_096085a258_4._value if not local_t2p_l135_096085a258_4._state else local_t2p_l135_096085a258_4.get()
        local_t2p_l136_ae846fa7aa_5 = local_t2p_l136_ae846fa7aa_5._value if not local_t2p_l136_ae846fa7aa_5._state else local_t2p_l136_ae846fa7aa_5.get()
    global _linked_fn_vendor_cordis_src_registry_ts_t2p_call_1_be713d491d, unit_51fda80c043a
    if not _linked_fn_vendor_cordis_src_registry_ts_t2p_call_1_be713d491d:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        _linked_fn_vendor_cordis_src_registry_ts_t2p_call_1_be713d491d = True
    try:
        value_7 = local_t2p_l131_8161343142_0
        value_8 = local_t2p_l132_5f21fb8a24_1
        value_9 = local_t2p_l136_ae846fa7aa_5
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l133_93c8fd8dd5_2
        value_12 = _Cell(value_11)
        value_13 = local_t2p_l134_a802cd0be7_3
        value_14 = _Cell(value_13)
        value_15 = local_t2p_l135_096085a258_4
        value_16 = _Cell(value_15)
        value_17 = local_t2p_l136_ae846fa7aa_5
        value_18 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_17, 0.0, True)
        value_19 = local_t2p_l136_ae846fa7aa_5
        value_20 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_19, 1.0, True)
        value_21 = fn_vendor_cordis_src_registry_ts_t2p_fn_153_1a53b60602(state, value_7, value_8, value_10, value_12, value_14, value_16, value_18, value_20, True)
        return value_21
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_cordis_src_registry_ts_t2p_call_v_ff954cc6e4 = False
def fn_vendor_cordis_src_registry_ts_t2p_call_v_ff954cc6e4(state, local_t2p_l137_81d478ef98_0, local_t2p_l138_ca7e7b6362_1, local_t2p_l139_5521bc3a57_2, local_t2p_l140_e536a2cffc_3, _by_value=False):
    "Generated function: fn_vendor_cordis_src_registry_ts_t2p_call_v_ff954cc6e4"
    if not _by_value:
        local_t2p_l137_81d478ef98_0 = local_t2p_l137_81d478ef98_0._value if not local_t2p_l137_81d478ef98_0._state else local_t2p_l137_81d478ef98_0.get()
        local_t2p_l138_ca7e7b6362_1 = local_t2p_l138_ca7e7b6362_1._value if not local_t2p_l138_ca7e7b6362_1._state else local_t2p_l138_ca7e7b6362_1.get()
        local_t2p_l140_e536a2cffc_3 = local_t2p_l140_e536a2cffc_3._value if not local_t2p_l140_e536a2cffc_3._state else local_t2p_l140_e536a2cffc_3.get()
    global _linked_fn_vendor_cordis_src_registry_ts_t2p_call_v_ff954cc6e4, unit_51fda80c043a
    if not _linked_fn_vendor_cordis_src_registry_ts_t2p_call_v_ff954cc6e4:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        _linked_fn_vendor_cordis_src_registry_ts_t2p_call_v_ff954cc6e4 = True
    try:
        value_5 = local_t2p_l138_ca7e7b6362_1
        value_6 = _Cell(value_5)
        value_7 = local_t2p_l140_e536a2cffc_3
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l137_81d478ef98_0
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l140_e536a2cffc_3
        value_12 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_11, 0.0, True)
        value_13 = local_t2p_l140_e536a2cffc_3
        value_14 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_13, 1.0, True)
        value_15 = fn_vendor_cordis_src_registry_ts_Inject_141_2ff3e7c425(state, value_6, value_8, value_10, value_12, value_14, True)
        return value_15
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_cordis_src_registry_ts_t2p_fn_290_b6115eec03 = False
def fn_vendor_cordis_src_registry_ts_t2p_fn_290_b6115eec03(state, local_t2p_l141_870182163f_0, local_t2p_l142_7614050236_1, local_t2p_l143_6d81c35155_2, local_t2p_l144_afba9a0f90_3, local_t2p_l145_0cd52f4c23_4, local_t2p_l146_e0c98ecf34_5, local_t2p_l147_f90dc91665_6, _by_value=False):
    "Generated function: fn_vendor_cordis_src_registry_ts_t2p_fn_290_b6115eec03"
    if not _by_value:
        local_t2p_l141_870182163f_0 = local_t2p_l141_870182163f_0._value if not local_t2p_l141_870182163f_0._state else local_t2p_l141_870182163f_0.get()
        local_t2p_l146_e0c98ecf34_5 = local_t2p_l146_e0c98ecf34_5._value if not local_t2p_l146_e0c98ecf34_5._state else local_t2p_l146_e0c98ecf34_5.get()
        local_t2p_l147_f90dc91665_6 = local_t2p_l147_f90dc91665_6._value if not local_t2p_l147_f90dc91665_6._state else local_t2p_l147_f90dc91665_6.get()
    global _linked_fn_vendor_cordis_src_registry_ts_t2p_fn_290_b6115eec03, unit_3d0c4d3b503e, unit_4d89f1d7a209, unit_51fda80c043a, unit_5b13a77dc822, unit_5f1acd6a945c, unit_7b3fe7ddb961, unit_978244ecfe9e, unit_9cf40e83cb9a, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_c5fed1039dd5, unit_d79bc5f7d0bd
    if not _linked_fn_vendor_cordis_src_registry_ts_t2p_fn_290_b6115eec03:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from harness._translated.units.vendor.cordis.src import utils_462e68b147 as unit_5b13a77dc822
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_vendor_cordis_src_registry_ts_t2p_fn_290_b6115eec03 = True
    try:
        value_8 = local_t2p_l147_f90dc91665_6
        local_t2p_l148_6d4368a803_8 = value_8
        value_10 = local_t2p_l148_6d4368a803_8
        value_11 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_12 = _storage._equal_e18b50ad06c684(value_10, value_11)
        if value_12:
            value_14 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "Object", True, True)
            local_t2p_l149_a3697c3e83_14 = value_14
            value_16 = local_t2p_l149_a3697c3e83_14
            value_17 = "create"
            value_18 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_17,))
            value_19 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_16, value_18, True)
            local_t2p_l150_e87f8ce08f_19 = value_19
            value_21 = local_t2p_l149_a3697c3e83_14
            value_22 = local_t2p_l150_e87f8ce08f_19
            value_23 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_21, value_22, True)
            local_t2p_l151_9fc4f6207a_23 = value_23
            value_25 = local_t2p_l151_9fc4f6207a_23
            value_26 = local_t2p_l149_a3697c3e83_14
            value_27 = local_t2p_l150_e87f8ce08f_19
            value_28 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_1
            value_29 = _Cell(value_28)
            value_30 = _Vector([value_29], 1)
            local_t2p_l152_3241db987f_30 = _Cell(value_30)
            value_32 = local_t2p_l152_3241db987f_30
            value_33 = value_32
            value_34 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_25, value_26, value_27, value_33, True)
            value_35 = value_34
            value_13 = value_35
        else:
            value_36 = local_t2p_l148_6d4368a803_8
            value_13 = value_36
        value_37 = value_13
        local_t2p_l153_32630c5be0_37 = value_37
        value_39 = local_t2p_l146_e0c98ecf34_5
        value_40 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_39, True)
        value_41 = not (value_40)
        value_42 = value_41
        value_43 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_42,))
        value_44 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_43, True)
        if value_44:
            value_45 = local_t2p_l153_32630c5be0_37
            raise _Return(value_45)
        else:
            pass
        value_46 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "Array", True, True)
        local_t2p_l154_d6377fcd0c_46 = value_46
        value_48 = local_t2p_l154_d6377fcd0c_46
        value_49 = "isArray"
        value_50 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_49,))
        value_51 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_48, value_50, True)
        local_t2p_l155_a896252f35_51 = value_51
        value_53 = local_t2p_l154_d6377fcd0c_46
        value_54 = local_t2p_l155_a896252f35_51
        value_55 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_53, value_54, True)
        local_t2p_l156_cfe87aebb9_55 = value_55
        value_57 = local_t2p_l156_cfe87aebb9_55
        value_58 = local_t2p_l154_d6377fcd0c_46
        value_59 = local_t2p_l155_a896252f35_51
        value_60 = local_t2p_l146_e0c98ecf34_5
        value_61 = _Cell(value_60)
        value_62 = _Vector([value_61], 1)
        local_t2p_l157_50fb04dc1b_62 = _Cell(value_62)
        value_64 = local_t2p_l157_50fb04dc1b_62
        value_65 = value_64
        value_66 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_57, value_58, value_59, value_65, True)
        value_67 = value_66
        value_68 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_67, True)
        if value_68:
            value_69 = local_t2p_l146_e0c98ecf34_5
            value_70 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsForOfStart_284206____aeeee07127(state, value_69, True)
            local_t2p_l158_d72a5b5a82_70 = value_70
            value_72 = local_t2p_l158_d72a5b5a82_70
            value_73 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsForOfNext_287520____888bf17603(state, value_72, 0.0, True)
            local_t2p_l159_6525af1b89_73 = value_73
            value_75 = None
            try:
                try:
                    def value_77():
                        nonlocal local_t2p_l141_870182163f_0, local_t2p_l146_e0c98ecf34_5, local_t2p_l147_f90dc91665_6, local_t2p_l159_6525af1b89_73
                        while True:
                            value_78 = local_t2p_l159_6525af1b89_73
                            value_79 = value_78 >= 0.0
                            value_80 = value_79
                            if not value_80:
                                break
                            try:
                                value_81 = local_t2p_l158_d72a5b5a82_70
                                value_82 = local_t2p_l159_6525af1b89_73
                                value_83 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsForOfAt_289047____56f5fc81da(state, value_81, value_82, True)
                                local_t2p_l160_dba3228c45_83 = value_83
                                value_85 = local_t2p_l153_32630c5be0_37
                                local_t2p_l161_56399994a4_85 = value_85
                                value_87 = state.global_vendor_cordis_src_utils_ts_t2p_module_re_41c0cdd69f
                                value_87 = value_87._value if not value_87._state else value_87.get()
                                value_88 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleReadImp_0de124bd2a(state, value_87, "normalizeServiceName", "normalizeServiceName", True)
                                value_89 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                value_90 = local_t2p_l160_dba3228c45_83
                                value_91 = _Cell(value_90)
                                value_92 = _Vector([value_91], 1)
                                local_t2p_l162_8080691cd2_92 = _Cell(value_92)
                                value_94 = local_t2p_l162_8080691cd2_92
                                value_95 = value_94
                                value_96 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_88, value_89, value_95, "normalizeServiceName", True, True)
                                local_t2p_l163_2b47db7f96_96 = value_96
                                value_98 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_1
                                local_t2p_l164_eedf7b2887_98 = value_98
                                value_100 = local_t2p_l161_56399994a4_85
                                value_101 = local_t2p_l163_2b47db7f96_96
                                value_102 = local_t2p_l164_eedf7b2887_98
                                value_103 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSetKeyMode_354490____2404afdcf5(state, value_100, value_101, value_102, True, True)
                                value_104 = local_t2p_l164_eedf7b2887_98
                                value_105 = value_104
                                value_106 = value_105
                            except _Continue:
                                pass
                            except _Break:
                                break
                            try:
                                value_107 = local_t2p_l158_d72a5b5a82_70
                                value_108 = local_t2p_l159_6525af1b89_73
                                value_109 = value_108 + 1.0
                                value_110 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsForOfNext_287520____888bf17603(state, value_107, value_109, True)
                                local_t2p_l159_6525af1b89_73 = value_110
                            except _Continue:
                                continue
                            except _Break:
                                break
                    value_77()
                except _Thrown as value_76:
                    if value_76.type_key == "_exception_e18b50ad06c684":
                        local_t2p_l165_e9f40e69ab_110 = _Cell(value_76.value)
                        value_112 = None
                        try:
                            try:
                                def value_114():
                                    nonlocal local_t2p_l141_870182163f_0, local_t2p_l146_e0c98ecf34_5, local_t2p_l147_f90dc91665_6, local_t2p_l159_6525af1b89_73
                                    value_115 = local_t2p_l158_d72a5b5a82_70
                                    value_116 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsForOfClose_286668____964b5bc6b7(state, value_115, True)
                                value_114()
                            except _Thrown as value_113:
                                if value_113.type_key == "_exception_e18b50ad06c684":
                                    local_t2p_l166_17780fbaaa_116 = _Cell(value_113.value)
                                else:
                                    raise
                        except BaseException as value_113:
                            value_112 = value_113
                        if not isinstance(value_112, (_Exit, _Abort)):
                            try:
                                with _Unwinding(state, value_112):
                                    pass
                            except BaseException as value_113:
                                value_112 = value_113
                        if value_112 is not None:
                            raise value_112
                        value_118 = local_t2p_l165_e9f40e69ab_110._value if not local_t2p_l165_e9f40e69ab_110._state else local_t2p_l165_e9f40e69ab_110.get()
                        raise _Thrown("_exception_e18b50ad06c684", value_118, True)
                    else:
                        raise
            except BaseException as value_76:
                value_75 = value_76
            if not isinstance(value_75, (_Exit, _Abort)):
                try:
                    with _Unwinding(state, value_75):
                        def value_119():
                            nonlocal local_t2p_l141_870182163f_0, local_t2p_l146_e0c98ecf34_5, local_t2p_l147_f90dc91665_6, local_t2p_l159_6525af1b89_73
                            value_120 = local_t2p_l158_d72a5b5a82_70
                            value_121 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsForOfClose_286668____964b5bc6b7(state, value_120, True)
                        value_119()
                except BaseException as value_76:
                    value_75 = value_76
            if value_75 is not None:
                raise value_75
        else:
            value_122 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "Reflect", True, True)
            local_t2p_l167_539316a31d_122 = value_122
            value_124 = local_t2p_l167_539316a31d_122
            value_125 = "has"
            value_126 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_125,))
            value_127 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_124, value_126, True)
            local_t2p_l168_b0cb593167_127 = value_127
            value_129 = local_t2p_l167_539316a31d_122
            value_130 = local_t2p_l168_b0cb593167_127
            value_131 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_129, value_130, True)
            local_t2p_l169_cfb1510321_131 = value_131
            value_133 = local_t2p_l169_cfb1510321_131
            value_134 = local_t2p_l167_539316a31d_122
            value_135 = local_t2p_l168_b0cb593167_127
            value_136 = local_t2p_l146_e0c98ecf34_5
            value_137 = _Cell(value_136)
            value_138 = state.global_vendor_cordis_src_utils_ts_t2p_module_re_41c0cdd69f
            value_138 = value_138._value if not value_138._state else value_138.get()
            value_139 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleReadImp_0de124bd2a(state, value_138, "symbols", "symbols", True)
            value_140 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_139, "checkProto", True)
            value_141 = _Cell(value_140)
            value_142 = _Vector([value_137, value_141], 2)
            local_t2p_l170_ee05324780_142 = _Cell(value_142)
            value_144 = local_t2p_l170_ee05324780_142
            value_145 = value_144
            value_146 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_133, value_134, value_135, value_145, True)
            value_147 = value_146
            value_148 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_147, True)
            if value_148:
                value_149 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "Object", True, True)
                local_t2p_l171_a234491217_149 = value_149
                value_151 = local_t2p_l171_a234491217_149
                value_152 = "assign"
                value_153 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_152,))
                value_154 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_151, value_153, True)
                local_t2p_l172_329f1406cf_154 = value_154
                value_156 = local_t2p_l171_a234491217_149
                value_157 = local_t2p_l172_329f1406cf_154
                value_158 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_156, value_157, True)
                local_t2p_l173_06567c6827_158 = value_158
                value_160 = local_t2p_l173_06567c6827_158
                value_161 = local_t2p_l171_a234491217_149
                value_162 = local_t2p_l172_329f1406cf_154
                value_163 = local_t2p_l153_32630c5be0_37
                value_164 = _Cell(value_163)
                value_165 = local_t2p_l141_870182163f_0
                value_166 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_165, True)
                value_167 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                def value_168():
                    nonlocal local_t2p_l141_870182163f_0, local_t2p_l146_e0c98ecf34_5, local_t2p_l147_f90dc91665_6
                    value_169 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "Object", True, True)
                    local_t2p_l174_40543aba3e_169 = value_169
                    value_171 = local_t2p_l174_40543aba3e_169
                    value_172 = "getPrototypeOf"
                    value_173 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_172,))
                    value_174 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_171, value_173, True)
                    local_t2p_l175_9a4619eb6b_174 = value_174
                    value_176 = local_t2p_l174_40543aba3e_169
                    value_177 = local_t2p_l175_9a4619eb6b_174
                    value_178 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_176, value_177, True)
                    local_t2p_l176_e12fe5541c_178 = value_178
                    value_180 = local_t2p_l176_e12fe5541c_178
                    value_181 = local_t2p_l174_40543aba3e_169
                    value_182 = local_t2p_l175_9a4619eb6b_174
                    value_183 = local_t2p_l146_e0c98ecf34_5
                    value_184 = _Cell(value_183)
                    value_185 = _Vector([value_184], 1)
                    local_t2p_l177_6943ff4e80_185 = _Cell(value_185)
                    value_187 = local_t2p_l177_6943ff4e80_185
                    value_188 = value_187
                    value_189 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_180, value_181, value_182, value_188, True)
                    value_190 = value_189
                    value_191 = _Cell(value_190)
                    value_192 = _Vector([value_191], 1)
                    local_t2p_l178_3fae759af4_192 = _Cell(value_192)
                    value_194 = local_t2p_l178_3fae759af4_192
                    value_195 = value_194
                    return value_195
                value_196 = value_168()
                value_197 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_166, value_167, value_196, "resolve", True, True)
                value_198 = _Cell(value_197)
                value_199 = _Vector([value_164, value_198], 2)
                local_t2p_l179_3f91bb9e57_199 = _Cell(value_199)
                value_201 = local_t2p_l179_3f91bb9e57_199
                value_202 = value_201
                value_203 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_160, value_161, value_162, value_202, True)
                value_204 = value_203
                def value_205():
                    nonlocal local_t2p_l141_870182163f_0, local_t2p_l146_e0c98ecf34_5, local_t2p_l147_f90dc91665_6
                    value_206 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "Object", True, True)
                    local_t2p_l180_1b5db7117d_206 = value_206
                    value_208 = local_t2p_l180_1b5db7117d_206
                    value_209 = "keys"
                    value_210 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_209,))
                    value_211 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_208, value_210, True)
                    local_t2p_l181_d33c509333_211 = value_211
                    value_213 = local_t2p_l180_1b5db7117d_206
                    value_214 = local_t2p_l181_d33c509333_211
                    value_215 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_213, value_214, True)
                    local_t2p_l182_cadb927072_215 = value_215
                    value_217 = local_t2p_l182_cadb927072_215
                    value_218 = local_t2p_l180_1b5db7117d_206
                    value_219 = local_t2p_l181_d33c509333_211
                    value_220 = local_t2p_l146_e0c98ecf34_5
                    value_221 = _Cell(value_220)
                    value_222 = _Vector([value_221], 1)
                    local_t2p_l183_c8ce4b4dfb_222 = _Cell(value_222)
                    value_224 = local_t2p_l183_c8ce4b4dfb_222
                    value_225 = value_224
                    value_226 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_217, value_218, value_219, value_225, True)
                    value_227 = value_226
                    return value_227
                value_228 = value_205()
                value_229 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsForOfStart_284206____aeeee07127(state, value_228, True)
                local_t2p_l184_b59a86a168_229 = value_229
                value_231 = local_t2p_l184_b59a86a168_229
                value_232 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsForOfNext_287520____888bf17603(state, value_231, 0.0, True)
                local_t2p_l185_cf50a3ed13_232 = value_232
                value_234 = None
                try:
                    try:
                        def value_236():
                            nonlocal local_t2p_l141_870182163f_0, local_t2p_l146_e0c98ecf34_5, local_t2p_l147_f90dc91665_6, local_t2p_l185_cf50a3ed13_232
                            while True:
                                value_237 = local_t2p_l185_cf50a3ed13_232
                                value_238 = value_237 >= 0.0
                                value_239 = value_238
                                if not value_239:
                                    break
                                try:
                                    value_240 = local_t2p_l184_b59a86a168_229
                                    value_241 = local_t2p_l185_cf50a3ed13_232
                                    value_242 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsForOfAt_289047____56f5fc81da(state, value_240, value_241, True)
                                    value_243 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsToStringChecked_134157__1e1f6b0e9d(state, value_242, True)
                                    local_t2p_l186_9ff616a9ae_243 = value_243
                                    value_245 = local_t2p_l153_32630c5be0_37
                                    local_t2p_l187_a8ac76b31e_245 = value_245
                                    value_247 = state.global_vendor_cordis_src_utils_ts_t2p_module_re_41c0cdd69f
                                    value_247 = value_247._value if not value_247._state else value_247.get()
                                    value_248 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleReadImp_0de124bd2a(state, value_247, "normalizeServiceName", "normalizeServiceName", True)
                                    value_249 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                    value_250 = local_t2p_l186_9ff616a9ae_243
                                    value_251 = value_250
                                    value_252 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_251,))
                                    value_253 = _Cell(value_252)
                                    value_254 = _Vector([value_253], 1)
                                    local_t2p_l188_42f5e9db0d_254 = _Cell(value_254)
                                    value_256 = local_t2p_l188_42f5e9db0d_254
                                    value_257 = value_256
                                    value_258 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_248, value_249, value_257, "normalizeServiceName", True, True)
                                    local_t2p_l189_8a5c294126_258 = value_258
                                    value_260 = local_t2p_l146_e0c98ecf34_5
                                    value_261 = local_t2p_l186_9ff616a9ae_243
                                    value_262 = value_261
                                    value_263 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_262,))
                                    value_264 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsGetKey_358758____d3e7ff3efc(state, value_260, value_263, True)
                                    local_t2p_l190_f685e4f0ec_264 = value_264
                                    value_266 = local_t2p_l190_f685e4f0ec_264
                                    value_267 = value_266.tag
                                    value_268 = value_267 == 0
                                    value_269 = value_268
                                    if not value_268:
                                        value_270 = local_t2p_l190_f685e4f0ec_264
                                        value_271 = value_270.tag
                                        value_272 = value_271 == 1
                                        value_269 = value_272
                                    if value_269:
                                        value_274 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_1
                                        value_273 = value_274
                                    else:
                                        value_275 = local_t2p_l190_f685e4f0ec_264
                                        value_273 = value_275
                                    value_276 = value_273
                                    local_t2p_l191_cb775d94fb_276 = value_276
                                    value_278 = local_t2p_l187_a8ac76b31e_245
                                    value_279 = local_t2p_l189_8a5c294126_258
                                    value_280 = local_t2p_l191_cb775d94fb_276
                                    value_281 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSetKeyMode_354490____2404afdcf5(state, value_278, value_279, value_280, True, True)
                                    value_282 = local_t2p_l191_cb775d94fb_276
                                    value_283 = value_282
                                    value_284 = value_283
                                except _Continue:
                                    pass
                                except _Break:
                                    break
                                try:
                                    value_285 = local_t2p_l184_b59a86a168_229
                                    value_286 = local_t2p_l185_cf50a3ed13_232
                                    value_287 = value_286 + 1.0
                                    value_288 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsForOfNext_287520____888bf17603(state, value_285, value_287, True)
                                    local_t2p_l185_cf50a3ed13_232 = value_288
                                except _Continue:
                                    continue
                                except _Break:
                                    break
                        value_236()
                    except _Thrown as value_235:
                        if value_235.type_key == "_exception_e18b50ad06c684":
                            local_t2p_l192_b4c235048b_288 = _Cell(value_235.value)
                            value_290 = None
                            try:
                                try:
                                    def value_292():
                                        nonlocal local_t2p_l141_870182163f_0, local_t2p_l146_e0c98ecf34_5, local_t2p_l147_f90dc91665_6, local_t2p_l185_cf50a3ed13_232
                                        value_293 = local_t2p_l184_b59a86a168_229
                                        value_294 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsForOfClose_286668____964b5bc6b7(state, value_293, True)
                                    value_292()
                                except _Thrown as value_291:
                                    if value_291.type_key == "_exception_e18b50ad06c684":
                                        local_t2p_l193_447a231ebb_294 = _Cell(value_291.value)
                                    else:
                                        raise
                            except BaseException as value_291:
                                value_290 = value_291
                            if not isinstance(value_290, (_Exit, _Abort)):
                                try:
                                    with _Unwinding(state, value_290):
                                        pass
                                except BaseException as value_291:
                                    value_290 = value_291
                            if value_290 is not None:
                                raise value_290
                            value_296 = local_t2p_l192_b4c235048b_288._value if not local_t2p_l192_b4c235048b_288._state else local_t2p_l192_b4c235048b_288.get()
                            raise _Thrown("_exception_e18b50ad06c684", value_296, True)
                        else:
                            raise
                except BaseException as value_235:
                    value_234 = value_235
                if not isinstance(value_234, (_Exit, _Abort)):
                    try:
                        with _Unwinding(state, value_234):
                            def value_297():
                                nonlocal local_t2p_l141_870182163f_0, local_t2p_l146_e0c98ecf34_5, local_t2p_l147_f90dc91665_6, local_t2p_l185_cf50a3ed13_232
                                value_298 = local_t2p_l184_b59a86a168_229
                                value_299 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsForOfClose_286668____964b5bc6b7(state, value_298, True)
                            value_297()
                    except BaseException as value_235:
                        value_234 = value_235
                if value_234 is not None:
                    raise value_234
            else:
                def value_300():
                    nonlocal local_t2p_l141_870182163f_0, local_t2p_l146_e0c98ecf34_5, local_t2p_l147_f90dc91665_6
                    value_301 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "Object", True, True)
                    local_t2p_l194_cfeac37c04_301 = value_301
                    value_303 = local_t2p_l194_cfeac37c04_301
                    value_304 = "keys"
                    value_305 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_304,))
                    value_306 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_303, value_305, True)
                    local_t2p_l195_c327a541d6_306 = value_306
                    value_308 = local_t2p_l194_cfeac37c04_301
                    value_309 = local_t2p_l195_c327a541d6_306
                    value_310 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_308, value_309, True)
                    local_t2p_l196_c7afb23433_310 = value_310
                    value_312 = local_t2p_l196_c7afb23433_310
                    value_313 = local_t2p_l194_cfeac37c04_301
                    value_314 = local_t2p_l195_c327a541d6_306
                    value_315 = local_t2p_l146_e0c98ecf34_5
                    value_316 = _Cell(value_315)
                    value_317 = _Vector([value_316], 1)
                    local_t2p_l197_205f8a75d2_317 = _Cell(value_317)
                    value_319 = local_t2p_l197_205f8a75d2_317
                    value_320 = value_319
                    value_321 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_312, value_313, value_314, value_320, True)
                    value_322 = value_321
                    return value_322
                value_323 = value_300()
                value_324 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsForOfStart_284206____aeeee07127(state, value_323, True)
                local_t2p_l198_da5bf2b888_324 = value_324
                value_326 = local_t2p_l198_da5bf2b888_324
                value_327 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsForOfNext_287520____888bf17603(state, value_326, 0.0, True)
                local_t2p_l199_7c77063e68_327 = value_327
                value_329 = None
                try:
                    try:
                        def value_331():
                            nonlocal local_t2p_l141_870182163f_0, local_t2p_l146_e0c98ecf34_5, local_t2p_l147_f90dc91665_6, local_t2p_l199_7c77063e68_327
                            while True:
                                value_332 = local_t2p_l199_7c77063e68_327
                                value_333 = value_332 >= 0.0
                                value_334 = value_333
                                if not value_334:
                                    break
                                try:
                                    value_335 = local_t2p_l198_da5bf2b888_324
                                    value_336 = local_t2p_l199_7c77063e68_327
                                    value_337 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsForOfAt_289047____56f5fc81da(state, value_335, value_336, True)
                                    value_338 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsToStringChecked_134157__1e1f6b0e9d(state, value_337, True)
                                    local_t2p_l200_41909c15b8_338 = value_338
                                    value_340 = local_t2p_l153_32630c5be0_37
                                    local_t2p_l201_6cec617665_340 = value_340
                                    value_342 = state.global_vendor_cordis_src_utils_ts_t2p_module_re_41c0cdd69f
                                    value_342 = value_342._value if not value_342._state else value_342.get()
                                    value_343 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleReadImp_0de124bd2a(state, value_342, "normalizeServiceName", "normalizeServiceName", True)
                                    value_344 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                    value_345 = local_t2p_l200_41909c15b8_338
                                    value_346 = value_345
                                    value_347 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_346,))
                                    value_348 = _Cell(value_347)
                                    value_349 = _Vector([value_348], 1)
                                    local_t2p_l202_29620d5fd4_349 = _Cell(value_349)
                                    value_351 = local_t2p_l202_29620d5fd4_349
                                    value_352 = value_351
                                    value_353 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_343, value_344, value_352, "normalizeServiceName", True, True)
                                    local_t2p_l203_4e0e49947a_353 = value_353
                                    value_355 = local_t2p_l146_e0c98ecf34_5
                                    value_356 = local_t2p_l200_41909c15b8_338
                                    value_357 = value_356
                                    value_358 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_357,))
                                    value_359 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsGetKey_358758____d3e7ff3efc(state, value_355, value_358, True)
                                    local_t2p_l204_5d2babe075_359 = value_359
                                    value_361 = local_t2p_l204_5d2babe075_359
                                    value_362 = value_361.tag
                                    value_363 = value_362 == 0
                                    value_364 = value_363
                                    if not value_363:
                                        value_365 = local_t2p_l204_5d2babe075_359
                                        value_366 = value_365.tag
                                        value_367 = value_366 == 1
                                        value_364 = value_367
                                    if value_364:
                                        value_369 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_1
                                        value_368 = value_369
                                    else:
                                        value_370 = local_t2p_l204_5d2babe075_359
                                        value_368 = value_370
                                    value_371 = value_368
                                    local_t2p_l205_1523613f66_371 = value_371
                                    value_373 = local_t2p_l201_6cec617665_340
                                    value_374 = local_t2p_l203_4e0e49947a_353
                                    value_375 = local_t2p_l205_1523613f66_371
                                    value_376 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSetKeyMode_354490____2404afdcf5(state, value_373, value_374, value_375, True, True)
                                    value_377 = local_t2p_l205_1523613f66_371
                                    value_378 = value_377
                                    value_379 = value_378
                                except _Continue:
                                    pass
                                except _Break:
                                    break
                                try:
                                    value_380 = local_t2p_l198_da5bf2b888_324
                                    value_381 = local_t2p_l199_7c77063e68_327
                                    value_382 = value_381 + 1.0
                                    value_383 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsForOfNext_287520____888bf17603(state, value_380, value_382, True)
                                    local_t2p_l199_7c77063e68_327 = value_383
                                except _Continue:
                                    continue
                                except _Break:
                                    break
                        value_331()
                    except _Thrown as value_330:
                        if value_330.type_key == "_exception_e18b50ad06c684":
                            local_t2p_l206_5d7f623191_383 = _Cell(value_330.value)
                            value_385 = None
                            try:
                                try:
                                    def value_387():
                                        nonlocal local_t2p_l141_870182163f_0, local_t2p_l146_e0c98ecf34_5, local_t2p_l147_f90dc91665_6, local_t2p_l199_7c77063e68_327
                                        value_388 = local_t2p_l198_da5bf2b888_324
                                        value_389 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsForOfClose_286668____964b5bc6b7(state, value_388, True)
                                    value_387()
                                except _Thrown as value_386:
                                    if value_386.type_key == "_exception_e18b50ad06c684":
                                        local_t2p_l207_f203ca8f52_389 = _Cell(value_386.value)
                                    else:
                                        raise
                            except BaseException as value_386:
                                value_385 = value_386
                            if not isinstance(value_385, (_Exit, _Abort)):
                                try:
                                    with _Unwinding(state, value_385):
                                        pass
                                except BaseException as value_386:
                                    value_385 = value_386
                            if value_385 is not None:
                                raise value_385
                            value_391 = local_t2p_l206_5d7f623191_383._value if not local_t2p_l206_5d7f623191_383._state else local_t2p_l206_5d7f623191_383.get()
                            raise _Thrown("_exception_e18b50ad06c684", value_391, True)
                        else:
                            raise
                except BaseException as value_330:
                    value_329 = value_330
                if not isinstance(value_329, (_Exit, _Abort)):
                    try:
                        with _Unwinding(state, value_329):
                            def value_392():
                                nonlocal local_t2p_l141_870182163f_0, local_t2p_l146_e0c98ecf34_5, local_t2p_l147_f90dc91665_6, local_t2p_l199_7c77063e68_327
                                value_393 = local_t2p_l198_da5bf2b888_324
                                value_394 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsForOfClose_286668____964b5bc6b7(state, value_393, True)
                            value_392()
                    except BaseException as value_330:
                        value_329 = value_330
                if value_329 is not None:
                    raise value_329
        value_395 = local_t2p_l153_32630c5be0_37
        raise _Return(value_395)
        value_396 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        raise _Return(value_396)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_cordis_src_registry_ts_t2p_call_2_e9ebbb2670 = False
def fn_vendor_cordis_src_registry_ts_t2p_call_2_e9ebbb2670(state, local_t2p_l208_22c452a454_0, local_t2p_l209_724b6680cc_1, local_t2p_l210_0f00f135c2_2, local_t2p_l211_804722c2e7_3, local_t2p_l212_c44a312e45_4, _by_value=False):
    "Generated function: fn_vendor_cordis_src_registry_ts_t2p_call_2_e9ebbb2670"
    if not _by_value:
        local_t2p_l208_22c452a454_0 = local_t2p_l208_22c452a454_0._value if not local_t2p_l208_22c452a454_0._state else local_t2p_l208_22c452a454_0.get()
        local_t2p_l209_724b6680cc_1 = local_t2p_l209_724b6680cc_1._value if not local_t2p_l209_724b6680cc_1._state else local_t2p_l209_724b6680cc_1.get()
        local_t2p_l210_0f00f135c2_2 = local_t2p_l210_0f00f135c2_2._value if not local_t2p_l210_0f00f135c2_2._state else local_t2p_l210_0f00f135c2_2.get()
        local_t2p_l211_804722c2e7_3 = local_t2p_l211_804722c2e7_3._value if not local_t2p_l211_804722c2e7_3._state else local_t2p_l211_804722c2e7_3.get()
        local_t2p_l212_c44a312e45_4 = local_t2p_l212_c44a312e45_4._value if not local_t2p_l212_c44a312e45_4._state else local_t2p_l212_c44a312e45_4.get()
    global _linked_fn_vendor_cordis_src_registry_ts_t2p_call_2_e9ebbb2670, unit_51fda80c043a
    if not _linked_fn_vendor_cordis_src_registry_ts_t2p_call_2_e9ebbb2670:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        _linked_fn_vendor_cordis_src_registry_ts_t2p_call_2_e9ebbb2670 = True
    try:
        value_6 = local_t2p_l208_22c452a454_0
        value_7 = local_t2p_l212_c44a312e45_4
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l209_724b6680cc_1
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l210_0f00f135c2_2
        value_12 = _Cell(value_11)
        value_13 = local_t2p_l211_804722c2e7_3
        value_14 = _Cell(value_13)
        value_15 = local_t2p_l212_c44a312e45_4
        value_16 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_15, 0.0, True)
        value_17 = local_t2p_l212_c44a312e45_4
        value_18 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_17, 1.0, True)
        value_19 = fn_vendor_cordis_src_registry_ts_t2p_fn_290_b6115eec03(state, value_6, value_8, value_10, value_12, value_14, value_16, value_18, True)
        return value_19
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_cordis_src_registry_ts_t2p_method_c59d6e5fbe = False
def fn_vendor_cordis_src_registry_ts_t2p_method_c59d6e5fbe(state, local_t2p_l213_82c75efeee_0, local_t2p_l214_0cab2ba1c0_1, _by_value=False):
    "Generated function: fn_vendor_cordis_src_registry_ts_t2p_method_c59d6e5fbe"
    if not _by_value:
        local_t2p_l214_0cab2ba1c0_1 = local_t2p_l214_0cab2ba1c0_1._value if not local_t2p_l214_0cab2ba1c0_1._state else local_t2p_l214_0cab2ba1c0_1.get()
    global _linked_fn_vendor_cordis_src_registry_ts_t2p_method_c59d6e5fbe, unit_3d0c4d3b503e, unit_4d89f1d7a209, unit_d79bc5f7d0bd, unit_f27a6b9cd6f7
    if not _linked_fn_vendor_cordis_src_registry_ts_t2p_method_c59d6e5fbe:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        _linked_fn_vendor_cordis_src_registry_ts_t2p_method_c59d6e5fbe = True
    try:
        value_3 = local_t2p_l214_0cab2ba1c0_1
        local_t2p_l215_d22d0faa12_3 = value_3
        value_5 = "_counter"
        value_6 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_5,))
        local_t2p_l216_8c17a7d239_6 = value_6
        value_8 = local_t2p_l215_d22d0faa12_3
        value_9 = local_t2p_l216_8c17a7d239_6
        value_10 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsGetKey_358758____d3e7ff3efc(state, value_8, value_9, True)
        value_11 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsToNumeric_156369____e775d3e885(state, value_10, True)
        local_t2p_l217_b4ca42f6f8_11 = value_11
        value_13 = local_t2p_l217_b4ca42f6f8_11
        value_14 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsNumericStep_157564____6ce8b6abcb(state, value_13, 1.0, True)
        local_t2p_l218_d0778f7314_14 = value_14
        value_16 = local_t2p_l215_d22d0faa12_3
        value_17 = local_t2p_l216_8c17a7d239_6
        value_18 = local_t2p_l218_d0778f7314_14
        value_19 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSetKeyMode_354490____2404afdcf5(state, value_16, value_17, value_18, True, True)
        value_20 = local_t2p_l218_d0778f7314_14
        value_21 = value_20
        return value_21
        value_22 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_22
        return None
    except _Return as returned:
        return returned.value

def fn_vendor_cordis_src_registry_ts_t2p_call_8_a6b4184f0f(state, local_t2p_l219_02df5149c4_0, local_t2p_l220_e44eb8cb0e_1, local_t2p_l221_d6c300ab65_2, _by_value=False):
    "Generated function: fn_vendor_cordis_src_registry_ts_t2p_call_8_a6b4184f0f"
    if not _by_value:
        local_t2p_l219_02df5149c4_0 = local_t2p_l219_02df5149c4_0._value if not local_t2p_l219_02df5149c4_0._state else local_t2p_l219_02df5149c4_0.get()
        local_t2p_l220_e44eb8cb0e_1 = local_t2p_l220_e44eb8cb0e_1._value if not local_t2p_l220_e44eb8cb0e_1._state else local_t2p_l220_e44eb8cb0e_1.get()
    try:
        value_4 = local_t2p_l219_02df5149c4_0
        value_5 = _Cell(value_4)
        value_6 = local_t2p_l220_e44eb8cb0e_1
        value_7 = fn_vendor_cordis_src_registry_ts_t2p_method_c59d6e5fbe(state, value_5, value_6, True)
        return value_7
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_cordis_src_registry_ts_t2p_method_10c449cbae = False
def fn_vendor_cordis_src_registry_ts_t2p_method_10c449cbae(state, local_t2p_l222_6f0d581dde_0, local_t2p_l223_5ab93ccfa9_1, _by_value=False):
    "Generated function: fn_vendor_cordis_src_registry_ts_t2p_method_10c449cbae"
    if not _by_value:
        local_t2p_l223_5ab93ccfa9_1 = local_t2p_l223_5ab93ccfa9_1._value if not local_t2p_l223_5ab93ccfa9_1._state else local_t2p_l223_5ab93ccfa9_1.get()
    global _linked_fn_vendor_cordis_src_registry_ts_t2p_method_10c449cbae, unit_a3f5c78ce292, unit_d79bc5f7d0bd
    if not _linked_fn_vendor_cordis_src_registry_ts_t2p_method_10c449cbae:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_vendor_cordis_src_registry_ts_t2p_method_10c449cbae = True
    try:
        value_3 = local_t2p_l223_5ab93ccfa9_1
        value_4 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_3, "_internal", True)
        value_5 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_4, "size", True)
        return value_5
        value_6 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_6
        return None
    except _Return as returned:
        return returned.value

def fn_vendor_cordis_src_registry_ts_t2p_call_8_3e14f779b3(state, local_t2p_l224_cf6aece5de_0, local_t2p_l225_a8efe57cb0_1, local_t2p_l226_6c9e9c148d_2, _by_value=False):
    "Generated function: fn_vendor_cordis_src_registry_ts_t2p_call_8_3e14f779b3"
    if not _by_value:
        local_t2p_l224_cf6aece5de_0 = local_t2p_l224_cf6aece5de_0._value if not local_t2p_l224_cf6aece5de_0._state else local_t2p_l224_cf6aece5de_0.get()
        local_t2p_l225_a8efe57cb0_1 = local_t2p_l225_a8efe57cb0_1._value if not local_t2p_l225_a8efe57cb0_1._state else local_t2p_l225_a8efe57cb0_1.get()
    try:
        value_4 = local_t2p_l224_cf6aece5de_0
        value_5 = _Cell(value_4)
        value_6 = local_t2p_l225_a8efe57cb0_1
        value_7 = fn_vendor_cordis_src_registry_ts_t2p_method_10c449cbae(state, value_5, value_6, True)
        return value_7
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_cordis_src_registry_ts_t2p_call_v_658bd7369c = False
def fn_vendor_cordis_src_registry_ts_t2p_call_v_658bd7369c(state, local_t2p_l227_2d4d13c241_0, local_t2p_l228_6a7fb1bc94_1, local_t2p_l229_5aaa784563_2, local_t2p_l230_8e22a7c75d_3, _by_value=False):
    "Generated function: fn_vendor_cordis_src_registry_ts_t2p_call_v_658bd7369c"
    if not _by_value:
        local_t2p_l227_2d4d13c241_0 = local_t2p_l227_2d4d13c241_0._value if not local_t2p_l227_2d4d13c241_0._state else local_t2p_l227_2d4d13c241_0.get()
        local_t2p_l228_6a7fb1bc94_1 = local_t2p_l228_6a7fb1bc94_1._value if not local_t2p_l228_6a7fb1bc94_1._state else local_t2p_l228_6a7fb1bc94_1.get()
        local_t2p_l230_8e22a7c75d_3 = local_t2p_l230_8e22a7c75d_3._value if not local_t2p_l230_8e22a7c75d_3._state else local_t2p_l230_8e22a7c75d_3.get()
    global _linked_fn_vendor_cordis_src_registry_ts_t2p_call_v_658bd7369c, unit_51fda80c043a
    if not _linked_fn_vendor_cordis_src_registry_ts_t2p_call_v_658bd7369c:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        _linked_fn_vendor_cordis_src_registry_ts_t2p_call_v_658bd7369c = True
    try:
        value_5 = local_t2p_l228_6a7fb1bc94_1
        value_6 = _Cell(value_5)
        value_7 = local_t2p_l230_8e22a7c75d_3
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l227_2d4d13c241_0
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l230_8e22a7c75d_3
        value_12 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_11, 0.0, True)
        value_13 = fn_vendor_cordis_src_registry_ts_isApplicab_acf7889cbd(state, value_6, value_8, value_10, value_12, True)
        return value_13
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_cordis_src_registry_ts_t2p_method_e89c43e511 = False
def fn_vendor_cordis_src_registry_ts_t2p_method_e89c43e511(state, local_t2p_l231_a364d5672e_0, local_t2p_l232_30d45adcf1_1, local_t2p_l233_e0ea624ee3_2, _by_value=False):
    "Generated function: fn_vendor_cordis_src_registry_ts_t2p_method_e89c43e511"
    if not _by_value:
        local_t2p_l233_e0ea624ee3_2 = local_t2p_l233_e0ea624ee3_2._value if not local_t2p_l233_e0ea624ee3_2._state else local_t2p_l233_e0ea624ee3_2.get()
    global _linked_fn_vendor_cordis_src_registry_ts_t2p_method_e89c43e511, unit_73e301235121, unit_978244ecfe9e, unit_a3f5c78ce292, unit_c5fed1039dd5, unit_d79bc5f7d0bd, unit_eb829ee37b31
    if not _linked_fn_vendor_cordis_src_registry_ts_t2p_method_e89c43e511:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        _linked_fn_vendor_cordis_src_registry_ts_t2p_method_e89c43e511 = True
    try:
        value_4 = None
        try:
            try:
                value_6 = local_t2p_l233_e0ea624ee3_2
                value_7 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsTypeof_133334____fcc7812e26(state, value_6, True)
                value_8 = value_7
                value_9 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_8,))
                value_10 = "function"
                value_11 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_10,))
                value_12 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_9, value_11, True)
                value_13 = value_12
                value_14 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_13,))
                value_15 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_14, True)
                if value_15:
                    value_16 = local_t2p_l233_e0ea624ee3_2
                    raise _Return(value_16)
                else:
                    pass
                def value_17():
                    def invoke(argument0, argument1, argument2, argument3):
                        return fn_vendor_cordis_src_registry_ts_t2p_call_v_658bd7369c(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                    def clone():
                        return value_17()
                    return _Function(fn_vendor_cordis_src_registry_ts_t2p_call_v_658bd7369c, invoke, clone, state._function_code(fn_vendor_cordis_src_registry_ts_t2p_call_v_658bd7369c), (state, ))
                value_18 = value_17()
                value_19 = unit_73e301235121.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_4417b5a705(state, "vendor_cordis_src_registry_ts:338", "isApplicable", 1.0, "", True, True, value_18, True)
                value_20 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                value_21 = local_t2p_l233_e0ea624ee3_2
                value_22 = _Cell(value_21)
                value_23 = _Vector([value_22], 1)
                local_t2p_l234_99f8724dff_23 = _Cell(value_23)
                value_25 = local_t2p_l234_99f8724dff_23
                value_26 = value_25
                value_27 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_19, value_20, value_26, "isApplicable", True, True)
                value_28 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_27, True)
                if value_28:
                    value_29 = local_t2p_l233_e0ea624ee3_2
                    value_30 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_29, "apply", True)
                    raise _Return(value_30)
                else:
                    pass
            except _Thrown as value_5:
                if value_5.type_key == "_exception_e18b50ad06c684":
                    local_t2p_l235_26c22d455c_30 = _Cell(value_5.value)
                else:
                    raise
        except BaseException as value_5:
            value_4 = value_5
        if not isinstance(value_4, (_Exit, _Abort)):
            try:
                with _Unwinding(state, value_4):
                    pass
            except BaseException as value_5:
                value_4 = value_5
        if value_4 is not None:
            raise value_4
        value_32 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        raise _Return(value_32)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_cordis_src_registry_ts_t2p_call_8_f5942ecc88 = False
def fn_vendor_cordis_src_registry_ts_t2p_call_8_f5942ecc88(state, local_t2p_l236_fe30b3e5b5_0, local_t2p_l237_c486ecb3d7_1, local_t2p_l238_82cc8a8f4f_2, _by_value=False):
    "Generated function: fn_vendor_cordis_src_registry_ts_t2p_call_8_f5942ecc88"
    if not _by_value:
        local_t2p_l236_fe30b3e5b5_0 = local_t2p_l236_fe30b3e5b5_0._value if not local_t2p_l236_fe30b3e5b5_0._state else local_t2p_l236_fe30b3e5b5_0.get()
        local_t2p_l237_c486ecb3d7_1 = local_t2p_l237_c486ecb3d7_1._value if not local_t2p_l237_c486ecb3d7_1._state else local_t2p_l237_c486ecb3d7_1.get()
        local_t2p_l238_82cc8a8f4f_2 = local_t2p_l238_82cc8a8f4f_2._value if not local_t2p_l238_82cc8a8f4f_2._state else local_t2p_l238_82cc8a8f4f_2.get()
    global _linked_fn_vendor_cordis_src_registry_ts_t2p_call_8_f5942ecc88, unit_51fda80c043a
    if not _linked_fn_vendor_cordis_src_registry_ts_t2p_call_8_f5942ecc88:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        _linked_fn_vendor_cordis_src_registry_ts_t2p_call_8_f5942ecc88 = True
    try:
        value_4 = local_t2p_l236_fe30b3e5b5_0
        value_5 = _Cell(value_4)
        value_6 = local_t2p_l237_c486ecb3d7_1
        value_7 = _Cell(value_6)
        value_8 = local_t2p_l238_82cc8a8f4f_2
        value_9 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_8, 0.0, True)
        value_10 = fn_vendor_cordis_src_registry_ts_t2p_method_e89c43e511(state, value_5, value_7, value_9, True)
        return value_10
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_cordis_src_registry_ts_t2p_method_af8c7af504 = False
def fn_vendor_cordis_src_registry_ts_t2p_method_af8c7af504(state, local_t2p_l239_4a1fc9c484_0, local_t2p_l240_b2de68daa3_1, local_t2p_l241_ea025e53d8_2, _by_value=False):
    "Generated function: fn_vendor_cordis_src_registry_ts_t2p_method_af8c7af504"
    if not _by_value:
        local_t2p_l240_b2de68daa3_1 = local_t2p_l240_b2de68daa3_1._value if not local_t2p_l240_b2de68daa3_1._state else local_t2p_l240_b2de68daa3_1.get()
        local_t2p_l241_ea025e53d8_2 = local_t2p_l241_ea025e53d8_2._value if not local_t2p_l241_ea025e53d8_2._state else local_t2p_l241_ea025e53d8_2.get()
    global _linked_fn_vendor_cordis_src_registry_ts_t2p_method_af8c7af504, unit_51fda80c043a, unit_7b3fe7ddb961, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_d79bc5f7d0bd, unit_fa6768f26563
    if not _linked_fn_vendor_cordis_src_registry_ts_t2p_method_af8c7af504:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_vendor_cordis_src_registry_ts_t2p_method_af8c7af504 = True
    try:
        value_4 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "key", False, True)
        local_t2p_l242_b6edf2537f_4 = value_4
        value_6 = local_t2p_l242_b6edf2537f_4
        value_7 = local_t2p_l240_b2de68daa3_1
        local_t2p_l243_ca8ea9adc4_7 = value_7
        value_9 = local_t2p_l243_ca8ea9adc4_7
        value_10 = "resolve"
        value_11 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_10,))
        value_12 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_9, value_11, True)
        local_t2p_l244_a1c0e986e2_12 = value_12
        value_14 = local_t2p_l243_ca8ea9adc4_7
        value_15 = local_t2p_l244_a1c0e986e2_12
        value_16 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_14, value_15, True)
        local_t2p_l245_2dbae27358_16 = value_16
        value_18 = local_t2p_l245_2dbae27358_16
        value_19 = local_t2p_l243_ca8ea9adc4_7
        value_20 = local_t2p_l244_a1c0e986e2_12
        value_21 = local_t2p_l241_ea025e53d8_2
        value_22 = _Cell(value_21)
        value_23 = _Vector([value_22], 1)
        local_t2p_l246_0cb76d6b74_23 = _Cell(value_23)
        value_25 = local_t2p_l246_0cb76d6b74_23
        value_26 = value_25
        value_27 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_18, value_19, value_20, value_26, True)
        value_28 = value_27
        value_29 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_6, value_28, True)
        value_30 = local_t2p_l242_b6edf2537f_4
        value_31 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_30, True)
        local_t2p_l247_8ba40fafca_31 = value_31
        value_33 = local_t2p_l247_8ba40fafca_31
        value_34 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_33, True)
        if value_34:
            value_36 = local_t2p_l240_b2de68daa3_1
            value_37 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_36, "_internal", True)
            local_t2p_l248_babe08786a_37 = value_37
            value_39 = local_t2p_l248_babe08786a_37
            value_40 = "get"
            value_41 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_40,))
            value_42 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_39, value_41, True)
            local_t2p_l249_fdaedc4341_42 = value_42
            value_44 = local_t2p_l248_babe08786a_37
            value_45 = local_t2p_l249_fdaedc4341_42
            value_46 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_44, value_45, True)
            local_t2p_l250_56655f14ae_46 = value_46
            value_48 = local_t2p_l250_56655f14ae_46
            value_49 = local_t2p_l248_babe08786a_37
            value_50 = local_t2p_l249_fdaedc4341_42
            value_51 = local_t2p_l242_b6edf2537f_4
            value_52 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_51, True)
            value_53 = _Cell(value_52)
            value_54 = _Vector([value_53], 1)
            local_t2p_l251_ee109d0e5e_54 = _Cell(value_54)
            value_56 = local_t2p_l251_ee109d0e5e_54
            value_57 = value_56
            value_58 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_48, value_49, value_50, value_57, True)
            value_59 = value_58
            value_35 = value_59
        else:
            value_60 = local_t2p_l247_8ba40fafca_31
            value_35 = value_60
        value_61 = value_35
        return value_61
        value_62 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_62
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_cordis_src_registry_ts_t2p_call_8_5cb51755f4 = False
def fn_vendor_cordis_src_registry_ts_t2p_call_8_5cb51755f4(state, local_t2p_l252_8ef0626be3_0, local_t2p_l253_976a7ba71d_1, local_t2p_l254_9eb1c5a67d_2, _by_value=False):
    "Generated function: fn_vendor_cordis_src_registry_ts_t2p_call_8_5cb51755f4"
    if not _by_value:
        local_t2p_l252_8ef0626be3_0 = local_t2p_l252_8ef0626be3_0._value if not local_t2p_l252_8ef0626be3_0._state else local_t2p_l252_8ef0626be3_0.get()
        local_t2p_l253_976a7ba71d_1 = local_t2p_l253_976a7ba71d_1._value if not local_t2p_l253_976a7ba71d_1._state else local_t2p_l253_976a7ba71d_1.get()
        local_t2p_l254_9eb1c5a67d_2 = local_t2p_l254_9eb1c5a67d_2._value if not local_t2p_l254_9eb1c5a67d_2._state else local_t2p_l254_9eb1c5a67d_2.get()
    global _linked_fn_vendor_cordis_src_registry_ts_t2p_call_8_5cb51755f4, unit_51fda80c043a
    if not _linked_fn_vendor_cordis_src_registry_ts_t2p_call_8_5cb51755f4:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        _linked_fn_vendor_cordis_src_registry_ts_t2p_call_8_5cb51755f4 = True
    try:
        value_4 = local_t2p_l252_8ef0626be3_0
        value_5 = _Cell(value_4)
        value_6 = local_t2p_l253_976a7ba71d_1
        value_7 = local_t2p_l254_9eb1c5a67d_2
        value_8 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_7, 0.0, True)
        value_9 = fn_vendor_cordis_src_registry_ts_t2p_method_af8c7af504(state, value_5, value_6, value_8, True)
        return value_9
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_cordis_src_registry_ts_t2p_method_9561733984 = False
def fn_vendor_cordis_src_registry_ts_t2p_method_9561733984(state, local_t2p_l255_f3b5395029_0, local_t2p_l256_f6bd75e590_1, local_t2p_l257_5f50f1db47_2, _by_value=False):
    "Generated function: fn_vendor_cordis_src_registry_ts_t2p_method_9561733984"
    if not _by_value:
        local_t2p_l256_f6bd75e590_1 = local_t2p_l256_f6bd75e590_1._value if not local_t2p_l256_f6bd75e590_1._state else local_t2p_l256_f6bd75e590_1.get()
        local_t2p_l257_5f50f1db47_2 = local_t2p_l257_5f50f1db47_2._value if not local_t2p_l257_5f50f1db47_2._state else local_t2p_l257_5f50f1db47_2.get()
    global _linked_fn_vendor_cordis_src_registry_ts_t2p_method_9561733984, unit_51fda80c043a, unit_7b3fe7ddb961, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_d79bc5f7d0bd, unit_fa6768f26563
    if not _linked_fn_vendor_cordis_src_registry_ts_t2p_method_9561733984:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_vendor_cordis_src_registry_ts_t2p_method_9561733984 = True
    try:
        value_4 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "key", False, True)
        local_t2p_l258_e93f55970c_4 = value_4
        value_6 = local_t2p_l258_e93f55970c_4
        value_7 = local_t2p_l256_f6bd75e590_1
        local_t2p_l259_a965fa378c_7 = value_7
        value_9 = local_t2p_l259_a965fa378c_7
        value_10 = "resolve"
        value_11 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_10,))
        value_12 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_9, value_11, True)
        local_t2p_l260_14554628c3_12 = value_12
        value_14 = local_t2p_l259_a965fa378c_7
        value_15 = local_t2p_l260_14554628c3_12
        value_16 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_14, value_15, True)
        local_t2p_l261_2cf8e99793_16 = value_16
        value_18 = local_t2p_l261_2cf8e99793_16
        value_19 = local_t2p_l259_a965fa378c_7
        value_20 = local_t2p_l260_14554628c3_12
        value_21 = local_t2p_l257_5f50f1db47_2
        value_22 = _Cell(value_21)
        value_23 = _Vector([value_22], 1)
        local_t2p_l262_1a84a42345_23 = _Cell(value_23)
        value_25 = local_t2p_l262_1a84a42345_23
        value_26 = value_25
        value_27 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_18, value_19, value_20, value_26, True)
        value_28 = value_27
        value_29 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_6, value_28, True)
        value_30 = local_t2p_l258_e93f55970c_4
        value_31 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_30, True)
        value_32 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_31, True)
        value_33 = not (value_32)
        value_34 = value_33
        value_35 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_34,))
        value_36 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_35, True)
        value_37 = not (value_36)
        value_38 = value_37
        value_39 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_38,))
        local_t2p_l263_8a9df07565_39 = value_39
        value_41 = local_t2p_l263_8a9df07565_39
        value_42 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_41, True)
        if value_42:
            value_44 = local_t2p_l256_f6bd75e590_1
            value_45 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_44, "_internal", True)
            local_t2p_l264_f5e4a8caf5_45 = value_45
            value_47 = local_t2p_l264_f5e4a8caf5_45
            value_48 = "has"
            value_49 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_48,))
            value_50 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_47, value_49, True)
            local_t2p_l265_b22032509d_50 = value_50
            value_52 = local_t2p_l264_f5e4a8caf5_45
            value_53 = local_t2p_l265_b22032509d_50
            value_54 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_52, value_53, True)
            local_t2p_l266_fee92970db_54 = value_54
            value_56 = local_t2p_l266_fee92970db_54
            value_57 = local_t2p_l264_f5e4a8caf5_45
            value_58 = local_t2p_l265_b22032509d_50
            value_59 = local_t2p_l258_e93f55970c_4
            value_60 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_59, True)
            value_61 = _Cell(value_60)
            value_62 = _Vector([value_61], 1)
            local_t2p_l267_652bd99482_62 = _Cell(value_62)
            value_64 = local_t2p_l267_652bd99482_62
            value_65 = value_64
            value_66 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_56, value_57, value_58, value_65, True)
            value_67 = value_66
            value_43 = value_67
        else:
            value_68 = local_t2p_l263_8a9df07565_39
            value_43 = value_68
        value_69 = value_43
        return value_69
        value_70 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_70
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_cordis_src_registry_ts_t2p_call_9_6a7da09dbf = False
def fn_vendor_cordis_src_registry_ts_t2p_call_9_6a7da09dbf(state, local_t2p_l268_7121389634_0, local_t2p_l269_2fffba3d24_1, local_t2p_l270_e75ef8568a_2, _by_value=False):
    "Generated function: fn_vendor_cordis_src_registry_ts_t2p_call_9_6a7da09dbf"
    if not _by_value:
        local_t2p_l268_7121389634_0 = local_t2p_l268_7121389634_0._value if not local_t2p_l268_7121389634_0._state else local_t2p_l268_7121389634_0.get()
        local_t2p_l269_2fffba3d24_1 = local_t2p_l269_2fffba3d24_1._value if not local_t2p_l269_2fffba3d24_1._state else local_t2p_l269_2fffba3d24_1.get()
        local_t2p_l270_e75ef8568a_2 = local_t2p_l270_e75ef8568a_2._value if not local_t2p_l270_e75ef8568a_2._state else local_t2p_l270_e75ef8568a_2.get()
    global _linked_fn_vendor_cordis_src_registry_ts_t2p_call_9_6a7da09dbf, unit_51fda80c043a
    if not _linked_fn_vendor_cordis_src_registry_ts_t2p_call_9_6a7da09dbf:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        _linked_fn_vendor_cordis_src_registry_ts_t2p_call_9_6a7da09dbf = True
    try:
        value_4 = local_t2p_l268_7121389634_0
        value_5 = _Cell(value_4)
        value_6 = local_t2p_l269_2fffba3d24_1
        value_7 = local_t2p_l270_e75ef8568a_2
        value_8 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_7, 0.0, True)
        value_9 = fn_vendor_cordis_src_registry_ts_t2p_method_9561733984(state, value_5, value_6, value_8, True)
        return value_9
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_cordis_src_registry_ts_t2p_method_9eda3dd63a = False
def fn_vendor_cordis_src_registry_ts_t2p_method_9eda3dd63a(state, local_t2p_l271_bf8de92c10_0, local_t2p_l272_de3e04135b_1, local_t2p_l273_599ca134c8_2, _by_value=False):
    "Generated function: fn_vendor_cordis_src_registry_ts_t2p_method_9eda3dd63a"
    if not _by_value:
        local_t2p_l272_de3e04135b_1 = local_t2p_l272_de3e04135b_1._value if not local_t2p_l272_de3e04135b_1._state else local_t2p_l272_de3e04135b_1.get()
        local_t2p_l273_599ca134c8_2 = local_t2p_l273_599ca134c8_2._value if not local_t2p_l273_599ca134c8_2._state else local_t2p_l273_599ca134c8_2.get()
    global _linked_fn_vendor_cordis_src_registry_ts_t2p_method_9eda3dd63a, unit_3d0c4d3b503e, unit_4d89f1d7a209, unit_51fda80c043a, unit_7b3fe7ddb961, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_c5fed1039dd5, unit_d79bc5f7d0bd, unit_fa6768f26563
    if not _linked_fn_vendor_cordis_src_registry_ts_t2p_method_9eda3dd63a:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_vendor_cordis_src_registry_ts_t2p_method_9eda3dd63a = True
    try:
        value_4 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "key", False, True)
        local_t2p_l274_814c01004e_4 = value_4
        value_6 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "runtime", False, True)
        local_t2p_l275_13f950b6f8_6 = value_6
        value_8 = local_t2p_l274_814c01004e_4
        value_9 = local_t2p_l272_de3e04135b_1
        local_t2p_l276_55f02fefb6_9 = value_9
        value_11 = local_t2p_l276_55f02fefb6_9
        value_12 = "resolve"
        value_13 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_12,))
        value_14 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_11, value_13, True)
        local_t2p_l277_0aa4415d08_14 = value_14
        value_16 = local_t2p_l276_55f02fefb6_9
        value_17 = local_t2p_l277_0aa4415d08_14
        value_18 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_16, value_17, True)
        local_t2p_l278_ed361bf816_18 = value_18
        value_20 = local_t2p_l278_ed361bf816_18
        value_21 = local_t2p_l276_55f02fefb6_9
        value_22 = local_t2p_l277_0aa4415d08_14
        value_23 = local_t2p_l273_599ca134c8_2
        value_24 = _Cell(value_23)
        value_25 = _Vector([value_24], 1)
        local_t2p_l279_6d31a1df08_25 = _Cell(value_25)
        value_27 = local_t2p_l279_6d31a1df08_25
        value_28 = value_27
        value_29 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_20, value_21, value_22, value_28, True)
        value_30 = value_29
        value_31 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_8, value_30, True)
        value_32 = local_t2p_l275_13f950b6f8_6
        value_33 = local_t2p_l274_814c01004e_4
        value_34 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_33, True)
        local_t2p_l280_ccb2842d97_34 = value_34
        value_36 = local_t2p_l280_ccb2842d97_34
        value_37 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_36, True)
        if value_37:
            value_39 = local_t2p_l272_de3e04135b_1
            value_40 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_39, "_internal", True)
            local_t2p_l281_864fd093f5_40 = value_40
            value_42 = local_t2p_l281_864fd093f5_40
            value_43 = "get"
            value_44 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_43,))
            value_45 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_42, value_44, True)
            local_t2p_l282_eccd916f33_45 = value_45
            value_47 = local_t2p_l281_864fd093f5_40
            value_48 = local_t2p_l282_eccd916f33_45
            value_49 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_47, value_48, True)
            local_t2p_l283_a60f7df81f_49 = value_49
            value_51 = local_t2p_l283_a60f7df81f_49
            value_52 = local_t2p_l281_864fd093f5_40
            value_53 = local_t2p_l282_eccd916f33_45
            value_54 = local_t2p_l274_814c01004e_4
            value_55 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_54, True)
            value_56 = _Cell(value_55)
            value_57 = _Vector([value_56], 1)
            local_t2p_l284_dfa7d30a39_57 = _Cell(value_57)
            value_59 = local_t2p_l284_dfa7d30a39_57
            value_60 = value_59
            value_61 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_51, value_52, value_53, value_60, True)
            value_62 = value_61
            value_38 = value_62
        else:
            value_63 = local_t2p_l280_ccb2842d97_34
            value_38 = value_63
        value_64 = value_38
        value_65 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_32, value_64, True)
        value_66 = local_t2p_l275_13f950b6f8_6
        value_67 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_66, True)
        value_68 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_67, True)
        value_69 = not (value_68)
        value_70 = value_69
        value_71 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_70,))
        value_72 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_71, True)
        if value_72:
            value_73 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
            raise _Return(value_73)
        else:
            pass
        value_74 = local_t2p_l272_de3e04135b_1
        value_75 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_74, "_internal", True)
        local_t2p_l285_2425caa580_75 = value_75
        value_77 = local_t2p_l285_2425caa580_75
        value_78 = "delete"
        value_79 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_78,))
        value_80 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_77, value_79, True)
        local_t2p_l286_8dc26dbca8_80 = value_80
        value_82 = local_t2p_l285_2425caa580_75
        value_83 = local_t2p_l286_8dc26dbca8_80
        value_84 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_82, value_83, True)
        local_t2p_l287_01dde00aec_84 = value_84
        value_86 = local_t2p_l287_01dde00aec_84
        value_87 = local_t2p_l285_2425caa580_75
        value_88 = local_t2p_l286_8dc26dbca8_80
        value_89 = local_t2p_l274_814c01004e_4
        value_90 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_89, True)
        value_91 = _Cell(value_90)
        value_92 = _Vector([value_91], 1)
        local_t2p_l288_8122bdc4d3_92 = _Cell(value_92)
        value_94 = local_t2p_l288_8122bdc4d3_92
        value_95 = value_94
        value_96 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_86, value_87, value_88, value_95, True)
        value_97 = value_96
        value_98 = local_t2p_l275_13f950b6f8_6
        value_99 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_98, True)
        value_100 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_99, "fibers", True)
        value_101 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsForOfStart_284206____aeeee07127(state, value_100, True)
        local_t2p_l289_4cb4af9464_101 = value_101
        value_103 = local_t2p_l289_4cb4af9464_101
        value_104 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsForOfNext_287520____888bf17603(state, value_103, 0.0, True)
        local_t2p_l290_3751000242_104 = value_104
        value_106 = None
        try:
            try:
                while True:
                    value_108 = local_t2p_l290_3751000242_104
                    value_109 = value_108 >= 0.0
                    value_110 = value_109
                    if not value_110:
                        break
                    try:
                        def value_111():
                            nonlocal local_t2p_l272_de3e04135b_1, local_t2p_l273_599ca134c8_2, local_t2p_l290_3751000242_104
                            value_112 = local_t2p_l289_4cb4af9464_101
                            value_113 = local_t2p_l290_3751000242_104
                            value_114 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsForOfAt_289047____56f5fc81da(state, value_112, value_113, True)
                            local_t2p_l291_5809a249c8_114 = value_114
                            value_116 = local_t2p_l291_5809a249c8_114
                            local_t2p_l292_88a9b18506_116 = value_116
                            value_118 = local_t2p_l292_88a9b18506_116
                            value_119 = "dispose"
                            value_120 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_119,))
                            value_121 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_118, value_120, True)
                            local_t2p_l293_f687b2b006_121 = value_121
                            value_123 = local_t2p_l292_88a9b18506_116
                            value_124 = local_t2p_l293_f687b2b006_121
                            value_125 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_123, value_124, True)
                            local_t2p_l294_45012bf809_125 = value_125
                            value_127 = local_t2p_l294_45012bf809_125
                            value_128 = local_t2p_l292_88a9b18506_116
                            value_129 = local_t2p_l293_f687b2b006_121
                            value_130 = _Vector([], 0)
                            local_t2p_l295_2000fa4f39_130 = _Cell(value_130)
                            value_132 = local_t2p_l295_2000fa4f39_130
                            value_133 = value_132
                            value_134 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_127, value_128, value_129, value_133, True)
                            value_135 = value_134
                        value_111()
                    except _Continue:
                        pass
                    except _Break:
                        break
                    try:
                        def value_136():
                            nonlocal local_t2p_l272_de3e04135b_1, local_t2p_l273_599ca134c8_2, local_t2p_l290_3751000242_104
                            value_137 = local_t2p_l289_4cb4af9464_101
                            value_138 = local_t2p_l290_3751000242_104
                            value_139 = value_138 + 1.0
                            value_140 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsForOfNext_287520____888bf17603(state, value_137, value_139, True)
                            local_t2p_l290_3751000242_104 = value_140
                        value_136()
                    except _Continue:
                        continue
                    except _Break:
                        break
            except _Thrown as value_107:
                if value_107.type_key == "_exception_e18b50ad06c684":
                    local_t2p_l296_e9b6d1fa5b_140 = _Cell(value_107.value)
                    value_142 = None
                    try:
                        try:
                            def value_144():
                                nonlocal local_t2p_l272_de3e04135b_1, local_t2p_l273_599ca134c8_2, local_t2p_l290_3751000242_104
                                value_145 = local_t2p_l289_4cb4af9464_101
                                value_146 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsForOfClose_286668____964b5bc6b7(state, value_145, True)
                            value_144()
                        except _Thrown as value_143:
                            if value_143.type_key == "_exception_e18b50ad06c684":
                                local_t2p_l297_2848b409cc_146 = _Cell(value_143.value)
                            else:
                                raise
                    except BaseException as value_143:
                        value_142 = value_143
                    if not isinstance(value_142, (_Exit, _Abort)):
                        try:
                            with _Unwinding(state, value_142):
                                pass
                        except BaseException as value_143:
                            value_142 = value_143
                    if value_142 is not None:
                        raise value_142
                    value_148 = local_t2p_l296_e9b6d1fa5b_140._value if not local_t2p_l296_e9b6d1fa5b_140._state else local_t2p_l296_e9b6d1fa5b_140.get()
                    raise _Thrown("_exception_e18b50ad06c684", value_148, True)
                else:
                    raise
        except BaseException as value_107:
            value_106 = value_107
        if not isinstance(value_106, (_Exit, _Abort)):
            try:
                with _Unwinding(state, value_106):
                    value_149 = local_t2p_l289_4cb4af9464_101
                    value_150 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsForOfClose_286668____964b5bc6b7(state, value_149, True)
            except BaseException as value_107:
                value_106 = value_107
        if value_106 is not None:
            raise value_106
        value_151 = local_t2p_l275_13f950b6f8_6
        value_152 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_151, True)
        raise _Return(value_152)
        value_153 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        raise _Return(value_153)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_cordis_src_registry_ts_t2p_call_9_c22e5eac9a = False
def fn_vendor_cordis_src_registry_ts_t2p_call_9_c22e5eac9a(state, local_t2p_l298_485020c907_0, local_t2p_l299_75376850f1_1, local_t2p_l300_5837fcac6d_2, _by_value=False):
    "Generated function: fn_vendor_cordis_src_registry_ts_t2p_call_9_c22e5eac9a"
    if not _by_value:
        local_t2p_l298_485020c907_0 = local_t2p_l298_485020c907_0._value if not local_t2p_l298_485020c907_0._state else local_t2p_l298_485020c907_0.get()
        local_t2p_l299_75376850f1_1 = local_t2p_l299_75376850f1_1._value if not local_t2p_l299_75376850f1_1._state else local_t2p_l299_75376850f1_1.get()
        local_t2p_l300_5837fcac6d_2 = local_t2p_l300_5837fcac6d_2._value if not local_t2p_l300_5837fcac6d_2._state else local_t2p_l300_5837fcac6d_2.get()
    global _linked_fn_vendor_cordis_src_registry_ts_t2p_call_9_c22e5eac9a, unit_51fda80c043a
    if not _linked_fn_vendor_cordis_src_registry_ts_t2p_call_9_c22e5eac9a:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        _linked_fn_vendor_cordis_src_registry_ts_t2p_call_9_c22e5eac9a = True
    try:
        value_4 = local_t2p_l298_485020c907_0
        value_5 = _Cell(value_4)
        value_6 = local_t2p_l299_75376850f1_1
        value_7 = local_t2p_l300_5837fcac6d_2
        value_8 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_7, 0.0, True)
        value_9 = fn_vendor_cordis_src_registry_ts_t2p_method_9eda3dd63a(state, value_5, value_6, value_8, True)
        return value_9
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_cordis_src_registry_ts_t2p_method_bcf3c51bcd = False
def fn_vendor_cordis_src_registry_ts_t2p_method_bcf3c51bcd(state, local_t2p_l301_ffbfeb1fe0_0, local_t2p_l302_10e8864d93_1, _by_value=False):
    "Generated function: fn_vendor_cordis_src_registry_ts_t2p_method_bcf3c51bcd"
    if not _by_value:
        local_t2p_l302_10e8864d93_1 = local_t2p_l302_10e8864d93_1._value if not local_t2p_l302_10e8864d93_1._state else local_t2p_l302_10e8864d93_1.get()
    global _linked_fn_vendor_cordis_src_registry_ts_t2p_method_bcf3c51bcd, unit_51fda80c043a, unit_7b3fe7ddb961, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_d79bc5f7d0bd
    if not _linked_fn_vendor_cordis_src_registry_ts_t2p_method_bcf3c51bcd:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_vendor_cordis_src_registry_ts_t2p_method_bcf3c51bcd = True
    try:
        value_3 = local_t2p_l302_10e8864d93_1
        value_4 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_3, "_internal", True)
        local_t2p_l303_3e82642130_4 = value_4
        value_6 = local_t2p_l303_3e82642130_4
        value_7 = "keys"
        value_8 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_7,))
        value_9 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_6, value_8, True)
        local_t2p_l304_f7bf752b09_9 = value_9
        value_11 = local_t2p_l303_3e82642130_4
        value_12 = local_t2p_l304_f7bf752b09_9
        value_13 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_11, value_12, True)
        local_t2p_l305_b60955803d_13 = value_13
        value_15 = local_t2p_l305_b60955803d_13
        value_16 = local_t2p_l303_3e82642130_4
        value_17 = local_t2p_l304_f7bf752b09_9
        value_18 = _Vector([], 0)
        local_t2p_l306_e215249c92_18 = _Cell(value_18)
        value_20 = local_t2p_l306_e215249c92_18
        value_21 = value_20
        value_22 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_15, value_16, value_17, value_21, True)
        value_23 = value_22
        return value_23
        value_24 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_24
        return None
    except _Return as returned:
        return returned.value

def fn_vendor_cordis_src_registry_ts_t2p_call_9_3fdc5b6532(state, local_t2p_l307_165bfd6498_0, local_t2p_l308_3e54626ab3_1, local_t2p_l309_1a90556cb8_2, _by_value=False):
    "Generated function: fn_vendor_cordis_src_registry_ts_t2p_call_9_3fdc5b6532"
    if not _by_value:
        local_t2p_l307_165bfd6498_0 = local_t2p_l307_165bfd6498_0._value if not local_t2p_l307_165bfd6498_0._state else local_t2p_l307_165bfd6498_0.get()
        local_t2p_l308_3e54626ab3_1 = local_t2p_l308_3e54626ab3_1._value if not local_t2p_l308_3e54626ab3_1._state else local_t2p_l308_3e54626ab3_1.get()
    try:
        value_4 = local_t2p_l307_165bfd6498_0
        value_5 = _Cell(value_4)
        value_6 = local_t2p_l308_3e54626ab3_1
        value_7 = fn_vendor_cordis_src_registry_ts_t2p_method_bcf3c51bcd(state, value_5, value_6, True)
        return value_7
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_cordis_src_registry_ts_t2p_method_6b530e4cec = False
def fn_vendor_cordis_src_registry_ts_t2p_method_6b530e4cec(state, local_t2p_l310_3975a271aa_0, local_t2p_l311_53ad2dc0e0_1, _by_value=False):
    "Generated function: fn_vendor_cordis_src_registry_ts_t2p_method_6b530e4cec"
    if not _by_value:
        local_t2p_l311_53ad2dc0e0_1 = local_t2p_l311_53ad2dc0e0_1._value if not local_t2p_l311_53ad2dc0e0_1._state else local_t2p_l311_53ad2dc0e0_1.get()
    global _linked_fn_vendor_cordis_src_registry_ts_t2p_method_6b530e4cec, unit_51fda80c043a, unit_7b3fe7ddb961, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_d79bc5f7d0bd
    if not _linked_fn_vendor_cordis_src_registry_ts_t2p_method_6b530e4cec:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_vendor_cordis_src_registry_ts_t2p_method_6b530e4cec = True
    try:
        value_3 = local_t2p_l311_53ad2dc0e0_1
        value_4 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_3, "_internal", True)
        local_t2p_l312_ab6f8b126c_4 = value_4
        value_6 = local_t2p_l312_ab6f8b126c_4
        value_7 = "values"
        value_8 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_7,))
        value_9 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_6, value_8, True)
        local_t2p_l313_f74b5ddcdd_9 = value_9
        value_11 = local_t2p_l312_ab6f8b126c_4
        value_12 = local_t2p_l313_f74b5ddcdd_9
        value_13 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_11, value_12, True)
        local_t2p_l314_1c638b37ab_13 = value_13
        value_15 = local_t2p_l314_1c638b37ab_13
        value_16 = local_t2p_l312_ab6f8b126c_4
        value_17 = local_t2p_l313_f74b5ddcdd_9
        value_18 = _Vector([], 0)
        local_t2p_l315_124c45f2b1_18 = _Cell(value_18)
        value_20 = local_t2p_l315_124c45f2b1_18
        value_21 = value_20
        value_22 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_15, value_16, value_17, value_21, True)
        value_23 = value_22
        return value_23
        value_24 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_24
        return None
    except _Return as returned:
        return returned.value

def fn_vendor_cordis_src_registry_ts_t2p_call_9_9ba4e6b2b7(state, local_t2p_l316_152145f1e3_0, local_t2p_l317_421895d534_1, local_t2p_l318_9016ab678c_2, _by_value=False):
    "Generated function: fn_vendor_cordis_src_registry_ts_t2p_call_9_9ba4e6b2b7"
    if not _by_value:
        local_t2p_l316_152145f1e3_0 = local_t2p_l316_152145f1e3_0._value if not local_t2p_l316_152145f1e3_0._state else local_t2p_l316_152145f1e3_0.get()
        local_t2p_l317_421895d534_1 = local_t2p_l317_421895d534_1._value if not local_t2p_l317_421895d534_1._state else local_t2p_l317_421895d534_1.get()
    try:
        value_4 = local_t2p_l316_152145f1e3_0
        value_5 = _Cell(value_4)
        value_6 = local_t2p_l317_421895d534_1
        value_7 = fn_vendor_cordis_src_registry_ts_t2p_method_6b530e4cec(state, value_5, value_6, True)
        return value_7
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_cordis_src_registry_ts_t2p_method_f244b0681f = False
def fn_vendor_cordis_src_registry_ts_t2p_method_f244b0681f(state, local_t2p_l319_55f9447d0a_0, local_t2p_l320_011cf9de93_1, _by_value=False):
    "Generated function: fn_vendor_cordis_src_registry_ts_t2p_method_f244b0681f"
    if not _by_value:
        local_t2p_l320_011cf9de93_1 = local_t2p_l320_011cf9de93_1._value if not local_t2p_l320_011cf9de93_1._state else local_t2p_l320_011cf9de93_1.get()
    global _linked_fn_vendor_cordis_src_registry_ts_t2p_method_f244b0681f, unit_51fda80c043a, unit_7b3fe7ddb961, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_d79bc5f7d0bd
    if not _linked_fn_vendor_cordis_src_registry_ts_t2p_method_f244b0681f:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_vendor_cordis_src_registry_ts_t2p_method_f244b0681f = True
    try:
        value_3 = local_t2p_l320_011cf9de93_1
        value_4 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_3, "_internal", True)
        local_t2p_l321_fbd27d887b_4 = value_4
        value_6 = local_t2p_l321_fbd27d887b_4
        value_7 = "entries"
        value_8 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_7,))
        value_9 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_6, value_8, True)
        local_t2p_l322_de35ee4485_9 = value_9
        value_11 = local_t2p_l321_fbd27d887b_4
        value_12 = local_t2p_l322_de35ee4485_9
        value_13 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_11, value_12, True)
        local_t2p_l323_ed570822ba_13 = value_13
        value_15 = local_t2p_l323_ed570822ba_13
        value_16 = local_t2p_l321_fbd27d887b_4
        value_17 = local_t2p_l322_de35ee4485_9
        value_18 = _Vector([], 0)
        local_t2p_l324_b4cf9a5979_18 = _Cell(value_18)
        value_20 = local_t2p_l324_b4cf9a5979_18
        value_21 = value_20
        value_22 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_15, value_16, value_17, value_21, True)
        value_23 = value_22
        return value_23
        value_24 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_24
        return None
    except _Return as returned:
        return returned.value

def fn_vendor_cordis_src_registry_ts_t2p_call_1_37d2cbf12d(state, local_t2p_l325_70cef00322_0, local_t2p_l326_c078a6d1d4_1, local_t2p_l327_e6eb69a503_2, _by_value=False):
    "Generated function: fn_vendor_cordis_src_registry_ts_t2p_call_1_37d2cbf12d"
    if not _by_value:
        local_t2p_l325_70cef00322_0 = local_t2p_l325_70cef00322_0._value if not local_t2p_l325_70cef00322_0._state else local_t2p_l325_70cef00322_0.get()
        local_t2p_l326_c078a6d1d4_1 = local_t2p_l326_c078a6d1d4_1._value if not local_t2p_l326_c078a6d1d4_1._state else local_t2p_l326_c078a6d1d4_1.get()
    try:
        value_4 = local_t2p_l325_70cef00322_0
        value_5 = _Cell(value_4)
        value_6 = local_t2p_l326_c078a6d1d4_1
        value_7 = fn_vendor_cordis_src_registry_ts_t2p_method_f244b0681f(state, value_5, value_6, True)
        return value_7
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_cordis_src_registry_ts_t2p_method_4075b47994 = False
def fn_vendor_cordis_src_registry_ts_t2p_method_4075b47994(state, local_t2p_l328_670452ffce_0, local_t2p_l329_66e44cccec_1, local_t2p_l330_a7a556d2e6_2, _by_value=False):
    "Generated function: fn_vendor_cordis_src_registry_ts_t2p_method_4075b47994"
    if not _by_value:
        local_t2p_l329_66e44cccec_1 = local_t2p_l329_66e44cccec_1._value if not local_t2p_l329_66e44cccec_1._state else local_t2p_l329_66e44cccec_1.get()
        local_t2p_l330_a7a556d2e6_2 = local_t2p_l330_a7a556d2e6_2._value if not local_t2p_l330_a7a556d2e6_2._state else local_t2p_l330_a7a556d2e6_2.get()
    global _linked_fn_vendor_cordis_src_registry_ts_t2p_method_4075b47994, unit_51fda80c043a, unit_7b3fe7ddb961, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_d79bc5f7d0bd
    if not _linked_fn_vendor_cordis_src_registry_ts_t2p_method_4075b47994:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_vendor_cordis_src_registry_ts_t2p_method_4075b47994 = True
    try:
        value_4 = local_t2p_l329_66e44cccec_1
        value_5 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_4, "_internal", True)
        local_t2p_l331_04a0b96ad3_5 = value_5
        value_7 = local_t2p_l331_04a0b96ad3_5
        value_8 = "forEach"
        value_9 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_8,))
        value_10 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_7, value_9, True)
        local_t2p_l332_2e8e5cea2c_10 = value_10
        value_12 = local_t2p_l331_04a0b96ad3_5
        value_13 = local_t2p_l332_2e8e5cea2c_10
        value_14 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_12, value_13, True)
        local_t2p_l333_c4a0bbdee7_14 = value_14
        value_16 = local_t2p_l333_c4a0bbdee7_14
        value_17 = local_t2p_l331_04a0b96ad3_5
        value_18 = local_t2p_l332_2e8e5cea2c_10
        value_19 = local_t2p_l330_a7a556d2e6_2
        value_20 = _Cell(value_19)
        value_21 = _Vector([value_20], 1)
        local_t2p_l334_b526001ead_21 = _Cell(value_21)
        value_23 = local_t2p_l334_b526001ead_21
        value_24 = value_23
        value_25 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_16, value_17, value_18, value_24, True)
        value_26 = value_25
        return value_26
        value_27 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_27
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_cordis_src_registry_ts_t2p_call_1_b67985feaa = False
def fn_vendor_cordis_src_registry_ts_t2p_call_1_b67985feaa(state, local_t2p_l335_a902c26e78_0, local_t2p_l336_38fbb941ca_1, local_t2p_l337_e2a8cb9c5b_2, _by_value=False):
    "Generated function: fn_vendor_cordis_src_registry_ts_t2p_call_1_b67985feaa"
    if not _by_value:
        local_t2p_l335_a902c26e78_0 = local_t2p_l335_a902c26e78_0._value if not local_t2p_l335_a902c26e78_0._state else local_t2p_l335_a902c26e78_0.get()
        local_t2p_l336_38fbb941ca_1 = local_t2p_l336_38fbb941ca_1._value if not local_t2p_l336_38fbb941ca_1._state else local_t2p_l336_38fbb941ca_1.get()
        local_t2p_l337_e2a8cb9c5b_2 = local_t2p_l337_e2a8cb9c5b_2._value if not local_t2p_l337_e2a8cb9c5b_2._state else local_t2p_l337_e2a8cb9c5b_2.get()
    global _linked_fn_vendor_cordis_src_registry_ts_t2p_call_1_b67985feaa, unit_51fda80c043a
    if not _linked_fn_vendor_cordis_src_registry_ts_t2p_call_1_b67985feaa:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        _linked_fn_vendor_cordis_src_registry_ts_t2p_call_1_b67985feaa = True
    try:
        value_4 = local_t2p_l335_a902c26e78_0
        value_5 = _Cell(value_4)
        value_6 = local_t2p_l336_38fbb941ca_1
        value_7 = local_t2p_l337_e2a8cb9c5b_2
        value_8 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_7, 0.0, True)
        value_9 = fn_vendor_cordis_src_registry_ts_t2p_method_4075b47994(state, value_5, value_6, value_8, True)
        return value_9
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_cordis_src_registry_ts_t2p_method_fd2f343f0b = False
def fn_vendor_cordis_src_registry_ts_t2p_method_fd2f343f0b(state, local_t2p_l338_73e917c1d2_0, local_t2p_l339_697156627f_1, local_t2p_l340_8671252379_2, local_t2p_l341_e05c5baa67_3, _by_value=False):
    "Generated function: fn_vendor_cordis_src_registry_ts_t2p_method_fd2f343f0b"
    if not _by_value:
        local_t2p_l339_697156627f_1 = local_t2p_l339_697156627f_1._value if not local_t2p_l339_697156627f_1._state else local_t2p_l339_697156627f_1.get()
        local_t2p_l340_8671252379_2 = local_t2p_l340_8671252379_2._value if not local_t2p_l340_8671252379_2._state else local_t2p_l340_8671252379_2.get()
        local_t2p_l341_e05c5baa67_3 = local_t2p_l341_e05c5baa67_3._value if not local_t2p_l341_e05c5baa67_3._state else local_t2p_l341_e05c5baa67_3.get()
    global _linked_fn_vendor_cordis_src_registry_ts_t2p_method_fd2f343f0b, unit_232313f05355, unit_51fda80c043a, unit_7b3fe7ddb961, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_d79bc5f7d0bd
    if not _linked_fn_vendor_cordis_src_registry_ts_t2p_method_fd2f343f0b:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_vendor_cordis_src_registry_ts_t2p_method_fd2f343f0b = True
    try:
        value_5 = local_t2p_l339_697156627f_1
        local_t2p_l342_b343c6b969_5 = value_5
        value_7 = local_t2p_l342_b343c6b969_5
        value_8 = "use"
        value_9 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_8,))
        value_10 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_7, value_9, True)
        local_t2p_l343_a5205c3b57_10 = value_10
        value_12 = local_t2p_l342_b343c6b969_5
        value_13 = local_t2p_l343_a5205c3b57_10
        value_14 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_12, value_13, True)
        local_t2p_l344_14dfc5db96_14 = value_14
        value_16 = local_t2p_l344_14dfc5db96_14
        value_17 = local_t2p_l342_b343c6b969_5
        value_18 = local_t2p_l343_a5205c3b57_10
        value_19 = unit_232313f05355.fn_t2p_rt_core_ts_jsObjectNew_21134____b62172c965(state)
        local_t2p_l345_3f7dd99a61_19 = value_19
        value_21 = local_t2p_l345_3f7dd99a61_19
        value_22 = local_t2p_l340_8671252379_2
        value_23 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_21, "inject", value_22, True)
        value_24 = local_t2p_l345_3f7dd99a61_19
        value_25 = local_t2p_l341_e05c5baa67_3
        value_26 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_24, "apply", value_25, True)
        value_27 = local_t2p_l345_3f7dd99a61_19
        value_28 = local_t2p_l341_e05c5baa67_3
        value_29 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_28, "name", True)
        value_30 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_27, "name", value_29, True)
        value_31 = local_t2p_l345_3f7dd99a61_19
        value_32 = value_31
        value_33 = _Cell(value_32)
        value_34 = _Vector([value_33], 1)
        local_t2p_l346_6915abd1f2_34 = _Cell(value_34)
        value_36 = local_t2p_l346_6915abd1f2_34
        value_37 = value_36
        value_38 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_16, value_17, value_18, value_37, True)
        value_39 = value_38
        return value_39
        value_40 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_40
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_cordis_src_registry_ts_t2p_call_1_5208fcd884 = False
def fn_vendor_cordis_src_registry_ts_t2p_call_1_5208fcd884(state, local_t2p_l347_8684e3be51_0, local_t2p_l348_5ae7dcd2e8_1, local_t2p_l349_5e2d6d5316_2, _by_value=False):
    "Generated function: fn_vendor_cordis_src_registry_ts_t2p_call_1_5208fcd884"
    if not _by_value:
        local_t2p_l347_8684e3be51_0 = local_t2p_l347_8684e3be51_0._value if not local_t2p_l347_8684e3be51_0._state else local_t2p_l347_8684e3be51_0.get()
        local_t2p_l348_5ae7dcd2e8_1 = local_t2p_l348_5ae7dcd2e8_1._value if not local_t2p_l348_5ae7dcd2e8_1._state else local_t2p_l348_5ae7dcd2e8_1.get()
        local_t2p_l349_5e2d6d5316_2 = local_t2p_l349_5e2d6d5316_2._value if not local_t2p_l349_5e2d6d5316_2._state else local_t2p_l349_5e2d6d5316_2.get()
    global _linked_fn_vendor_cordis_src_registry_ts_t2p_call_1_5208fcd884, unit_51fda80c043a
    if not _linked_fn_vendor_cordis_src_registry_ts_t2p_call_1_5208fcd884:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        _linked_fn_vendor_cordis_src_registry_ts_t2p_call_1_5208fcd884 = True
    try:
        value_4 = local_t2p_l347_8684e3be51_0
        value_5 = _Cell(value_4)
        value_6 = local_t2p_l348_5ae7dcd2e8_1
        value_7 = local_t2p_l349_5e2d6d5316_2
        value_8 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_7, 0.0, True)
        value_9 = local_t2p_l349_5e2d6d5316_2
        value_10 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_9, 1.0, True)
        value_11 = fn_vendor_cordis_src_registry_ts_t2p_method_fd2f343f0b(state, value_5, value_6, value_8, value_10, True)
        return value_11
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_cordis_src_registry_ts_t2p_fn_121_866a39f1f9 = False
def fn_vendor_cordis_src_registry_ts_t2p_fn_121_866a39f1f9(state, local_t2p_l350_8dda48208b_0, local_t2p_l351_b2d5fd1391_1, local_t2p_l352_a99d0414e6_2, local_t2p_l353_e7ab0aad91_3, local_t2p_l354_3cc7795cc5_4, local_t2p_l355_f589554cb5_5, local_t2p_l356_bd67c8ae33_6, _by_value=False):
    "Generated function: fn_vendor_cordis_src_registry_ts_t2p_fn_121_866a39f1f9"
    if not _by_value:
        local_t2p_l351_b2d5fd1391_1 = local_t2p_l351_b2d5fd1391_1._value if not local_t2p_l351_b2d5fd1391_1._state else local_t2p_l351_b2d5fd1391_1.get()
        local_t2p_l355_f589554cb5_5 = local_t2p_l355_f589554cb5_5._value if not local_t2p_l355_f589554cb5_5._state else local_t2p_l355_f589554cb5_5.get()
        local_t2p_l356_bd67c8ae33_6 = local_t2p_l356_bd67c8ae33_6._value if not local_t2p_l356_bd67c8ae33_6._state else local_t2p_l356_bd67c8ae33_6.get()
    global _linked_fn_vendor_cordis_src_registry_ts_t2p_fn_121_866a39f1f9, unit_51fda80c043a, unit_7b3fe7ddb961, unit_a28d0c353178, unit_ac2a4879f67a, unit_d79bc5f7d0bd
    if not _linked_fn_vendor_cordis_src_registry_ts_t2p_fn_121_866a39f1f9:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_vendor_cordis_src_registry_ts_t2p_fn_121_866a39f1f9 = True
    try:
        value_8 = local_t2p_l351_b2d5fd1391_1
        value_9 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_8, True)
        local_t2p_l357_942e417ea2_9 = value_9
        value_11 = local_t2p_l357_942e417ea2_9
        value_12 = "await"
        value_13 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_12,))
        value_14 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_11, value_13, True)
        local_t2p_l358_0a0b7adb78_14 = value_14
        value_16 = local_t2p_l357_942e417ea2_9
        value_17 = local_t2p_l358_0a0b7adb78_14
        value_18 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_16, value_17, True)
        local_t2p_l359_4d42653e51_18 = value_18
        value_20 = local_t2p_l359_4d42653e51_18
        value_21 = local_t2p_l357_942e417ea2_9
        value_22 = local_t2p_l358_0a0b7adb78_14
        value_23 = _Vector([], 0)
        local_t2p_l360_0fb3d2e78f_23 = _Cell(value_23)
        value_25 = local_t2p_l360_0fb3d2e78f_23
        value_26 = value_25
        value_27 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_20, value_21, value_22, value_26, True)
        value_28 = value_27
        local_t2p_l361_5f6d7b4964_28 = value_28
        value_30 = local_t2p_l361_5f6d7b4964_28
        value_31 = "then"
        value_32 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_31,))
        value_33 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_30, value_32, True)
        local_t2p_l362_879b73cb89_33 = value_33
        value_35 = local_t2p_l361_5f6d7b4964_28
        value_36 = local_t2p_l362_879b73cb89_33
        value_37 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_35, value_36, True)
        local_t2p_l363_609a962c3d_37 = value_37
        value_39 = local_t2p_l363_609a962c3d_37
        value_40 = local_t2p_l361_5f6d7b4964_28
        value_41 = local_t2p_l362_879b73cb89_33
        value_42 = local_t2p_l355_f589554cb5_5
        value_43 = _Cell(value_42)
        value_44 = local_t2p_l356_bd67c8ae33_6
        value_45 = _Cell(value_44)
        value_46 = _Vector([value_43, value_45], 2)
        local_t2p_l364_986e6144f4_46 = _Cell(value_46)
        value_48 = local_t2p_l364_986e6144f4_46
        value_49 = value_48
        value_50 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_39, value_40, value_41, value_49, True)
        value_51 = value_50
        return value_51
        value_52 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_52
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_cordis_src_registry_ts_t2p_call_1_aa7da80328 = False
def fn_vendor_cordis_src_registry_ts_t2p_call_1_aa7da80328(state, local_t2p_l365_dc11485d25_0, local_t2p_l366_a68c10f84e_1, local_t2p_l367_14d9630820_2, local_t2p_l368_362cc58a57_3, local_t2p_l369_94f30f14f9_4, local_t2p_l370_2b87c65c33_5, _by_value=False):
    "Generated function: fn_vendor_cordis_src_registry_ts_t2p_call_1_aa7da80328"
    if not _by_value:
        local_t2p_l365_dc11485d25_0 = local_t2p_l365_dc11485d25_0._value if not local_t2p_l365_dc11485d25_0._state else local_t2p_l365_dc11485d25_0.get()
        local_t2p_l366_a68c10f84e_1 = local_t2p_l366_a68c10f84e_1._value if not local_t2p_l366_a68c10f84e_1._state else local_t2p_l366_a68c10f84e_1.get()
        local_t2p_l367_14d9630820_2 = local_t2p_l367_14d9630820_2._value if not local_t2p_l367_14d9630820_2._state else local_t2p_l367_14d9630820_2.get()
        local_t2p_l368_362cc58a57_3 = local_t2p_l368_362cc58a57_3._value if not local_t2p_l368_362cc58a57_3._state else local_t2p_l368_362cc58a57_3.get()
        local_t2p_l370_2b87c65c33_5 = local_t2p_l370_2b87c65c33_5._value if not local_t2p_l370_2b87c65c33_5._state else local_t2p_l370_2b87c65c33_5.get()
    global _linked_fn_vendor_cordis_src_registry_ts_t2p_call_1_aa7da80328, unit_51fda80c043a
    if not _linked_fn_vendor_cordis_src_registry_ts_t2p_call_1_aa7da80328:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        _linked_fn_vendor_cordis_src_registry_ts_t2p_call_1_aa7da80328 = True
    try:
        value_7 = local_t2p_l365_dc11485d25_0
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l366_a68c10f84e_1
        value_10 = local_t2p_l370_2b87c65c33_5
        value_11 = _Cell(value_10)
        value_12 = local_t2p_l367_14d9630820_2
        value_13 = _Cell(value_12)
        value_14 = local_t2p_l368_362cc58a57_3
        value_15 = _Cell(value_14)
        value_16 = local_t2p_l370_2b87c65c33_5
        value_17 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_16, 0.0, True)
        value_18 = local_t2p_l370_2b87c65c33_5
        value_19 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_18, 1.0, True)
        value_20 = fn_vendor_cordis_src_registry_ts_t2p_fn_121_866a39f1f9(state, value_8, value_9, value_11, value_13, value_15, value_17, value_19, True)
        return value_20
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_cordis_src_registry_ts_t2p_method_614d5ba3cc = False
def fn_vendor_cordis_src_registry_ts_t2p_method_614d5ba3cc(state, local_t2p_l371_6ecd3c440e_0, local_t2p_l372_e9c71ca793_1, local_t2p_l373_fd1ef3ff75_2, local_t2p_l374_9ec5c4477e_3, local_t2p_l375_d66d67585e_4, _by_value=False):
    "Generated function: fn_vendor_cordis_src_registry_ts_t2p_method_614d5ba3cc"
    if not _by_value:
        local_t2p_l371_6ecd3c440e_0 = local_t2p_l371_6ecd3c440e_0._value if not local_t2p_l371_6ecd3c440e_0._state else local_t2p_l371_6ecd3c440e_0.get()
        local_t2p_l372_e9c71ca793_1 = local_t2p_l372_e9c71ca793_1._value if not local_t2p_l372_e9c71ca793_1._state else local_t2p_l372_e9c71ca793_1.get()
        local_t2p_l373_fd1ef3ff75_2 = local_t2p_l373_fd1ef3ff75_2._value if not local_t2p_l373_fd1ef3ff75_2._state else local_t2p_l373_fd1ef3ff75_2.get()
        local_t2p_l374_9ec5c4477e_3 = local_t2p_l374_9ec5c4477e_3._value if not local_t2p_l374_9ec5c4477e_3._state else local_t2p_l374_9ec5c4477e_3.get()
        local_t2p_l375_d66d67585e_4 = local_t2p_l375_d66d67585e_4._value if not local_t2p_l375_d66d67585e_4._state else local_t2p_l375_d66d67585e_4.get()
    global _linked_fn_vendor_cordis_src_registry_ts_t2p_method_614d5ba3cc, unit_232313f05355, unit_4d89f1d7a209, unit_51fda80c043a, unit_5b13a77dc822, unit_5f1acd6a945c, unit_73e301235121, unit_7b3fe7ddb961, unit_978244ecfe9e, unit_9cf40e83cb9a, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_adc6ddd27694, unit_c5fed1039dd5, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_fa6768f26563
    if not _linked_fn_vendor_cordis_src_registry_ts_t2p_method_614d5ba3cc:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from harness._translated.units.vendor.cordis.src import utils_462e68b147 as unit_5b13a77dc822
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from harness._translated.units.vendor.cordis.src import fiber_fb95c41cd4 as unit_adc6ddd27694
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_vendor_cordis_src_registry_ts_t2p_method_614d5ba3cc = True
    try:
        value_6 = local_t2p_l375_d66d67585e_4
        local_t2p_l376_fb16f85676_6 = value_6
        value_8 = local_t2p_l376_fb16f85676_6
        value_9 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_10 = _storage._equal_e18b50ad06c684(value_8, value_9)
        if value_10:
            value_12 = state.global_vendor_cordis_src_utils_ts_t2p_module_re_41c0cdd69f
            value_12 = value_12._value if not value_12._state else value_12.get()
            value_13 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleReadImp_0de124bd2a(state, value_12, "buildOuterStack", "buildOuterStack", True)
            value_14 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
            value_15 = _Vector([], 0)
            local_t2p_l377_3c3776ac74_15 = _Cell(value_15)
            value_17 = local_t2p_l377_3c3776ac74_15
            value_18 = value_17
            value_19 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_13, value_14, value_18, "buildOuterStack", True, True)
            value_11 = value_19
        else:
            value_20 = local_t2p_l376_fb16f85676_6
            value_11 = value_20
        value_21 = value_11
        local_t2p_l378_4cbf8bf8ea_21 = value_21
        value_23 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "callback", False, True)
        local_t2p_l379_bc5cb47596_23 = value_23
        value_25 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "runtime", True, True)
        local_t2p_l380_2a14d53fa9_25 = value_25
        value_27 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "fiber", False, True)
        local_t2p_l381_1f63369ed3_27 = value_27
        value_29 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "wrapped", False, True)
        local_t2p_l382_eec980ca0d_29 = value_29
        value_31 = local_t2p_l379_bc5cb47596_23
        value_32 = local_t2p_l372_e9c71ca793_1
        local_t2p_l383_c3ad26a57c_32 = value_32
        value_34 = local_t2p_l383_c3ad26a57c_32
        value_35 = "resolve"
        value_36 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_35,))
        value_37 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_34, value_36, True)
        local_t2p_l384_0b8bfe78f7_37 = value_37
        value_39 = local_t2p_l383_c3ad26a57c_32
        value_40 = local_t2p_l384_0b8bfe78f7_37
        value_41 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_39, value_40, True)
        local_t2p_l385_56d5c46ce1_41 = value_41
        value_43 = local_t2p_l385_56d5c46ce1_41
        value_44 = local_t2p_l383_c3ad26a57c_32
        value_45 = local_t2p_l384_0b8bfe78f7_37
        value_46 = local_t2p_l373_fd1ef3ff75_2
        value_47 = _Cell(value_46)
        value_48 = _Vector([value_47], 1)
        local_t2p_l386_24bcf44e94_48 = _Cell(value_48)
        value_50 = local_t2p_l386_24bcf44e94_48
        value_51 = value_50
        value_52 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_43, value_44, value_45, value_51, True)
        value_53 = value_52
        value_54 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_31, value_53, True)
        value_55 = local_t2p_l379_bc5cb47596_23
        value_56 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_55, True)
        value_57 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_56, True)
        value_58 = not (value_57)
        value_59 = value_58
        value_60 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_59,))
        value_61 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_60, True)
        if value_61:
            value_62 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "Error", True, True)
            value_63 = "invalid plugin, expect function or object with an \"apply\" method, received "
            value_64 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_63,))
            value_65 = local_t2p_l373_fd1ef3ff75_2
            value_66 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsTypeof_133334____fcc7812e26(state, value_65, True)
            value_67 = value_66
            value_68 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_67,))
            value_69 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_64, value_68, True)
            value_70 = _Cell(value_69)
            value_71 = _Vector([value_70], 1)
            local_t2p_l387_4172b1a838_71 = _Cell(value_71)
            value_73 = local_t2p_l387_4172b1a838_71
            value_74 = value_73
            value_75 = unit_73e301235121.fn_t2p_rt_core_ts_jsConstruct_93262____3fd04064d5(state, value_62, value_74, True)
            raise _Thrown("_exception_e18b50ad06c684", value_75, True)
        else:
            pass
        value_76 = local_t2p_l372_e9c71ca793_1
        value_77 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_76, "ctx", True)
        value_78 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_77, "fiber", True)
        local_t2p_l388_6f31287587_78 = value_78
        value_80 = local_t2p_l388_6f31287587_78
        value_81 = "assertLive"
        value_82 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_81,))
        value_83 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_80, value_82, True)
        local_t2p_l389_3da7494dc8_83 = value_83
        value_85 = local_t2p_l388_6f31287587_78
        value_86 = local_t2p_l389_3da7494dc8_83
        value_87 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_85, value_86, True)
        local_t2p_l390_a7b6cdc305_87 = value_87
        value_89 = local_t2p_l390_a7b6cdc305_87
        value_90 = local_t2p_l388_6f31287587_78
        value_91 = local_t2p_l389_3da7494dc8_83
        value_92 = _Vector([], 0)
        local_t2p_l391_0a6d4143c5_92 = _Cell(value_92)
        value_94 = local_t2p_l391_0a6d4143c5_92
        value_95 = value_94
        value_96 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_89, value_90, value_91, value_95, True)
        value_97 = value_96
        value_98 = local_t2p_l380_2a14d53fa9_25
        value_99 = local_t2p_l372_e9c71ca793_1
        value_100 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_99, "_internal", True)
        local_t2p_l392_0156687b58_100 = value_100
        value_102 = local_t2p_l392_0156687b58_100
        value_103 = "get"
        value_104 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_103,))
        value_105 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_102, value_104, True)
        local_t2p_l393_684f42a4bb_105 = value_105
        value_107 = local_t2p_l392_0156687b58_100
        value_108 = local_t2p_l393_684f42a4bb_105
        value_109 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_107, value_108, True)
        local_t2p_l394_ee865972b1_109 = value_109
        value_111 = local_t2p_l394_ee865972b1_109
        value_112 = local_t2p_l392_0156687b58_100
        value_113 = local_t2p_l393_684f42a4bb_105
        value_114 = local_t2p_l379_bc5cb47596_23
        value_115 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_114, True)
        value_116 = _Cell(value_115)
        value_117 = _Vector([value_116], 1)
        local_t2p_l395_a63f6b0a08_117 = _Cell(value_117)
        value_119 = local_t2p_l395_a63f6b0a08_117
        value_120 = value_119
        value_121 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_111, value_112, value_113, value_120, True)
        value_122 = value_121
        value_123 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_98, value_122, True)
        value_124 = local_t2p_l380_2a14d53fa9_25
        value_125 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_124, True)
        value_126 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_125, True)
        value_127 = not (value_126)
        value_128 = value_127
        value_129 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_128,))
        value_130 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_129, True)
        if value_130:
            value_131 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "name", True, True)
            local_t2p_l396_9ca710b6bd_131 = value_131
            value_133 = local_t2p_l396_9ca710b6bd_131
            value_134 = local_t2p_l373_fd1ef3ff75_2
            value_135 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_134, "name", True)
            value_136 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_133, value_135, True)
            value_137 = local_t2p_l396_9ca710b6bd_131
            value_138 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_137, True)
            value_139 = "apply"
            value_140 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_139,))
            value_141 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_138, value_140, True)
            value_142 = value_141
            value_143 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_142,))
            value_144 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_143, True)
            if value_144:
                def value_145():
                    nonlocal local_t2p_l371_6ecd3c440e_0, local_t2p_l372_e9c71ca793_1, local_t2p_l373_fd1ef3ff75_2, local_t2p_l374_9ec5c4477e_3, local_t2p_l375_d66d67585e_4
                    value_146 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "undefined", True, True)
                    local_t2p_l397_42544d1d8d_146 = value_146
                    value_148 = local_t2p_l396_9ca710b6bd_131
                    value_149 = local_t2p_l397_42544d1d8d_146
                    value_150 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_148, value_149, True)
                    value_151 = local_t2p_l397_42544d1d8d_146
                    value_152 = value_151
                    return value_152
                value_153 = value_145()
                value_154 = value_153
            else:
                pass
            def value_155():
                nonlocal local_t2p_l371_6ecd3c440e_0, local_t2p_l372_e9c71ca793_1, local_t2p_l373_fd1ef3ff75_2, local_t2p_l374_9ec5c4477e_3, local_t2p_l375_d66d67585e_4
                value_156 = unit_232313f05355.fn_t2p_rt_core_ts_jsObjectNew_21134____b62172c965(state)
                local_t2p_l398_6356d2a8f4_156 = value_156
                value_158 = local_t2p_l398_6356d2a8f4_156
                value_159 = local_t2p_l396_9ca710b6bd_131
                value_160 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_159, True)
                value_161 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_158, "name", value_160, True)
                value_162 = local_t2p_l398_6356d2a8f4_156
                value_163 = local_t2p_l379_bc5cb47596_23
                value_164 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_163, True)
                value_165 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_162, "callback", value_164, True)
                value_166 = local_t2p_l398_6356d2a8f4_156
                value_167 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "Set", True, True)
                value_168 = _Vector([], 0)
                local_t2p_l399_3667e9a70a_168 = _Cell(value_168)
                value_170 = local_t2p_l399_3667e9a70a_168
                value_171 = value_170
                value_172 = unit_73e301235121.fn_t2p_rt_core_ts_jsConstruct_93262____3fd04064d5(state, value_167, value_171, True)
                value_173 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_166, "fibers", value_172, True)
                value_174 = local_t2p_l398_6356d2a8f4_156
                value_175 = local_t2p_l373_fd1ef3ff75_2
                value_176 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_175, "Config", True)
                value_177 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_174, "Config", value_176, True)
                value_178 = local_t2p_l398_6356d2a8f4_156
                value_179 = value_178
                return value_179
            value_180 = value_155()
            local_t2p_l400_502dc902b0_180 = value_180
            value_182 = local_t2p_l380_2a14d53fa9_25
            value_183 = local_t2p_l400_502dc902b0_180
            value_184 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_182, value_183, True)
            value_185 = local_t2p_l400_502dc902b0_180
            value_186 = value_185
            value_187 = value_186
            value_188 = local_t2p_l372_e9c71ca793_1
            value_189 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_188, "_internal", True)
            local_t2p_l401_708029a851_189 = value_189
            value_191 = local_t2p_l401_708029a851_189
            value_192 = "set"
            value_193 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_192,))
            value_194 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_191, value_193, True)
            local_t2p_l402_f15f260e94_194 = value_194
            value_196 = local_t2p_l401_708029a851_189
            value_197 = local_t2p_l402_f15f260e94_194
            value_198 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_196, value_197, True)
            local_t2p_l403_6b35d8057f_198 = value_198
            value_200 = local_t2p_l403_6b35d8057f_198
            value_201 = local_t2p_l401_708029a851_189
            value_202 = local_t2p_l402_f15f260e94_194
            value_203 = local_t2p_l379_bc5cb47596_23
            value_204 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_203, True)
            value_205 = _Cell(value_204)
            value_206 = local_t2p_l380_2a14d53fa9_25
            value_207 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_206, True)
            value_208 = _Cell(value_207)
            value_209 = _Vector([value_205, value_208], 2)
            local_t2p_l404_5f22ac6c13_209 = _Cell(value_209)
            value_211 = local_t2p_l404_5f22ac6c13_209
            value_212 = value_211
            value_213 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_200, value_201, value_202, value_212, True)
            value_214 = value_213
        else:
            pass
        value_215 = local_t2p_l381_1f63369ed3_27
        value_216 = state.global_vendor_cordis_src_fiber_ts_t2p_module_re_f7771feba9
        value_216 = value_216._value if not value_216._state else value_216.get()
        value_217 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleReadImp_0de124bd2a(state, value_216, "Fiber", "Fiber", True)
        value_218 = local_t2p_l372_e9c71ca793_1
        value_219 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_218, "ctx", True)
        value_220 = _Cell(value_219)
        value_221 = local_t2p_l374_9ec5c4477e_3
        value_222 = _Cell(value_221)
        def value_223():
            def invoke(argument0, argument1, argument2, argument3):
                return fn_vendor_cordis_src_registry_ts_t2p_call_v_ff954cc6e4(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
            def clone():
                return value_223()
            return _Function(fn_vendor_cordis_src_registry_ts_t2p_call_v_ff954cc6e4, invoke, clone, state._function_code(fn_vendor_cordis_src_registry_ts_t2p_call_v_ff954cc6e4), (state, ))
        value_224 = value_223()
        value_225 = unit_73e301235121.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_4417b5a705(state, "vendor_cordis_src_registry_ts:1411", "Inject", 2.0, "", True, True, value_224, True)
        local_t2p_l405_1e5446f27f_225 = value_225
        value_227 = local_t2p_l405_1e5446f27f_225
        value_228 = "resolve"
        value_229 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_228,))
        value_230 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_227, value_229, True)
        local_t2p_l406_d8306e591d_230 = value_230
        value_232 = local_t2p_l405_1e5446f27f_225
        value_233 = local_t2p_l406_d8306e591d_230
        value_234 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_232, value_233, True)
        local_t2p_l407_abe4c55afc_234 = value_234
        value_236 = local_t2p_l407_abe4c55afc_234
        value_237 = local_t2p_l405_1e5446f27f_225
        value_238 = local_t2p_l406_d8306e591d_230
        value_239 = local_t2p_l373_fd1ef3ff75_2
        value_240 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_239, "inject", True)
        value_241 = _Cell(value_240)
        value_242 = _Vector([value_241], 1)
        local_t2p_l408_0278637f05_242 = _Cell(value_242)
        value_244 = local_t2p_l408_0278637f05_242
        value_245 = value_244
        value_246 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_236, value_237, value_238, value_245, True)
        value_247 = value_246
        value_248 = _Cell(value_247)
        value_249 = local_t2p_l380_2a14d53fa9_25
        value_250 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_249, True)
        value_251 = _Cell(value_250)
        value_252 = local_t2p_l378_4cbf8bf8ea_21
        value_253 = _Cell(value_252)
        value_254 = _Vector([value_220, value_222, value_248, value_251, value_253], 5)
        local_t2p_l409_9f61996219_254 = _Cell(value_254)
        value_256 = local_t2p_l409_9f61996219_254
        value_257 = value_256
        value_258 = unit_73e301235121.fn_t2p_rt_core_ts_jsConstruct_93262____3fd04064d5(state, value_217, value_257, True)
        value_259 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_215, value_258, True)
        value_260 = local_t2p_l382_eec980ca0d_29
        value_261 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "Object", True, True)
        local_t2p_l410_988862de5b_261 = value_261
        value_263 = local_t2p_l410_988862de5b_261
        value_264 = "create"
        value_265 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_264,))
        value_266 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_263, value_265, True)
        local_t2p_l411_d1da75cbbd_266 = value_266
        value_268 = local_t2p_l410_988862de5b_261
        value_269 = local_t2p_l411_d1da75cbbd_266
        value_270 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_268, value_269, True)
        local_t2p_l412_d6f2a82f83_270 = value_270
        value_272 = local_t2p_l412_d6f2a82f83_270
        value_273 = local_t2p_l410_988862de5b_261
        value_274 = local_t2p_l411_d1da75cbbd_266
        value_275 = local_t2p_l381_1f63369ed3_27
        value_276 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_275, True)
        value_277 = _Cell(value_276)
        value_278 = _Vector([value_277], 1)
        local_t2p_l413_db0194291d_278 = _Cell(value_278)
        value_280 = local_t2p_l413_db0194291d_278
        value_281 = value_280
        value_282 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_272, value_273, value_274, value_281, True)
        value_283 = value_282
        value_284 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_260, value_283, True)
        value_285 = local_t2p_l382_eec980ca0d_29
        value_286 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_285, True)
        local_t2p_l414_2e85eb511f_286 = value_286
        value_288 = "then"
        value_289 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_288,))
        local_t2p_l415_301f0c8f2d_289 = value_289
        value_291 = local_t2p_l371_6ecd3c440e_0
        value_292 = _Cell(value_291)
        value_293 = local_t2p_l381_1f63369ed3_27
        value_294 = _Cell(value_293)
        def value_295(capture0, capture1):
            def invoke(argument2, argument3, argument4, argument5):
                return fn_vendor_cordis_src_registry_ts_t2p_call_1_aa7da80328(state, capture0, capture1, _Cell(argument2), _Cell(argument3), _Cell(argument4), _Cell(argument5))
            def clone():
                value_296 = capture0._value if not capture0._state else capture0.get()
                value_297 = _Cell(value_296)
                value_298 = capture1._value if not capture1._state else capture1.get()
                value_299 = _Cell(value_298)
                return value_295(value_297, value_299)
            return _Function(fn_vendor_cordis_src_registry_ts_t2p_call_1_aa7da80328, invoke, clone, state._function_code(fn_vendor_cordis_src_registry_ts_t2p_call_1_aa7da80328), (state, capture0, capture1,))
        value_300 = value_295(value_292, value_294)
        value_301 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, "", 2.0, "", False, True, value_300, True)
        local_t2p_l416_80449e707c_301 = value_301
        value_303 = local_t2p_l414_2e85eb511f_286
        value_304 = local_t2p_l415_301f0c8f2d_289
        value_305 = local_t2p_l416_80449e707c_301
        value_306 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSetKeyMode_354490____2404afdcf5(state, value_303, value_304, value_305, True, True)
        value_307 = local_t2p_l416_80449e707c_301
        value_308 = value_307
        value_309 = value_308
        value_310 = local_t2p_l382_eec980ca0d_29
        value_311 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_310, True)
        raise _Return(value_311)
        value_312 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        raise _Return(value_312)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_cordis_src_registry_ts_t2p_call_1_a0bcf57fe4 = False
def fn_vendor_cordis_src_registry_ts_t2p_call_1_a0bcf57fe4(state, local_t2p_l417_d86c330bbb_0, local_t2p_l418_86f5d81ddc_1, local_t2p_l419_2e543eb58d_2, _by_value=False):
    "Generated function: fn_vendor_cordis_src_registry_ts_t2p_call_1_a0bcf57fe4"
    if not _by_value:
        local_t2p_l417_d86c330bbb_0 = local_t2p_l417_d86c330bbb_0._value if not local_t2p_l417_d86c330bbb_0._state else local_t2p_l417_d86c330bbb_0.get()
        local_t2p_l418_86f5d81ddc_1 = local_t2p_l418_86f5d81ddc_1._value if not local_t2p_l418_86f5d81ddc_1._state else local_t2p_l418_86f5d81ddc_1.get()
        local_t2p_l419_2e543eb58d_2 = local_t2p_l419_2e543eb58d_2._value if not local_t2p_l419_2e543eb58d_2._state else local_t2p_l419_2e543eb58d_2.get()
    global _linked_fn_vendor_cordis_src_registry_ts_t2p_call_1_a0bcf57fe4, unit_51fda80c043a
    if not _linked_fn_vendor_cordis_src_registry_ts_t2p_call_1_a0bcf57fe4:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        _linked_fn_vendor_cordis_src_registry_ts_t2p_call_1_a0bcf57fe4 = True
    try:
        value_4 = local_t2p_l417_d86c330bbb_0
        value_5 = local_t2p_l418_86f5d81ddc_1
        value_6 = local_t2p_l419_2e543eb58d_2
        value_7 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_6, 0.0, True)
        value_8 = local_t2p_l419_2e543eb58d_2
        value_9 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_8, 1.0, True)
        value_10 = local_t2p_l419_2e543eb58d_2
        value_11 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_10, 2.0, True)
        value_12 = fn_vendor_cordis_src_registry_ts_t2p_method_614d5ba3cc(state, value_4, value_5, value_7, value_9, value_11, True)
        return value_12
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_cordis_src_registry_ts_t2p_method_6f04f81388 = False
def fn_vendor_cordis_src_registry_ts_t2p_method_6f04f81388(state, local_t2p_l420_2323411c5e_0, local_t2p_l421_8683cd7679_1, local_t2p_l422_e0d8907585_2, local_t2p_l423_fc274b76e1_3, local_t2p_l424_7b20a309d4_4, _by_value=False):
    "Generated function: fn_vendor_cordis_src_registry_ts_t2p_method_6f04f81388"
    if not _by_value:
        local_t2p_l421_8683cd7679_1 = local_t2p_l421_8683cd7679_1._value if not local_t2p_l421_8683cd7679_1._state else local_t2p_l421_8683cd7679_1.get()
        local_t2p_l422_e0d8907585_2 = local_t2p_l422_e0d8907585_2._value if not local_t2p_l422_e0d8907585_2._state else local_t2p_l422_e0d8907585_2.get()
        local_t2p_l423_fc274b76e1_3 = local_t2p_l423_fc274b76e1_3._value if not local_t2p_l423_fc274b76e1_3._state else local_t2p_l423_fc274b76e1_3.get()
        local_t2p_l424_7b20a309d4_4 = local_t2p_l424_7b20a309d4_4._value if not local_t2p_l424_7b20a309d4_4._state else local_t2p_l424_7b20a309d4_4.get()
    global _linked_fn_vendor_cordis_src_registry_ts_t2p_method_6f04f81388, unit_51fda80c043a, unit_5b13a77dc822, unit_5f1acd6a945c, unit_7b3fe7ddb961, unit_978244ecfe9e, unit_ac2a4879f67a, unit_d79bc5f7d0bd
    if not _linked_fn_vendor_cordis_src_registry_ts_t2p_method_6f04f81388:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from harness._translated.units.vendor.cordis.src import utils_462e68b147 as unit_5b13a77dc822
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_vendor_cordis_src_registry_ts_t2p_method_6f04f81388 = True
    try:
        value_6 = local_t2p_l424_7b20a309d4_4
        local_t2p_l425_ecf64a3b95_6 = value_6
        value_8 = local_t2p_l425_ecf64a3b95_6
        value_9 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_10 = _storage._equal_e18b50ad06c684(value_8, value_9)
        if value_10:
            value_12 = state.global_vendor_cordis_src_utils_ts_t2p_module_re_41c0cdd69f
            value_12 = value_12._value if not value_12._state else value_12.get()
            value_13 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleReadImp_0de124bd2a(state, value_12, "buildOuterStack", "buildOuterStack", True)
            value_14 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
            value_15 = _Vector([], 0)
            local_t2p_l426_7af04a8f4d_15 = _Cell(value_15)
            value_17 = local_t2p_l426_7af04a8f4d_15
            value_18 = value_17
            value_19 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_13, value_14, value_18, "buildOuterStack", True, True)
            value_11 = value_19
        else:
            value_20 = local_t2p_l425_ecf64a3b95_6
            value_11 = value_20
        value_21 = value_11
        local_t2p_l427_7597dba74e_21 = value_21
        value_23 = local_t2p_l421_8683cd7679_1
        local_t2p_l428_bb839307d8_23 = value_23
        value_25 = local_t2p_l428_bb839307d8_23
        value_26 = "use"
        value_27 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_26,))
        value_28 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_25, value_27, True)
        local_t2p_l429_566fb868c4_28 = value_28
        value_30 = local_t2p_l428_bb839307d8_23
        value_31 = local_t2p_l429_566fb868c4_28
        value_32 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_30, value_31, True)
        local_t2p_l430_688a88d892_32 = value_32
        value_34 = local_t2p_l430_688a88d892_32
        value_35 = local_t2p_l428_bb839307d8_23
        value_36 = local_t2p_l429_566fb868c4_28
        value_37 = local_t2p_l422_e0d8907585_2
        value_38 = _Cell(value_37)
        value_39 = local_t2p_l423_fc274b76e1_3
        value_40 = _Cell(value_39)
        value_41 = local_t2p_l427_7597dba74e_21
        value_42 = _Cell(value_41)
        value_43 = _Vector([value_38, value_40, value_42], 3)
        local_t2p_l431_a3c7a6ae7b_43 = _Cell(value_43)
        value_45 = local_t2p_l431_a3c7a6ae7b_43
        value_46 = value_45
        value_47 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_34, value_35, value_36, value_46, True)
        value_48 = value_47
        return value_48
        value_49 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_49
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_cordis_src_registry_ts_t2p_call_1_43b9f72f23 = False
def fn_vendor_cordis_src_registry_ts_t2p_call_1_43b9f72f23(state, local_t2p_l432_a407c87dff_0, local_t2p_l433_9754cc4ce1_1, local_t2p_l434_82ee72bd7a_2, _by_value=False):
    "Generated function: fn_vendor_cordis_src_registry_ts_t2p_call_1_43b9f72f23"
    if not _by_value:
        local_t2p_l432_a407c87dff_0 = local_t2p_l432_a407c87dff_0._value if not local_t2p_l432_a407c87dff_0._state else local_t2p_l432_a407c87dff_0.get()
        local_t2p_l433_9754cc4ce1_1 = local_t2p_l433_9754cc4ce1_1._value if not local_t2p_l433_9754cc4ce1_1._state else local_t2p_l433_9754cc4ce1_1.get()
        local_t2p_l434_82ee72bd7a_2 = local_t2p_l434_82ee72bd7a_2._value if not local_t2p_l434_82ee72bd7a_2._state else local_t2p_l434_82ee72bd7a_2.get()
    global _linked_fn_vendor_cordis_src_registry_ts_t2p_call_1_43b9f72f23, unit_51fda80c043a
    if not _linked_fn_vendor_cordis_src_registry_ts_t2p_call_1_43b9f72f23:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        _linked_fn_vendor_cordis_src_registry_ts_t2p_call_1_43b9f72f23 = True
    try:
        value_4 = local_t2p_l432_a407c87dff_0
        value_5 = _Cell(value_4)
        value_6 = local_t2p_l433_9754cc4ce1_1
        value_7 = local_t2p_l434_82ee72bd7a_2
        value_8 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_7, 0.0, True)
        value_9 = local_t2p_l434_82ee72bd7a_2
        value_10 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_9, 1.0, True)
        value_11 = local_t2p_l434_82ee72bd7a_2
        value_12 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_11, 2.0, True)
        value_13 = fn_vendor_cordis_src_registry_ts_t2p_method_6f04f81388(state, value_5, value_6, value_8, value_10, value_12, True)
        return value_13
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_cordis_src_registry_ts_t2p_ctor_7_408bd3e417 = False
def fn_vendor_cordis_src_registry_ts_t2p_ctor_7_408bd3e417(state, local_t2p_l435_db9aa165d2_0, local_t2p_l436_f9299e6a57_1, local_t2p_l437_889804e607_2, local_t2p_l438_aa2616c465_3, _by_value=False):
    "Generated function: fn_vendor_cordis_src_registry_ts_t2p_ctor_7_408bd3e417"
    if not _by_value:
        local_t2p_l436_f9299e6a57_1 = local_t2p_l436_f9299e6a57_1._value if not local_t2p_l436_f9299e6a57_1._state else local_t2p_l436_f9299e6a57_1.get()
        local_t2p_l437_889804e607_2 = local_t2p_l437_889804e607_2._value if not local_t2p_l437_889804e607_2._state else local_t2p_l437_889804e607_2.get()
    global _linked_fn_vendor_cordis_src_registry_ts_t2p_ctor_7_408bd3e417, unit_232313f05355, unit_5b13a77dc822, unit_5eff9a3dc39c, unit_5f1acd6a945c, unit_73e301235121, unit_7b3fe7ddb961, unit_978244ecfe9e, unit_9cf40e83cb9a, unit_a3f5c78ce292, unit_ac73ed8aef22, unit_d79bc5f7d0bd
    if not _linked_fn_vendor_cordis_src_registry_ts_t2p_ctor_7_408bd3e417:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from harness._translated.units.vendor.cordis.src import utils_462e68b147 as unit_5b13a77dc822
        from harness._translated.units.vendor.cosmokit.src import index_58ce598c87 as unit_5eff9a3dc39c
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_vendor_cordis_src_registry_ts_t2p_ctor_7_408bd3e417 = True
    try:
        value_5 = local_t2p_l436_f9299e6a57_1
        value_6 = local_t2p_l437_889804e607_2
        value_7 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsSet_44749____416c63e2ff(state, value_5, "ctx", value_6, True)
        value_8 = local_t2p_l436_f9299e6a57_1
        value_9 = 0.0
        value_10 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_9,))
        value_11 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsDefineClassField_36923__14090ffac0(state, value_8, "_counter", value_10, True)
        value_12 = local_t2p_l436_f9299e6a57_1
        value_13 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "Map", True, True)
        value_14 = _Vector([], 0)
        local_t2p_l439_3c123da189_14 = _Cell(value_14)
        value_16 = local_t2p_l439_3c123da189_14
        value_17 = value_16
        value_18 = unit_73e301235121.fn_t2p_rt_core_ts_jsConstruct_93262____3fd04064d5(state, value_13, value_17, True)
        value_19 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsDefineClassField_36923__14090ffac0(state, value_12, "_internal", value_18, True)
        value_20 = state.global_vendor_cosmokit_src_index_ts_t2p_module__15ef790459
        value_20 = value_20._value if not value_20._state else value_20.get()
        value_21 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleReadImp_0de124bd2a(state, value_20, "defineProperty", "defineProperty", True)
        value_22 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_23 = local_t2p_l436_f9299e6a57_1
        value_24 = _Cell(value_23)
        value_25 = state.global_vendor_cordis_src_utils_ts_t2p_module_re_41c0cdd69f
        value_25 = value_25._value if not value_25._state else value_25.get()
        value_26 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleReadImp_0de124bd2a(state, value_25, "symbols", "symbols", True)
        value_27 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_26, "tracker", True)
        value_28 = _Cell(value_27)
        value_29 = unit_232313f05355.fn_t2p_rt_core_ts_jsObjectNew_21134____b62172c965(state)
        local_t2p_l440_8d797c0d3a_29 = value_29
        value_31 = local_t2p_l440_8d797c0d3a_29
        value_32 = "ctx"
        value_33 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_32,))
        value_34 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_31, "property", value_33, True)
        value_35 = local_t2p_l440_8d797c0d3a_29
        value_36 = True
        value_37 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_36,))
        value_38 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_35, "noShadow", value_37, True)
        value_39 = local_t2p_l440_8d797c0d3a_29
        value_40 = value_39
        value_41 = _Cell(value_40)
        value_42 = _Vector([value_24, value_28, value_41], 3)
        local_t2p_l441_8510a59661_42 = _Cell(value_42)
        value_44 = local_t2p_l441_8510a59661_42
        value_45 = value_44
        value_46 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_21, value_22, value_45, "defineProperty", True, True)
        value_47 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_47
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_cordis_src_registry_ts_t2p_constr_cdf6b5bc00 = False
def fn_vendor_cordis_src_registry_ts_t2p_constr_cdf6b5bc00(state, local_t2p_l442_981916214f_0, local_t2p_l443_7cdff1acde_1, local_t2p_l444_0c7325cf67_2, local_t2p_l445_8af2c7bced_3, _by_value=False):
    "Generated function: fn_vendor_cordis_src_registry_ts_t2p_constr_cdf6b5bc00"
    if not _by_value:
        local_t2p_l442_981916214f_0 = local_t2p_l442_981916214f_0._value if not local_t2p_l442_981916214f_0._state else local_t2p_l442_981916214f_0.get()
        local_t2p_l443_7cdff1acde_1 = local_t2p_l443_7cdff1acde_1._value if not local_t2p_l443_7cdff1acde_1._state else local_t2p_l443_7cdff1acde_1.get()
        local_t2p_l444_0c7325cf67_2 = local_t2p_l444_0c7325cf67_2._value if not local_t2p_l444_0c7325cf67_2._state else local_t2p_l444_0c7325cf67_2.get()
        local_t2p_l445_8af2c7bced_3 = local_t2p_l445_8af2c7bced_3._value if not local_t2p_l445_8af2c7bced_3._state else local_t2p_l445_8af2c7bced_3.get()
    global _linked_fn_vendor_cordis_src_registry_ts_t2p_constr_cdf6b5bc00, unit_51fda80c043a
    if not _linked_fn_vendor_cordis_src_registry_ts_t2p_constr_cdf6b5bc00:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        _linked_fn_vendor_cordis_src_registry_ts_t2p_constr_cdf6b5bc00 = True
    try:
        value_5 = local_t2p_l442_981916214f_0
        value_6 = _Cell(value_5)
        value_7 = local_t2p_l443_7cdff1acde_1
        value_8 = local_t2p_l444_0c7325cf67_2
        value_9 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_8, 0.0, True)
        value_10 = local_t2p_l445_8af2c7bced_3
        value_11 = _Cell(value_10)
        value_12 = fn_vendor_cordis_src_registry_ts_t2p_ctor_7_408bd3e417(state, value_6, value_7, value_9, value_11, True)
        return value_12
        return None
    except _Return as returned:
        return returned.value

def fn_vendor_cordis_src_registry_ts_t2p_module_6d24f8c271(state):
    "Generated function: fn_vendor_cordis_src_registry_ts_t2p_module_6d24f8c271"
    _leaf_result = None
    value_1 = state.global_vendor_cordis_src_registry_ts_t2p_module_8ac6f7519d
    value_1 = value_1._value if not value_1._state else value_1.get()
    _leaf_result = value_1
    return _leaf_result

_linked_fn_vendor_cordis_src_registry_ts_t2p_export_ad8c6e7cf7 = False
def fn_vendor_cordis_src_registry_ts_t2p_export_ad8c6e7cf7(state):
    "Generated function: fn_vendor_cordis_src_registry_ts_t2p_export_ad8c6e7cf7"
    global _linked_fn_vendor_cordis_src_registry_ts_t2p_export_ad8c6e7cf7, unit_73e301235121
    if not _linked_fn_vendor_cordis_src_registry_ts_t2p_export_ad8c6e7cf7:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        _linked_fn_vendor_cordis_src_registry_ts_t2p_export_ad8c6e7cf7 = True
    try:
        def value_1():
            def invoke(argument0, argument1, argument2, argument3):
                return fn_vendor_cordis_src_registry_ts_t2p_call_v_ff954cc6e4(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
            def clone():
                return value_1()
            return _Function(fn_vendor_cordis_src_registry_ts_t2p_call_v_ff954cc6e4, invoke, clone, state._function_code(fn_vendor_cordis_src_registry_ts_t2p_call_v_ff954cc6e4), (state, ))
        value_2 = value_1()
        value_3 = unit_73e301235121.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_4417b5a705(state, "vendor_cordis_src_registry_ts:1411", "Inject", 2.0, "", True, True, value_2, True)
        return value_3
        return None
    except _Return as returned:
        return returned.value

def fn_vendor_cordis_src_registry_ts_t2p_export_d87fd05d45(state):
    "Generated function: fn_vendor_cordis_src_registry_ts_t2p_export_d87fd05d45"
    _leaf_result = None
    value_1 = state.global_vendor_cordis_src_registry_ts_RegistrySe_38665c8c82
    value_1 = value_1._value if not value_1._state else value_1.get()
    _leaf_result = value_1
    return _leaf_result

_linked_fn_vendor_cordis_src_registry_ts__initializ_a8314eeba6 = False
def fn_vendor_cordis_src_registry_ts__initializ_a8314eeba6(state) -> None:
    "Generated function: fn_vendor_cordis_src_registry_ts__initializ_a8314eeba6"
    global _linked_fn_vendor_cordis_src_registry_ts__initializ_a8314eeba6, unit_5f1acd6a945c, unit_d8d0bbb06088, unit_fa6768f26563
    if not _linked_fn_vendor_cordis_src_registry_ts__initializ_a8314eeba6:
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from pcc_node_runtime.runtime.units.runtime_source import node_module_location_1bca433dce as unit_d8d0bbb06088
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_vendor_cordis_src_registry_ts__initializ_a8314eeba6 = True
    try:
        value_1 = state.global_vendor_cordis_src_registry_ts_t2p_module_8ac6f7519d
        value_1 = value_1._value if not value_1._state else value_1.get()
        def value_2():
            def invoke():
                return fn_vendor_cordis_src_registry_ts_t2p_module_776dcce4f0(state)
            def clone():
                return value_2()
            return _Function(fn_vendor_cordis_src_registry_ts_t2p_module_776dcce4f0, invoke, clone, state._function_code(fn_vendor_cordis_src_registry_ts_t2p_module_776dcce4f0), (state, ))
        value_3 = value_2()
        def value_4():
            def invoke():
                return fn_vendor_cordis_src_registry_ts_t2p_module_46ca8a3c8f(state)
            def clone():
                return value_4()
            return _Function(fn_vendor_cordis_src_registry_ts_t2p_module_46ca8a3c8f, invoke, clone, state._function_code(fn_vendor_cordis_src_registry_ts_t2p_module_46ca8a3c8f), (state, ))
        value_5 = value_4()
        value_6 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleConfigure_4875__aba4a9a57c(state, value_1, value_3, value_5, True)
        value_7 = state.global_vendor_cordis_src_registry_ts_t2p_module_8ac6f7519d
        value_7 = value_7._value if not value_7._state else value_7.get()
        def value_8():
            def invoke():
                return fn_vendor_cordis_src_registry_ts_t2p_module_663b803873(state)
            def clone():
                return value_8()
            return _Function(fn_vendor_cordis_src_registry_ts_t2p_module_663b803873, invoke, clone, state._function_code(fn_vendor_cordis_src_registry_ts_t2p_module_663b803873), (state, ))
        value_9 = value_8()
        def value_10():
            def invoke():
                return fn_vendor_cordis_src_registry_ts_t2p_module_955e5ff217(state)
            def clone():
                return value_10()
            return _Function(fn_vendor_cordis_src_registry_ts_t2p_module_955e5ff217, invoke, clone, state._function_code(fn_vendor_cordis_src_registry_ts_t2p_module_955e5ff217), (state, ))
        value_11 = value_10()
        value_12 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleExports_e8b085077c(state, value_7, value_9, value_11, True)
        value_13 = state.global_vendor_cordis_src_registry_ts_t2p_module_8ac6f7519d
        value_13 = value_13._value if not value_13._state else value_13.get()
        value_14 = unit_d8d0bbb06088.fn_t2p_rt_node_module_location_ts_jsNodeReg_73546d8dfd(state, value_13, "vendor/cordis/src/registry.ts", True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_cordis_src_registry_ts_RegistrySe_67f5d088f7 = False
def fn_vendor_cordis_src_registry_ts_RegistrySe_67f5d088f7(state):
    "Generated function: fn_vendor_cordis_src_registry_ts_RegistrySe_67f5d088f7"
    global _linked_fn_vendor_cordis_src_registry_ts_RegistrySe_67f5d088f7, unit_fa6768f26563
    if not _linked_fn_vendor_cordis_src_registry_ts_RegistrySe_67f5d088f7:
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_vendor_cordis_src_registry_ts_RegistrySe_67f5d088f7 = True
    try:
        value_1 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "RegistryService", True, True)
        return value_1
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_cordis_src_registry_ts_t2p_module_9a323f351f = False
def fn_vendor_cordis_src_registry_ts_t2p_module_9a323f351f(state):
    "Generated function: fn_vendor_cordis_src_registry_ts_t2p_module_9a323f351f"
    global _linked_fn_vendor_cordis_src_registry_ts_t2p_module_9a323f351f, unit_fa6768f26563
    if not _linked_fn_vendor_cordis_src_registry_ts_t2p_module_9a323f351f:
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_vendor_cordis_src_registry_ts_t2p_module_9a323f351f = True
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

def fn_vendor_cordis_src_registry_ts__initializ_fc0af68ae5(state) -> None:
    "Generated function: fn_vendor_cordis_src_registry_ts__initializ_fc0af68ae5"
    try:
        value_1 = fn_vendor_cordis_src_registry_ts__initializ_a8314eeba6(state)
        return value_1
        return None
    except _Return as returned:
        return returned.value
