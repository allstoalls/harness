# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from harness._translated._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _leave, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from harness._translated import _values as _storage
_linked_fn_chunk_react_mjs_t2p_fn_2423____bb72e4f1a2 = False
def fn_chunk_react_mjs_t2p_fn_2423____bb72e4f1a2(state, local_t2p_l63_db453540ac_0, local_t2p_l64_adcd6ff785_1, local_t2p_l65_f9c133897b_2, local_t2p_l66_5e235f308e_3, local_t2p_l67_c324e1f797_4, local_t2p_l68_7c1e8a52bd_5, local_t2p_l69_b7c6e616fa_6, local_t2p_l70_df915044d4_7, local_t2p_l71_410ee583b3_8, _by_value=False):
    "Generated function: fn_chunk_react_mjs_t2p_fn_2423____bb72e4f1a2"
    if not _by_value:
        local_t2p_l63_db453540ac_0 = local_t2p_l63_db453540ac_0._value if not local_t2p_l63_db453540ac_0._state else local_t2p_l63_db453540ac_0.get()
        local_t2p_l64_adcd6ff785_1 = local_t2p_l64_adcd6ff785_1._value if not local_t2p_l64_adcd6ff785_1._state else local_t2p_l64_adcd6ff785_1.get()
        local_t2p_l68_7c1e8a52bd_5 = local_t2p_l68_7c1e8a52bd_5._value if not local_t2p_l68_7c1e8a52bd_5._state else local_t2p_l68_7c1e8a52bd_5.get()
        local_t2p_l69_b7c6e616fa_6 = local_t2p_l69_b7c6e616fa_6._value if not local_t2p_l69_b7c6e616fa_6._state else local_t2p_l69_b7c6e616fa_6.get()
        local_t2p_l70_df915044d4_7 = local_t2p_l70_df915044d4_7._value if not local_t2p_l70_df915044d4_7._state else local_t2p_l70_df915044d4_7.get()
        local_t2p_l71_410ee583b3_8 = local_t2p_l71_410ee583b3_8._value if not local_t2p_l71_410ee583b3_8._state else local_t2p_l71_410ee583b3_8.get()
    global _linked_fn_chunk_react_mjs_t2p_fn_2423____bb72e4f1a2, unit_4d89f1d7a209, unit_a28d0c353178, unit_a3f5c78ce292, unit_d79bc5f7d0bd
    if not _linked_fn_chunk_react_mjs_t2p_fn_2423____bb72e4f1a2:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_chunk_react_mjs_t2p_fn_2423____bb72e4f1a2 = True
    try:
        value_10 = local_t2p_l68_7c1e8a52bd_5
        local_t2p_l72_8a8b358134_10 = value_10
        value_12 = "props"
        value_13 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_12,))
        local_t2p_l73_0c46b7f83c_13 = value_13
        value_15 = local_t2p_l69_b7c6e616fa_6
        local_t2p_l74_dfd2936577_15 = value_15
        value_17 = local_t2p_l72_8a8b358134_10
        value_18 = local_t2p_l73_0c46b7f83c_13
        value_19 = local_t2p_l74_dfd2936577_15
        value_20 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSetKeyMode_354490____2404afdcf5(state, value_17, value_18, value_19, True, True)
        value_21 = local_t2p_l74_dfd2936577_15
        value_22 = value_21
        value_23 = value_22
        value_24 = local_t2p_l68_7c1e8a52bd_5
        local_t2p_l75_8904cfc5f1_24 = value_24
        value_26 = "context"
        value_27 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_26,))
        local_t2p_l76_7abea40ec6_27 = value_27
        value_29 = local_t2p_l70_df915044d4_7
        local_t2p_l77_93acd82ba8_29 = value_29
        value_31 = local_t2p_l75_8904cfc5f1_24
        value_32 = local_t2p_l76_7abea40ec6_27
        value_33 = local_t2p_l77_93acd82ba8_29
        value_34 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSetKeyMode_354490____2404afdcf5(state, value_31, value_32, value_33, True, True)
        value_35 = local_t2p_l77_93acd82ba8_29
        value_36 = value_35
        value_37 = value_36
        value_38 = local_t2p_l68_7c1e8a52bd_5
        local_t2p_l78_74f2c69a00_38 = value_38
        value_40 = "refs"
        value_41 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_40,))
        local_t2p_l79_e582939d8a_41 = value_41
        value_43 = local_t2p_l64_adcd6ff785_1
        value_44 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_43, True)
        local_t2p_l80_57d75c6e32_44 = value_44
        value_46 = local_t2p_l78_74f2c69a00_38
        value_47 = local_t2p_l79_e582939d8a_41
        value_48 = local_t2p_l80_57d75c6e32_44
        value_49 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSetKeyMode_354490____2404afdcf5(state, value_46, value_47, value_48, True, True)
        value_50 = local_t2p_l80_57d75c6e32_44
        value_51 = value_50
        value_52 = value_51
        value_53 = local_t2p_l68_7c1e8a52bd_5
        local_t2p_l81_ac80d6242e_53 = value_53
        value_55 = "updater"
        value_56 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_55,))
        local_t2p_l82_620cd159b2_56 = value_56
        value_58 = local_t2p_l71_410ee583b3_8
        local_t2p_l83_8862fa430a_58 = value_58
        value_60 = local_t2p_l83_8862fa430a_58
        value_61 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_60, True)
        if value_61:
            value_63 = local_t2p_l83_8862fa430a_58
            value_62 = value_63
        else:
            value_64 = local_t2p_l63_db453540ac_0
            value_65 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_64, True)
            value_62 = value_65
        value_66 = value_62
        local_t2p_l84_b80febd6a6_66 = value_66
        value_68 = local_t2p_l81_ac80d6242e_53
        value_69 = local_t2p_l82_620cd159b2_56
        value_70 = local_t2p_l84_b80febd6a6_66
        value_71 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSetKeyMode_354490____2404afdcf5(state, value_68, value_69, value_70, True, True)
        value_72 = local_t2p_l84_b80febd6a6_66
        value_73 = value_72
        value_74 = value_73
        value_75 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_75
        return None
    except _Return as returned:
        return returned.value

