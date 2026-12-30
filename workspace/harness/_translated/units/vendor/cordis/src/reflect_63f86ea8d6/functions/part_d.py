# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from harness._translated._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _leave, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from harness._translated import _values as _storage
_linked_fn_vendor_cordis_src_reflect_ts_t2p_fn_1617_fcf886e37e = False
def fn_vendor_cordis_src_reflect_ts_t2p_fn_1617_fcf886e37e(state, local_t2p_l531_fc838e851f_0, local_t2p_l532_691e756ac2_1, local_t2p_l533_ecda6dd5e5_2, local_t2p_l534_4bfc2a95c8_3, local_t2p_l535_ce7ac7303c_4, local_t2p_l536_9efe786c56_5, local_t2p_l537_b6bbef3564_6, _by_value=False):
    "Generated function: fn_vendor_cordis_src_reflect_ts_t2p_fn_1617_fcf886e37e"
    if not _by_value:
        local_t2p_l532_691e756ac2_1 = local_t2p_l532_691e756ac2_1._value if not local_t2p_l532_691e756ac2_1._state else local_t2p_l532_691e756ac2_1.get()
        local_t2p_l533_ecda6dd5e5_2 = local_t2p_l533_ecda6dd5e5_2._value if not local_t2p_l533_ecda6dd5e5_2._state else local_t2p_l533_ecda6dd5e5_2.get()
        local_t2p_l537_b6bbef3564_6 = local_t2p_l537_b6bbef3564_6._value if not local_t2p_l537_b6bbef3564_6._state else local_t2p_l537_b6bbef3564_6.get()
    global _linked_fn_vendor_cordis_src_reflect_ts_t2p_fn_1617_fcf886e37e, unit_978244ecfe9e, unit_d79bc5f7d0bd
    if not _linked_fn_vendor_cordis_src_reflect_ts_t2p_fn_1617_fcf886e37e:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_vendor_cordis_src_reflect_ts_t2p_fn_1617_fcf886e37e = True
    try:
        value_8 = local_t2p_l532_691e756ac2_1
        value_9 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_10 = local_t2p_l537_b6bbef3564_6
        value_11 = _Cell(value_10)
        value_12 = local_t2p_l533_ecda6dd5e5_2
        value_13 = value_12
        value_14 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_13,))
        value_15 = _Cell(value_14)
        value_16 = _Vector([value_11, value_15], 2)
        local_t2p_l538_5b7157ca52_16 = _Cell(value_16)
        value_18 = local_t2p_l538_5b7157ca52_16
        value_19 = value_18
        value_20 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_8, value_9, value_19, "filter", True, True)
        return value_20
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_cordis_src_reflect_ts_t2p_call_17_31ff98de6a = False
def fn_vendor_cordis_src_reflect_ts_t2p_call_17_31ff98de6a(state, local_t2p_l709_b1faa52625_0, local_t2p_l710_4392852b6a_1, local_t2p_l711_e6ca9a797e_2, _by_value=False):
    "Generated function: fn_vendor_cordis_src_reflect_ts_t2p_call_17_31ff98de6a"
    if not _by_value:
        local_t2p_l709_b1faa52625_0 = local_t2p_l709_b1faa52625_0._value if not local_t2p_l709_b1faa52625_0._state else local_t2p_l709_b1faa52625_0.get()
        local_t2p_l710_4392852b6a_1 = local_t2p_l710_4392852b6a_1._value if not local_t2p_l710_4392852b6a_1._state else local_t2p_l710_4392852b6a_1.get()
        local_t2p_l711_e6ca9a797e_2 = local_t2p_l711_e6ca9a797e_2._value if not local_t2p_l711_e6ca9a797e_2._state else local_t2p_l711_e6ca9a797e_2.get()
    global _linked_fn_vendor_cordis_src_reflect_ts_t2p_call_17_31ff98de6a, unit_51fda80c043a, unit_abed5a0c2429
    if not _linked_fn_vendor_cordis_src_reflect_ts_t2p_call_17_31ff98de6a:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from harness._translated.units.vendor.cordis.src.reflect_63f86ea8d6.functions import part_5 as unit_abed5a0c2429
        _linked_fn_vendor_cordis_src_reflect_ts_t2p_call_17_31ff98de6a = True
    try:
        value_4 = local_t2p_l709_b1faa52625_0
        value_5 = local_t2p_l710_4392852b6a_1
        value_6 = local_t2p_l711_e6ca9a797e_2
        value_7 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_6, 0.0, True)
        value_8 = unit_abed5a0c2429.fn_vendor_cordis_src_reflect_ts_t2p_method__d08948fc2a(state, value_4, value_5, value_7, True)
        return value_8
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_cordis_src_reflect_ts_t2p_method__2767247523 = False
def fn_vendor_cordis_src_reflect_ts_t2p_method__2767247523(state, local_t2p_l921_7b8cf40a5a_0, local_t2p_l922_ec6882db8b_1, local_t2p_l923_8eaca52f49_2, local_t2p_l924_90476d8159_3, _by_value=False):
    "Generated function: fn_vendor_cordis_src_reflect_ts_t2p_method__2767247523"
    if not _by_value:
        local_t2p_l921_7b8cf40a5a_0 = local_t2p_l921_7b8cf40a5a_0._value if not local_t2p_l921_7b8cf40a5a_0._state else local_t2p_l921_7b8cf40a5a_0.get()
        local_t2p_l922_ec6882db8b_1 = local_t2p_l922_ec6882db8b_1._value if not local_t2p_l922_ec6882db8b_1._state else local_t2p_l922_ec6882db8b_1.get()
        local_t2p_l923_8eaca52f49_2 = local_t2p_l923_8eaca52f49_2._value if not local_t2p_l923_8eaca52f49_2._state else local_t2p_l923_8eaca52f49_2.get()
        local_t2p_l924_90476d8159_3 = local_t2p_l924_90476d8159_3._value if not local_t2p_l924_90476d8159_3._state else local_t2p_l924_90476d8159_3.get()
    global _linked_fn_vendor_cordis_src_reflect_ts_t2p_method__2767247523, unit_0318d9b8e7b9, unit_51fda80c043a, unit_7b3fe7ddb961, unit_978244ecfe9e, unit_9c1b629d12e9, unit_9cf40e83cb9a, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_d79bc5f7d0bd, unit_fa6768f26563
    if not _linked_fn_vendor_cordis_src_reflect_ts_t2p_method__2767247523:
        from harness._translated.units.vendor.cordis.src.reflect_63f86ea8d6.functions import part_1 as unit_0318d9b8e7b9
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source import generator_efec86af95 as unit_9c1b629d12e9
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_vendor_cordis_src_reflect_ts_t2p_method__2767247523 = True
    try:
        value_5 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "self", False, True)
        local_t2p_l925_62f5dd8f2e_5 = value_5
        value_7 = local_t2p_l925_62f5dd8f2e_5
        value_8 = local_t2p_l922_ec6882db8b_1
        value_9 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_7, value_8, True)
        value_10 = local_t2p_l922_ec6882db8b_1
        value_11 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_10, "ctx", True)
        value_12 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_11, "fiber", True)
        local_t2p_l926_b296909323_12 = value_12
        value_14 = local_t2p_l926_b296909323_12
        value_15 = "effect"
        value_16 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_15,))
        value_17 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_14, value_16, True)
        local_t2p_l927_7bd715d3ff_17 = value_17
        value_19 = local_t2p_l926_b296909323_12
        value_20 = local_t2p_l927_7bd715d3ff_17
        value_21 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_19, value_20, True)
        local_t2p_l928_9ea648a8e3_21 = value_21
        value_23 = local_t2p_l928_9ea648a8e3_21
        value_24 = local_t2p_l926_b296909323_12
        value_25 = local_t2p_l927_7bd715d3ff_17
        value_26 = local_t2p_l923_8eaca52f49_2
        value_27 = _Cell(value_26)
        value_28 = local_t2p_l924_90476d8159_3
        value_29 = _Cell(value_28)
        value_30 = local_t2p_l925_62f5dd8f2e_5
        value_31 = _Cell(value_30)
        value_32 = local_t2p_l921_7b8cf40a5a_0
        value_33 = _Cell(value_32)
        def value_34(capture0, capture1, capture2, capture3):
            def invoke(argument4, argument5, argument6):
                return unit_0318d9b8e7b9.fn_vendor_cordis_src_reflect_ts_t2p_generat_75d569ebc8(state, capture0, capture1, capture2, capture3, _Cell(argument4), _Cell(argument5), _Cell(argument6))
            def clone():
                value_35 = capture0._value if not capture0._state else capture0.get()
                value_36 = _storage._copy_e18b50ad06c684(value_35, True)
                value_37 = _Cell(value_36)
                value_38 = capture1._value if not capture1._state else capture1.get()
                value_39 = _storage._copy_e18b50ad06c684(value_38, True)
                value_40 = _Cell(value_39)
                value_41 = capture2._value if not capture2._state else capture2.get()
                value_42 = _Cell(value_41)
                value_43 = capture3._value if not capture3._state else capture3.get()
                value_44 = _Cell(value_43)
                return value_34(value_37, value_40, value_42, value_44)
            return _Function(unit_0318d9b8e7b9.fn_vendor_cordis_src_reflect_ts_t2p_generat_75d569ebc8, invoke, clone, state._function_code(unit_0318d9b8e7b9.fn_vendor_cordis_src_reflect_ts_t2p_generat_75d569ebc8), (state, capture0, capture1, capture2, capture3,))
        value_45 = value_34(value_27, value_29, value_31, value_33)
        value_46 = unit_9c1b629d12e9.fn_t2p_rt_generator_ts_jsGeneratorFunction__23a17afd59(state, "", "", value_45, True)
        value_47 = _Cell(value_46)
        value_48 = "ctx.mixin("
        value_49 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_48,))
        value_50 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "JSON", True, True)
        local_t2p_l929_04d031ed53_50 = value_50
        value_52 = local_t2p_l929_04d031ed53_50
        value_53 = "stringify"
        value_54 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_53,))
        value_55 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_52, value_54, True)
        local_t2p_l930_8fc8a77fd2_55 = value_55
        value_57 = local_t2p_l929_04d031ed53_50
        value_58 = local_t2p_l930_8fc8a77fd2_55
        value_59 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_57, value_58, True)
        local_t2p_l931_ee078de018_59 = value_59
        value_61 = local_t2p_l931_ee078de018_59
        value_62 = local_t2p_l929_04d031ed53_50
        value_63 = local_t2p_l930_8fc8a77fd2_55
        value_64 = local_t2p_l923_8eaca52f49_2
        value_65 = _Cell(value_64)
        value_66 = _Vector([value_65], 1)
        local_t2p_l932_91bedf4b7a_66 = _Cell(value_66)
        value_68 = local_t2p_l932_91bedf4b7a_66
        value_69 = value_68
        value_70 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_61, value_62, value_63, value_69, True)
        value_71 = value_70
        value_72 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTemplateText_160751____a35373537a(state, value_71, True)
        value_73 = ")"
        value_74 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_73,))
        value_75 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_72, value_74, True)
        value_76 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_49, value_75, True)
        value_77 = _Cell(value_76)
        value_78 = _Vector([value_47, value_77], 2)
        local_t2p_l933_33669da8e1_78 = _Cell(value_78)
        value_80 = local_t2p_l933_33669da8e1_78
        value_81 = value_80
        value_82 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_23, value_24, value_25, value_81, True)
        value_83 = value_82
        return value_83
        value_84 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_84
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_cordis_src_reflect_ts_ReflectServ_320df1a538 = False
def fn_vendor_cordis_src_reflect_ts_ReflectServ_320df1a538(state):
    "Generated function: fn_vendor_cordis_src_reflect_ts_ReflectServ_320df1a538"
    global _linked_fn_vendor_cordis_src_reflect_ts_ReflectServ_320df1a538, unit_fa6768f26563
    if not _linked_fn_vendor_cordis_src_reflect_ts_ReflectServ_320df1a538:
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_vendor_cordis_src_reflect_ts_ReflectServ_320df1a538 = True
    try:
        value_1 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "ReflectService", True, True)
        return value_1
        return None
    except _Return as returned:
        return returned.value