_linked_fn_chunk_react_mjs_t2p_fn_3307____93f25f452f = False
def fn_chunk_react_mjs_t2p_fn_3307____93f25f452f(state, local_t2p_l150_e87f8ce08f_0, local_t2p_l151_9fc4f6207a_1, local_t2p_l152_3241db987f_2, local_t2p_l153_32630c5be0_3, local_t2p_l154_d6377fcd0c_4, _by_value=False):
    "Generated function: fn_chunk_react_mjs_t2p_fn_3307____93f25f452f"
    if not _by_value:
        local_t2p_l154_d6377fcd0c_4 = local_t2p_l154_d6377fcd0c_4._value if not local_t2p_l154_d6377fcd0c_4._state else local_t2p_l154_d6377fcd0c_4.get()
    global _linked_fn_chunk_react_mjs_t2p_fn_3307____93f25f452f, unit_1cfbceb24bad, unit_232313f05355, unit_51fda80c043a, unit_7b3fe7ddb961, unit_978244ecfe9e, unit_a28d0c353178, unit_ac2a4879f67a, unit_d79bc5f7d0bd, unit_e6652cdee45c, unit_fa6768f26563
    if not _linked_fn_chunk_react_mjs_t2p_fn_3307____93f25f452f:
        from harness._translated.units.apps.web.bootstrap.chunk_react_54f301d2cb.functions import part_3 as unit_1cfbceb24bad
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.regexp_691c9c7739.functions import part_7 as unit_e6652cdee45c
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_chunk_react_mjs_t2p_fn_3307____93f25f452f = True
    try:
        value_6 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "escaperLookup", True, True)
        local_t2p_l155_a896252f35_6 = value_6
        value_8 = local_t2p_l155_a896252f35_6
        value_9 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_10 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_8, value_9, True)
        value_11 = local_t2p_l155_a896252f35_6
        value_12 = unit_232313f05355.fn_t2p_rt_core_ts_jsObjectNew_21134____b62172c965(state)
        local_t2p_l156_cfe87aebb9_12 = value_12
        value_14 = local_t2p_l156_cfe87aebb9_12
        value_15 = "=0"
        value_16 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_15,))
        value_17 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_14, "=", value_16, True)
        value_18 = local_t2p_l156_cfe87aebb9_12
        value_19 = "=2"
        value_20 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_19,))
        value_21 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_18, ":", value_20, True)
        value_22 = local_t2p_l156_cfe87aebb9_12
        value_23 = value_22
        value_24 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_11, value_23, True)
        value_25 = "$"
        value_26 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_25,))
        value_27 = local_t2p_l154_d6377fcd0c_4
        local_t2p_l157_50fb04dc1b_27 = value_27
        value_29 = local_t2p_l157_50fb04dc1b_27
        value_30 = "replace"
        value_31 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_30,))
        value_32 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_29, value_31, True)
        local_t2p_l158_d72a5b5a82_32 = value_32
        value_34 = local_t2p_l157_50fb04dc1b_27
        value_35 = local_t2p_l158_d72a5b5a82_32
        value_36 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_34, value_35, True)
        local_t2p_l159_6525af1b89_36 = value_36
        value_38 = local_t2p_l159_6525af1b89_36
        value_39 = local_t2p_l157_50fb04dc1b_27
        value_40 = local_t2p_l158_d72a5b5a82_32
        value_41 = unit_e6652cdee45c.fn_t2p_rt_regexp_ts_jsRegExpLiteral_47908___defc0b8574(state, "/[=:]/g", True)
        value_42 = _Cell(value_41)
        value_43 = local_t2p_l155_a896252f35_6
        value_44 = _Cell(value_43)
        def value_45(capture0):
            def invoke(argument1, argument2, argument3, argument4):
                return unit_1cfbceb24bad.fn_chunk_react_mjs_t2p_call_3396____5428638350(state, capture0, _Cell(argument1), _Cell(argument2), _Cell(argument3), _Cell(argument4))
            def clone():
                value_46 = capture0._value if not capture0._state else capture0.get()
                value_47 = _Cell(value_46)
                return value_45(value_47)
            return _Function(unit_1cfbceb24bad.fn_chunk_react_mjs_t2p_call_3396____5428638350, invoke, clone, state._function_code(unit_1cfbceb24bad.fn_chunk_react_mjs_t2p_call_3396____5428638350), (state, capture0,))
        value_48 = value_45(value_44)
        value_49 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, "", 1.0, "function(match){return escaperLookup[match]}", True, True, value_48, True)
        value_50 = _Cell(value_49)
        value_51 = _Vector([value_42, value_50], 2)
        local_t2p_l160_dba3228c45_51 = _Cell(value_51)
        value_53 = local_t2p_l160_dba3228c45_51
        value_54 = value_53
        value_55 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_38, value_39, value_40, value_54, True)
        value_56 = value_55
        value_57 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_26, value_56, True)
        return value_57
        value_58 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_58
        return None
    except _Return as returned:
        return returned.value

_linked_fn_chunk_react_mjs_t2p_call_3627____747af62f75 = False
def fn_chunk_react_mjs_t2p_call_3627____747af62f75(state, local_t2p_l242_b6edf2537f_0, local_t2p_l243_ca8ea9adc4_1, local_t2p_l244_a1c0e986e2_2, local_t2p_l245_2dbae27358_3, local_t2p_l246_0cb76d6b74_4, _by_value=False):
    "Generated function: fn_chunk_react_mjs_t2p_call_3627____747af62f75"
    if not _by_value:
        local_t2p_l242_b6edf2537f_0 = local_t2p_l242_b6edf2537f_0._value if not local_t2p_l242_b6edf2537f_0._state else local_t2p_l242_b6edf2537f_0.get()
        local_t2p_l243_ca8ea9adc4_1 = local_t2p_l243_ca8ea9adc4_1._value if not local_t2p_l243_ca8ea9adc4_1._state else local_t2p_l243_ca8ea9adc4_1.get()
        local_t2p_l244_a1c0e986e2_2 = local_t2p_l244_a1c0e986e2_2._value if not local_t2p_l244_a1c0e986e2_2._state else local_t2p_l244_a1c0e986e2_2.get()
        local_t2p_l245_2dbae27358_3 = local_t2p_l245_2dbae27358_3._value if not local_t2p_l245_2dbae27358_3._state else local_t2p_l245_2dbae27358_3.get()
        local_t2p_l246_0cb76d6b74_4 = local_t2p_l246_0cb76d6b74_4._value if not local_t2p_l246_0cb76d6b74_4._state else local_t2p_l246_0cb76d6b74_4.get()
    global _linked_fn_chunk_react_mjs_t2p_call_3627____747af62f75, unit_51fda80c043a, unit_a50ec028897b
    if not _linked_fn_chunk_react_mjs_t2p_call_3627____747af62f75:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from harness._translated.units.apps.web.bootstrap.chunk_react_54f301d2cb.functions import part_a as unit_a50ec028897b
        _linked_fn_chunk_react_mjs_t2p_call_3627____747af62f75 = True
    try:
        value_6 = local_t2p_l242_b6edf2537f_0
        value_7 = local_t2p_l246_0cb76d6b74_4
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l243_ca8ea9adc4_1
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l244_a1c0e986e2_2
        value_12 = _Cell(value_11)
        value_13 = local_t2p_l245_2dbae27358_3
        value_14 = _Cell(value_13)
        value_15 = local_t2p_l246_0cb76d6b74_4
        value_16 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_15, 0.0, True)
        value_17 = unit_a50ec028897b.fn_chunk_react_mjs_t2p_fn_3627____63483f06ec(state, value_6, value_8, value_10, value_12, value_14, value_16, True)
        return value_17
        return None
    except _Return as returned:
        return returned.value

_linked_fn_chunk_react_mjs_t2p_call_1638____0c8ee509d5 = False
def fn_chunk_react_mjs_t2p_call_1638____0c8ee509d5(state, local_t2p_l595_702cd2a90c_0, local_t2p_l596_a29b823e1a_1, local_t2p_l597_1c17ea01e4_2, local_t2p_l598_9c43c683aa_3, _by_value=False):
    "Generated function: fn_chunk_react_mjs_t2p_call_1638____0c8ee509d5"
    if not _by_value:
        local_t2p_l595_702cd2a90c_0 = local_t2p_l595_702cd2a90c_0._value if not local_t2p_l595_702cd2a90c_0._state else local_t2p_l595_702cd2a90c_0.get()
        local_t2p_l596_a29b823e1a_1 = local_t2p_l596_a29b823e1a_1._value if not local_t2p_l596_a29b823e1a_1._state else local_t2p_l596_a29b823e1a_1.get()
        local_t2p_l597_1c17ea01e4_2 = local_t2p_l597_1c17ea01e4_2._value if not local_t2p_l597_1c17ea01e4_2._state else local_t2p_l597_1c17ea01e4_2.get()
        local_t2p_l598_9c43c683aa_3 = local_t2p_l598_9c43c683aa_3._value if not local_t2p_l598_9c43c683aa_3._state else local_t2p_l598_9c43c683aa_3.get()
    global _linked_fn_chunk_react_mjs_t2p_call_1638____0c8ee509d5, unit_bf63f832f1f1
    if not _linked_fn_chunk_react_mjs_t2p_call_1638____0c8ee509d5:
        from harness._translated.units.apps.web.bootstrap.chunk_react_54f301d2cb.functions import part_2 as unit_bf63f832f1f1
        _linked_fn_chunk_react_mjs_t2p_call_1638____0c8ee509d5 = True
    try:
        value_5 = local_t2p_l598_9c43c683aa_3
        value_6 = _Cell(value_5)
        value_7 = local_t2p_l595_702cd2a90c_0
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l596_a29b823e1a_1
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l597_1c17ea01e4_2
        value_12 = _Cell(value_11)
        value_13 = unit_bf63f832f1f1.fn_chunk_react_mjs_t2p_fn_1638____029e97c676(state, value_6, value_8, value_10, value_12)
        return value_13
        return None
    except _Return as returned:
        return returned.value

_linked_fn_chunk_react_mjs_t2p_call_8755____63f7191098 = False
def fn_chunk_react_mjs_t2p_call_8755____63f7191098(state, local_t2p_l676_0cbaeab165_0, local_t2p_l677_94601467aa_1, local_t2p_l678_6c87c6a3ff_2, local_t2p_l679_59386d15de_3, local_t2p_l680_60d4bff0cf_4, _by_value=False):
    "Generated function: fn_chunk_react_mjs_t2p_call_8755____63f7191098"
    if not _by_value:
        local_t2p_l676_0cbaeab165_0 = local_t2p_l676_0cbaeab165_0._value if not local_t2p_l676_0cbaeab165_0._state else local_t2p_l676_0cbaeab165_0.get()
        local_t2p_l677_94601467aa_1 = local_t2p_l677_94601467aa_1._value if not local_t2p_l677_94601467aa_1._state else local_t2p_l677_94601467aa_1.get()
        local_t2p_l678_6c87c6a3ff_2 = local_t2p_l678_6c87c6a3ff_2._value if not local_t2p_l678_6c87c6a3ff_2._state else local_t2p_l678_6c87c6a3ff_2.get()
        local_t2p_l679_59386d15de_3 = local_t2p_l679_59386d15de_3._value if not local_t2p_l679_59386d15de_3._state else local_t2p_l679_59386d15de_3.get()
        local_t2p_l680_60d4bff0cf_4 = local_t2p_l680_60d4bff0cf_4._value if not local_t2p_l680_60d4bff0cf_4._state else local_t2p_l680_60d4bff0cf_4.get()
    global _linked_fn_chunk_react_mjs_t2p_call_8755____63f7191098, unit_f7fbc2355203
    if not _linked_fn_chunk_react_mjs_t2p_call_8755____63f7191098:
        from harness._translated.units.apps.web.bootstrap.chunk_react_54f301d2cb.functions import part_7 as unit_f7fbc2355203
        _linked_fn_chunk_react_mjs_t2p_call_8755____63f7191098 = True
    try:
        value_6 = local_t2p_l676_0cbaeab165_0
        value_7 = local_t2p_l680_60d4bff0cf_4
        value_8 = local_t2p_l677_94601467aa_1
        value_9 = _Cell(value_8)
        value_10 = local_t2p_l678_6c87c6a3ff_2
        value_11 = _Cell(value_10)
        value_12 = local_t2p_l679_59386d15de_3
        value_13 = unit_f7fbc2355203.fn_chunk_react_mjs_t2p_fn_8755____1bab879a79(state, value_6, value_7, value_9, value_11, value_12, True)
        return value_13
        return None
    except _Return as returned:
        return returned.value

_linked_fn_chunk_react_mjs_t2p_fn_8907____537b640810 = False
def fn_chunk_react_mjs_t2p_fn_8907____537b640810(state, local_t2p_l729_b24802e782_0, local_t2p_l730_a369769739_1, local_t2p_l731_e461b371ea_2, local_t2p_l732_e28acc78b3_3, local_t2p_l733_6213e045f8_4, local_t2p_l734_5594816b35_5, _by_value=False):
    "Generated function: fn_chunk_react_mjs_t2p_fn_8907____537b640810"
    if not _by_value:
        local_t2p_l729_b24802e782_0 = local_t2p_l729_b24802e782_0._value if not local_t2p_l729_b24802e782_0._state else local_t2p_l729_b24802e782_0.get()
        local_t2p_l734_5594816b35_5 = local_t2p_l734_5594816b35_5._value if not local_t2p_l734_5594816b35_5._state else local_t2p_l734_5594816b35_5.get()
    global _linked_fn_chunk_react_mjs_t2p_fn_8907____537b640810, unit_51fda80c043a, unit_978244ecfe9e, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_c6ab4ad0ba78, unit_d79bc5f7d0bd
    if not _linked_fn_chunk_react_mjs_t2p_fn_8907____537b640810:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from harness._translated.units.apps.web.bootstrap.chunk_react_54f301d2cb.functions import part_9 as unit_c6ab4ad0ba78
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_chunk_react_mjs_t2p_fn_8907____537b640810 = True
    try:
        value_7 = local_t2p_l729_b24802e782_0
        value_8 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_7, True)
        value_9 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_10 = local_t2p_l734_5594816b35_5
        value_11 = _Cell(value_10)
        def value_12():
            def invoke(argument0, argument1, argument2, argument3):
                return unit_c6ab4ad0ba78.fn_chunk_react_mjs_t2p_call_8954____1632c9cdda(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
            def clone():
                return value_12()
            return _Function(unit_c6ab4ad0ba78.fn_chunk_react_mjs_t2p_call_8954____1632c9cdda, invoke, clone, state._function_code(unit_c6ab4ad0ba78.fn_chunk_react_mjs_t2p_call_8954____1632c9cdda), (state, ))
        value_13 = value_12()
        value_14 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, "", 1.0, "function(child){return child}", True, True, value_13, True)
        value_15 = _Cell(value_14)
        value_16 = _Vector([value_11, value_15], 2)
        local_t2p_l735_f2e3b34d93_16 = _Cell(value_16)
        value_18 = local_t2p_l735_f2e3b34d93_16
        value_19 = value_18
        value_20 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_8, value_9, value_19, "mapChildren", True, True)
        local_t2p_l736_ceda6febf0_20 = value_20
        value_22 = local_t2p_l736_ceda6febf0_20
        value_23 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_22, True)
        if value_23:
            value_25 = local_t2p_l736_ceda6febf0_20
            value_24 = value_25
        else:
            value_26 = _Vector([], 0)
            local_t2p_l737_ae3796d40f_26 = _Cell(value_26)
            value_28 = local_t2p_l737_ae3796d40f_26
            value_29 = value_28
            value_30 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArrayNew_64670____2ea65cc3ef(state, value_29, True)
            value_24 = value_30
        value_31 = value_24
        return value_31
        value_32 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_32
        return None
    except _Return as returned:
        return returned.value

_linked_fn_chunk_react_mjs_t2p_fn_8995____e802cc8a5a = False
def fn_chunk_react_mjs_t2p_fn_8995____e802cc8a5a(state, local_t2p_l743_aba8945b7f_0, local_t2p_l744_2ee26dfba0_1, local_t2p_l745_f8b0d923a9_2, local_t2p_l746_59fb67cb5d_3, local_t2p_l747_6887dac200_4, local_t2p_l748_c69dc87999_5, _by_value=False):
    "Generated function: fn_chunk_react_mjs_t2p_fn_8995____e802cc8a5a"
    if not _by_value:
        local_t2p_l743_aba8945b7f_0 = local_t2p_l743_aba8945b7f_0._value if not local_t2p_l743_aba8945b7f_0._state else local_t2p_l743_aba8945b7f_0.get()
        local_t2p_l748_c69dc87999_5 = local_t2p_l748_c69dc87999_5._value if not local_t2p_l748_c69dc87999_5._state else local_t2p_l748_c69dc87999_5.get()
    global _linked_fn_chunk_react_mjs_t2p_fn_8995____e802cc8a5a, unit_978244ecfe9e, unit_9cf40e83cb9a, unit_a28d0c353178, unit_a3f5c78ce292, unit_d79bc5f7d0bd
    if not _linked_fn_chunk_react_mjs_t2p_fn_8995____e802cc8a5a:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_chunk_react_mjs_t2p_fn_8995____e802cc8a5a = True
    try:
        value_7 = local_t2p_l743_aba8945b7f_0
        value_8 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_7, True)
        value_9 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_10 = local_t2p_l748_c69dc87999_5
        value_11 = _Cell(value_10)
        value_12 = _Vector([value_11], 1)
        local_t2p_l749_43b5bcfde9_12 = _Cell(value_12)
        value_14 = local_t2p_l749_43b5bcfde9_12
        value_15 = value_14
        value_16 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_8, value_9, value_15, "isValidElement", True, True)
        value_17 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_16, True)
        value_18 = not (value_17)
        value_19 = value_18
        value_20 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_19,))
        value_21 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_20, True)
        if value_21:
            value_22 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "Error", True, True)
            value_23 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
            value_24 = "React.Children.only expected to receive a single React element child."
            value_25 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_24,))
            value_26 = _Cell(value_25)
            value_27 = _Vector([value_26], 1)
            local_t2p_l750_a99328a5cb_27 = _Cell(value_27)
            value_29 = local_t2p_l750_a99328a5cb_27
            value_30 = value_29
            value_31 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_22, value_23, value_30, "Error", True, True)
            raise _Thrown("_exception_e18b50ad06c684", value_31, True)
        else:
            pass
        value_32 = local_t2p_l748_c69dc87999_5
        raise _Return(value_32)
        value_33 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        raise _Return(value_33)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_chunk_react_mjs_t2p_call_8995____69eda0d702 = False
def fn_chunk_react_mjs_t2p_call_8995____69eda0d702(state, local_t2p_l751_0ff01b33b6_0, local_t2p_l752_f592c34038_1, local_t2p_l753_373fe7cb50_2, local_t2p_l754_13cbea76dc_3, local_t2p_l755_ee96717f92_4, _by_value=False):
    "Generated function: fn_chunk_react_mjs_t2p_call_8995____69eda0d702"
    if not _by_value:
        local_t2p_l751_0ff01b33b6_0 = local_t2p_l751_0ff01b33b6_0._value if not local_t2p_l751_0ff01b33b6_0._state else local_t2p_l751_0ff01b33b6_0.get()
        local_t2p_l752_f592c34038_1 = local_t2p_l752_f592c34038_1._value if not local_t2p_l752_f592c34038_1._state else local_t2p_l752_f592c34038_1.get()
        local_t2p_l753_373fe7cb50_2 = local_t2p_l753_373fe7cb50_2._value if not local_t2p_l753_373fe7cb50_2._state else local_t2p_l753_373fe7cb50_2.get()
        local_t2p_l754_13cbea76dc_3 = local_t2p_l754_13cbea76dc_3._value if not local_t2p_l754_13cbea76dc_3._state else local_t2p_l754_13cbea76dc_3.get()
        local_t2p_l755_ee96717f92_4 = local_t2p_l755_ee96717f92_4._value if not local_t2p_l755_ee96717f92_4._state else local_t2p_l755_ee96717f92_4.get()
    global _linked_fn_chunk_react_mjs_t2p_call_8995____69eda0d702, unit_51fda80c043a
    if not _linked_fn_chunk_react_mjs_t2p_call_8995____69eda0d702:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        _linked_fn_chunk_react_mjs_t2p_call_8995____69eda0d702 = True
    try:
        value_6 = local_t2p_l751_0ff01b33b6_0
        value_7 = local_t2p_l755_ee96717f92_4
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l752_f592c34038_1
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l753_373fe7cb50_2
        value_12 = _Cell(value_11)
        value_13 = local_t2p_l754_13cbea76dc_3
        value_14 = _Cell(value_13)
        value_15 = local_t2p_l755_ee96717f92_4
        value_16 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_15, 0.0, True)
        value_17 = fn_chunk_react_mjs_t2p_fn_8995____e802cc8a5a(state, value_6, value_8, value_10, value_12, value_14, value_16, True)
        return value_17
        return None
    except _Return as returned:
        return returned.value

_linked_fn_chunk_react_mjs_t2p_call_12996____df94d268a5 = False
def fn_chunk_react_mjs_t2p_call_12996____df94d268a5(state, local_t2p_l1141_7fa8b14fcb_0, local_t2p_l1142_1894439895_1, local_t2p_l1143_8eebfb4069_2, local_t2p_l1144_c87b11c899_3, local_t2p_l1145_410750a4d8_4, _by_value=False):
    "Generated function: fn_chunk_react_mjs_t2p_call_12996____df94d268a5"
    if not _by_value:
        local_t2p_l1141_7fa8b14fcb_0 = local_t2p_l1141_7fa8b14fcb_0._value if not local_t2p_l1141_7fa8b14fcb_0._state else local_t2p_l1141_7fa8b14fcb_0.get()
        local_t2p_l1142_1894439895_1 = local_t2p_l1142_1894439895_1._value if not local_t2p_l1142_1894439895_1._state else local_t2p_l1142_1894439895_1.get()
        local_t2p_l1143_8eebfb4069_2 = local_t2p_l1143_8eebfb4069_2._value if not local_t2p_l1143_8eebfb4069_2._state else local_t2p_l1143_8eebfb4069_2.get()
        local_t2p_l1144_c87b11c899_3 = local_t2p_l1144_c87b11c899_3._value if not local_t2p_l1144_c87b11c899_3._state else local_t2p_l1144_c87b11c899_3.get()
        local_t2p_l1145_410750a4d8_4 = local_t2p_l1145_410750a4d8_4._value if not local_t2p_l1145_410750a4d8_4._state else local_t2p_l1145_410750a4d8_4.get()
    global _linked_fn_chunk_react_mjs_t2p_call_12996____df94d268a5, unit_448534836553, unit_51fda80c043a
    if not _linked_fn_chunk_react_mjs_t2p_call_12996____df94d268a5:
        from harness._translated.units.apps.web.bootstrap.chunk_react_54f301d2cb.functions import part_5 as unit_448534836553
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        _linked_fn_chunk_react_mjs_t2p_call_12996____df94d268a5 = True
    try:
        value_6 = local_t2p_l1141_7fa8b14fcb_0
        value_7 = local_t2p_l1145_410750a4d8_4
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l1142_1894439895_1
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l1143_8eebfb4069_2
        value_12 = _Cell(value_11)
        value_13 = local_t2p_l1144_c87b11c899_3
        value_14 = _Cell(value_13)
        value_15 = local_t2p_l1145_410750a4d8_4
        value_16 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_15, 0.0, True)
        value_17 = local_t2p_l1145_410750a4d8_4
        value_18 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_17, 1.0, True)
        value_19 = local_t2p_l1145_410750a4d8_4
        value_20 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_19, 2.0, True)
        value_21 = unit_448534836553.fn_chunk_react_mjs_t2p_fn_12996____efc67562a3(state, value_6, value_8, value_10, value_12, value_14, value_16, value_18, value_20, True)
        return value_21
        return None
    except _Return as returned:
        return returned.value
