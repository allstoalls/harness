# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_npm_zod._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _leave, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_npm_zod import _values as _storage
_linked_fn____npm_cache_packages_e149b34141797f1bdf_2a2d810b05 = False
def fn____npm_cache_packages_e149b34141797f1bdf_2a2d810b05(state, local_t2p_l361_5f6d7b4964_0, local_t2p_l362_879b73cb89_1, local_t2p_l363_609a962c3d_2, local_t2p_l364_986e6144f4_3, local_t2p_l365_dc11485d25_4, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_2a2d810b05"
    if not _by_value:
        local_t2p_l364_986e6144f4_3 = local_t2p_l364_986e6144f4_3._value if not local_t2p_l364_986e6144f4_3._state else local_t2p_l364_986e6144f4_3.get()
        local_t2p_l365_dc11485d25_4 = local_t2p_l365_dc11485d25_4._value if not local_t2p_l365_dc11485d25_4._state else local_t2p_l365_dc11485d25_4.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_2a2d810b05, unit_2fd2b32da27f, unit_51fda80c043a, unit_73e301235121, unit_7b3fe7ddb961, unit_978244ecfe9e, unit_9cf40e83cb9a, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_c5fed1039dd5, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_2a2d810b05:
        from pcc_npm_zod.units.v4.core import compile_d5b4072fe4 as unit_2fd2b32da27f
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_2a2d810b05 = True
    try:
        value_6 = local_t2p_l364_986e6144f4_3
        value_7 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsTypeof_133334____fcc7812e26(state, value_6, True)
        value_8 = value_7
        value_9 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_8,))
        value_10 = "number"
        value_11 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_10,))
        value_12 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_9, value_11, True)
        value_13 = not (value_12)
        value_14 = value_13
        value_15 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_14,))
        local_t2p_l366_a68c10f84e_15 = value_15
        value_17 = local_t2p_l366_a68c10f84e_15
        value_18 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_17, True)
        if value_18:
            value_20 = local_t2p_l366_a68c10f84e_15
            value_19 = value_20
        else:
            value_21 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "Number", True, True)
            local_t2p_l367_14d9630820_21 = value_21
            value_23 = local_t2p_l367_14d9630820_21
            value_24 = "isFinite"
            value_25 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_24,))
            value_26 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_23, value_25, True)
            local_t2p_l368_362cc58a57_26 = value_26
            value_28 = local_t2p_l367_14d9630820_21
            value_29 = local_t2p_l368_362cc58a57_26
            value_30 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_28, value_29, True)
            local_t2p_l369_94f30f14f9_30 = value_30
            value_32 = local_t2p_l369_94f30f14f9_30
            value_33 = local_t2p_l367_14d9630820_21
            value_34 = local_t2p_l368_362cc58a57_26
            value_35 = local_t2p_l364_986e6144f4_3
            value_36 = _Cell(value_35)
            value_37 = _Vector([value_36], 1)
            local_t2p_l370_2b87c65c33_37 = _Cell(value_37)
            value_39 = local_t2p_l370_2b87c65c33_37
            value_40 = value_39
            value_41 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_32, value_33, value_34, value_40, True)
            value_42 = value_41
            value_43 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_42, True)
            value_44 = not (value_43)
            value_45 = value_44
            value_46 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_45,))
            value_19 = value_46
        value_47 = value_19
        value_48 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_47, True)
        if value_48:
            value_49 = state.global____npm_cache_packages_e149b34141797f1bdf_d13e0cabbb
            value_49 = value_49._value if not value_49._state else value_49.get()
            value_50 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_49, "ZodCompileUnsupportedError", True)
            value_51 = ""
            value_52 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_51,))
            value_53 = local_t2p_l365_dc11485d25_4
            value_54 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTemplateText_160751____a35373537a(state, value_53, True)
            value_55 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_52, value_54, True)
            value_56 = " bound of type "
            value_57 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_56,))
            value_58 = local_t2p_l364_986e6144f4_3
            value_59 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsTypeof_133334____fcc7812e26(state, value_58, True)
            value_60 = value_59
            value_61 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_60,))
            value_62 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTemplateText_160751____a35373537a(state, value_61, True)
            value_63 = ""
            value_64 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_63,))
            value_65 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_62, value_64, True)
            value_66 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_57, value_65, True)
            value_67 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_55, value_66, True)
            value_68 = _Cell(value_67)
            value_69 = _Vector([value_68], 1)
            local_t2p_l371_6ecd3c440e_69 = _Cell(value_69)
            value_71 = local_t2p_l371_6ecd3c440e_69
            value_72 = value_71
            value_73 = unit_73e301235121.fn_t2p_rt_core_ts_jsConstruct_93262____3fd04064d5(state, value_50, value_72, True)
            raise _Thrown("_exception_e18b50ad06c684", value_73, True)
        else:
            pass
        value_74 = ""
        value_75 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_74,))
        value_76 = local_t2p_l364_986e6144f4_3
        value_77 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTemplateText_160751____a35373537a(state, value_76, True)
        value_78 = ""
        value_79 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_78,))
        value_80 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_77, value_79, True)
        value_81 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_75, value_80, True)
        raise _Return(value_81)
        value_82 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        raise _Return(value_82)
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_c31c906f3b = False
def fn____npm_cache_packages_e149b34141797f1bdf_c31c906f3b(state, local_t2p_l419_2e543eb58d_0, local_t2p_l420_2323411c5e_1, local_t2p_l421_8683cd7679_2, local_t2p_l422_e0d8907585_3, local_t2p_l423_fc274b76e1_4, local_t2p_l424_7b20a309d4_5, local_t2p_l425_ecf64a3b95_6, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_c31c906f3b"
    if not _by_value:
        local_t2p_l422_e0d8907585_3 = local_t2p_l422_e0d8907585_3._value if not local_t2p_l422_e0d8907585_3._state else local_t2p_l422_e0d8907585_3.get()
        local_t2p_l423_fc274b76e1_4 = local_t2p_l423_fc274b76e1_4._value if not local_t2p_l423_fc274b76e1_4._state else local_t2p_l423_fc274b76e1_4.get()
        local_t2p_l424_7b20a309d4_5 = local_t2p_l424_7b20a309d4_5._value if not local_t2p_l424_7b20a309d4_5._state else local_t2p_l424_7b20a309d4_5.get()
        local_t2p_l425_ecf64a3b95_6 = local_t2p_l425_ecf64a3b95_6._value if not local_t2p_l425_ecf64a3b95_6._state else local_t2p_l425_ecf64a3b95_6.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_c31c906f3b, unit_27fa1200fdb8, unit_2fd2b32da27f, unit_444b26dc5b65, unit_51fda80c043a, unit_5f1acd6a945c, unit_73e301235121, unit_7b3fe7ddb961, unit_932fa0dc201b, unit_978244ecfe9e, unit_9cf40e83cb9a, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_c5fed1039dd5, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_c31c906f3b:
        from pcc_npm_zod.units.v4.core import util_ddfb7f8cc2 as unit_27fa1200fdb8
        from pcc_npm_zod.units.v4.core import compile_d5b4072fe4 as unit_2fd2b32da27f
        from pcc_npm_zod.units.v4.core.compile_d5b4072fe4.functions import part_b as unit_444b26dc5b65
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_npm_zod.units.v4.core.compile_d5b4072fe4.functions import part_0 as unit_932fa0dc201b
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_c31c906f3b = True
    try:
        value_8 = local_t2p_l424_7b20a309d4_5
        value_9 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_8, "value", True)
        value_10 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsTypeof_133334____fcc7812e26(state, value_9, True)
        value_11 = value_10
        value_12 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_11,))
        value_13 = "bigint"
        value_14 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_13,))
        value_15 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_12, value_14, True)
        value_16 = value_15
        value_17 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_16,))
        value_18 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_17, True)
        if value_18:
            value_19 = local_t2p_l424_7b20a309d4_5
            value_20 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_19, "value", True)
            value_21 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "BigInt", True, True)
            value_22 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
            value_23 = 0.0
            value_24 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_23,))
            value_25 = _Cell(value_24)
            value_26 = _Vector([value_25], 1)
            local_t2p_l426_7af04a8f4d_26 = _Cell(value_26)
            value_28 = local_t2p_l426_7af04a8f4d_26
            value_29 = value_28
            value_30 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_21, value_22, value_29, "BigInt", True, True)
            value_31 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_20, value_30, True)
            value_32 = value_31
            value_33 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_32,))
            value_34 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_33, True)
            if value_34:
                value_35 = state.global____npm_cache_packages_e149b34141797f1bdf_d13e0cabbb
                value_35 = value_35._value if not value_35._state else value_35.get()
                value_36 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_35, "ZodCompileUnsupportedError", True)
                value_37 = "multiple_of check with a zero divisor"
                value_38 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_37,))
                value_39 = _Cell(value_38)
                value_40 = _Vector([value_39], 1)
                local_t2p_l427_7597dba74e_40 = _Cell(value_40)
                value_42 = local_t2p_l427_7597dba74e_40
                value_43 = value_42
                value_44 = unit_73e301235121.fn_t2p_rt_core_ts_jsConstruct_93262____3fd04064d5(state, value_36, value_43, True)
                raise _Thrown("_exception_e18b50ad06c684", value_44, True)
            else:
                pass
            value_45 = local_t2p_l422_e0d8907585_3
            local_t2p_l428_bb839307d8_45 = value_45
            value_47 = local_t2p_l428_bb839307d8_45
            value_48 = "write"
            value_49 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_48,))
            value_50 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_47, value_49, True)
            local_t2p_l429_566fb868c4_50 = value_50
            value_52 = local_t2p_l428_bb839307d8_45
            value_53 = local_t2p_l429_566fb868c4_50
            value_54 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_52, value_53, True)
            local_t2p_l430_688a88d892_54 = value_54
            value_56 = local_t2p_l430_688a88d892_54
            value_57 = local_t2p_l428_bb839307d8_45
            value_58 = local_t2p_l429_566fb868c4_50
            value_59 = "if ("
            value_60 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_59,))
            value_61 = local_t2p_l425_ecf64a3b95_6
            value_62 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTemplateText_160751____a35373537a(state, value_61, True)
            value_63 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_60, value_62, True)
            value_64 = " % "
            value_65 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_64,))
            value_66 = local_t2p_l424_7b20a309d4_5
            value_67 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_66, "value", True)
            value_68 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTemplateText_160751____a35373537a(state, value_67, True)
            value_69 = "n !== 0n) return INVALID;"
            value_70 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_69,))
            value_71 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_68, value_70, True)
            value_72 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_65, value_71, True)
            value_73 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_63, value_72, True)
            value_74 = _Cell(value_73)
            value_75 = _Vector([value_74], 1)
            local_t2p_l431_a3c7a6ae7b_75 = _Cell(value_75)
            value_77 = local_t2p_l431_a3c7a6ae7b_75
            value_78 = value_77
            value_79 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_56, value_57, value_58, value_78, True)
            value_80 = value_79
        else:
            value_81 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "remainder", False, True)
            local_t2p_l432_a407c87dff_81 = value_81
            value_83 = local_t2p_l432_a407c87dff_81
            def value_84():
                def invoke(argument0, argument1, argument2, argument3):
                    return unit_932fa0dc201b.fn____npm_cache_packages_e149b34141797f1bdf_ed1db57fcd(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                def clone():
                    return value_84()
                return _Function(unit_932fa0dc201b.fn____npm_cache_packages_e149b34141797f1bdf_ed1db57fcd, invoke, clone, state._function_code(unit_932fa0dc201b.fn____npm_cache_packages_e149b34141797f1bdf_ed1db57fcd), (state, ))
            value_85 = value_84()
            value_86 = unit_73e301235121.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_4417b5a705(state, "___npm_cache_packages_e149b34141797f1bdf7181e56e30667a353ec3e85b0e7585c78692f24071ee73c11dc3b64aa3dba401bcb276dd83e5ec7b8a5179f47df2182316020c088fd484_package_v4_core_compile_js:10185", "addConstant", 2.0, "function addConstant(ctx, value) {\n    // Check if we already have this constant\n    for (const [name, v] of ctx.constants) {\n        if (v === value)\n            return name;\n    }\n    const name = `c${ctx.constantCounter++}`;\n    ctx.constants.set(name, value);\n    return name;\n}", True, True, value_85, True)
            value_87 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
            value_88 = local_t2p_l423_fc274b76e1_4
            value_89 = _Cell(value_88)
            value_90 = state.global____npm_cache_packages_e149b34141797f1bdf_c2a4b062bd
            value_90 = value_90._value if not value_90._state else value_90.get()
            value_91 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleGetName_7e1a8f3bbb(state, value_90, True)
            value_92 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_91, "floatSafeRemainder", True)
            value_93 = _Cell(value_92)
            value_94 = _Vector([value_89, value_93], 2)
            local_t2p_l433_9754cc4ce1_94 = _Cell(value_94)
            value_96 = local_t2p_l433_9754cc4ce1_94
            value_97 = value_96
            value_98 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_86, value_87, value_97, "addConstant", True, True)
            value_99 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_83, value_98, True)
            value_100 = local_t2p_l422_e0d8907585_3
            local_t2p_l434_82ee72bd7a_100 = value_100
            value_102 = local_t2p_l434_82ee72bd7a_100
            value_103 = "write"
            value_104 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_103,))
            value_105 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_102, value_104, True)
            local_t2p_l435_db9aa165d2_105 = value_105
            value_107 = local_t2p_l434_82ee72bd7a_100
            value_108 = local_t2p_l435_db9aa165d2_105
            value_109 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_107, value_108, True)
            local_t2p_l436_f9299e6a57_109 = value_109
            value_111 = local_t2p_l436_f9299e6a57_109
            value_112 = local_t2p_l434_82ee72bd7a_100
            value_113 = local_t2p_l435_db9aa165d2_105
            value_114 = "if ("
            value_115 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_114,))
            value_116 = local_t2p_l432_a407c87dff_81
            value_117 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_116, True)
            value_118 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTemplateText_160751____a35373537a(state, value_117, True)
            value_119 = "("
            value_120 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_119,))
            value_121 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_118, value_120, True)
            value_122 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_115, value_121, True)
            value_123 = local_t2p_l425_ecf64a3b95_6
            value_124 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTemplateText_160751____a35373537a(state, value_123, True)
            value_125 = ", "
            value_126 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_125,))
            value_127 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_124, value_126, True)
            def value_128():
                def invoke(argument0, argument1, argument2, argument3):
                    return unit_444b26dc5b65.fn____npm_cache_packages_e149b34141797f1bdf_36ccff0656(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                def clone():
                    return value_128()
                return _Function(unit_444b26dc5b65.fn____npm_cache_packages_e149b34141797f1bdf_36ccff0656, invoke, clone, state._function_code(unit_444b26dc5b65.fn____npm_cache_packages_e149b34141797f1bdf_36ccff0656), (state, ))
            value_129 = value_128()
            value_130 = unit_73e301235121.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_4417b5a705(state, "___npm_cache_packages_e149b34141797f1bdf7181e56e30667a353ec3e85b0e7585c78692f24071ee73c11dc3b64aa3dba401bcb276dd83e5ec7b8a5179f47df2182316020c088fd484_package_v4_core_compile_js:18392", "numericOperand", 2.0, "function numericOperand(value, label) {\n    if (typeof value !== \"number\" || !Number.isFinite(value)) {\n        throw new ZodCompileUnsupportedError(`${label} bound of type ${typeof value}`);\n    }\n    return `${value}`;\n}", True, True, value_129, True)
            value_131 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
            def value_132():
                nonlocal local_t2p_l422_e0d8907585_3, local_t2p_l423_fc274b76e1_4, local_t2p_l424_7b20a309d4_5, local_t2p_l425_ecf64a3b95_6
                value_133 = local_t2p_l424_7b20a309d4_5
                value_134 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_133, "value", True)
                value_135 = _Cell(value_134)
                value_136 = "multiple_of"
                value_137 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_136,))
                value_138 = _Cell(value_137)
                value_139 = _Vector([value_135, value_138], 2)
                local_t2p_l437_889804e607_139 = _Cell(value_139)
                value_141 = local_t2p_l437_889804e607_139
                value_142 = value_141
                return value_142
            value_143 = value_132()
            value_144 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_130, value_131, value_143, "numericOperand", True, True)
            value_145 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTemplateText_160751____a35373537a(state, value_144, True)
            value_146 = ") !== 0) return INVALID;"
            value_147 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_146,))
            value_148 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_145, value_147, True)
            value_149 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_127, value_148, True)
            value_150 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_122, value_149, True)
            value_151 = _Cell(value_150)
            value_152 = _Vector([value_151], 1)
            local_t2p_l438_aa2616c465_152 = _Cell(value_152)
            value_154 = local_t2p_l438_aa2616c465_152
            value_155 = value_154
            value_156 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_111, value_112, value_113, value_155, True)
            value_157 = value_156
        value_158 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        raise _Return(value_158)
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_866825cb10 = False
def fn____npm_cache_packages_e149b34141797f1bdf_866825cb10(state, local_t2p_l980_a8ab78fe8b_0, local_t2p_l981_fdcc19d9fb_1, local_t2p_l982_9f3ce3e41f_2, local_t2p_l983_a39571ced0_3, local_t2p_l984_4cbc439eff_4, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_866825cb10"
    if not _by_value:
        local_t2p_l983_a39571ced0_3 = local_t2p_l983_a39571ced0_3._value if not local_t2p_l983_a39571ced0_3._state else local_t2p_l983_a39571ced0_3.get()
        local_t2p_l984_4cbc439eff_4 = local_t2p_l984_4cbc439eff_4._value if not local_t2p_l984_4cbc439eff_4._state else local_t2p_l984_4cbc439eff_4.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_866825cb10, unit_51fda80c043a, unit_7b3fe7ddb961, unit_978244ecfe9e, unit_ac2a4879f67a, unit_d79bc5f7d0bd
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_866825cb10:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_866825cb10 = True
    try:
        value_6 = local_t2p_l983_a39571ced0_3
        local_t2p_l985_b7ab385b8e_6 = value_6
        value_8 = local_t2p_l985_b7ab385b8e_6
        value_9 = "write"
        value_10 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_9,))
        value_11 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_8, value_10, True)
        local_t2p_l986_7abf4359b2_11 = value_11
        value_13 = local_t2p_l985_b7ab385b8e_6
        value_14 = local_t2p_l986_7abf4359b2_11
        value_15 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_13, value_14, True)
        local_t2p_l987_128bf4d0e4_15 = value_15
        value_17 = local_t2p_l987_128bf4d0e4_15
        value_18 = local_t2p_l985_b7ab385b8e_6
        value_19 = local_t2p_l986_7abf4359b2_11
        value_20 = "if ("
        value_21 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_20,))
        value_22 = local_t2p_l984_4cbc439eff_4
        value_23 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTemplateText_160751____a35373537a(state, value_22, True)
        value_24 = " !== undefined) return INVALID;"
        value_25 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_24,))
        value_26 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_23, value_25, True)
        value_27 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_21, value_26, True)
        value_28 = _Cell(value_27)
        value_29 = _Vector([value_28], 1)
        local_t2p_l988_22dce53925_29 = _Cell(value_29)
        value_31 = local_t2p_l988_22dce53925_29
        value_32 = value_31
        value_33 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_17, value_18, value_19, value_32, True)
        value_34 = value_33
        value_35 = local_t2p_l984_4cbc439eff_4
        return value_35
        value_36 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_36
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_489cf67a16 = False
def fn____npm_cache_packages_e149b34141797f1bdf_489cf67a16(state, local_t2p_l989_7163d6439f_0, local_t2p_l990_71e5d6f3a1_1, local_t2p_l991_c63456b38a_2, local_t2p_l992_84ffb169fd_3, local_t2p_l993_41c02d6681_4, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_489cf67a16"
    if not _by_value:
        local_t2p_l992_84ffb169fd_3 = local_t2p_l992_84ffb169fd_3._value if not local_t2p_l992_84ffb169fd_3._state else local_t2p_l992_84ffb169fd_3.get()
        local_t2p_l993_41c02d6681_4 = local_t2p_l993_41c02d6681_4._value if not local_t2p_l993_41c02d6681_4._state else local_t2p_l993_41c02d6681_4.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_489cf67a16, unit_51fda80c043a, unit_7b3fe7ddb961, unit_978244ecfe9e, unit_ac2a4879f67a, unit_d79bc5f7d0bd
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_489cf67a16:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_489cf67a16 = True
    try:
        value_6 = local_t2p_l992_84ffb169fd_3
        local_t2p_l994_e408dcbc06_6 = value_6
        value_8 = local_t2p_l994_e408dcbc06_6
        value_9 = "write"
        value_10 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_9,))
        value_11 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_8, value_10, True)
        local_t2p_l995_e0740b51c7_11 = value_11
        value_13 = local_t2p_l994_e408dcbc06_6
        value_14 = local_t2p_l995_e0740b51c7_11
        value_15 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_13, value_14, True)
        local_t2p_l996_fe74c5e2ac_15 = value_15
        value_17 = local_t2p_l996_fe74c5e2ac_15
        value_18 = local_t2p_l994_e408dcbc06_6
        value_19 = local_t2p_l995_e0740b51c7_11
        value_20 = "if (typeof "
        value_21 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_20,))
        value_22 = local_t2p_l993_41c02d6681_4
        value_23 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTemplateText_160751____a35373537a(state, value_22, True)
        value_24 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_21, value_23, True)
        value_25 = " !== \"number\" || !Number.isNaN("
        value_26 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_25,))
        value_27 = local_t2p_l993_41c02d6681_4
        value_28 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTemplateText_160751____a35373537a(state, value_27, True)
        value_29 = ")) return INVALID;"
        value_30 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_29,))
        value_31 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_28, value_30, True)
        value_32 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_26, value_31, True)
        value_33 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_24, value_32, True)
        value_34 = _Cell(value_33)
        value_35 = _Vector([value_34], 1)
        local_t2p_l997_2b492acdb8_35 = _Cell(value_35)
        value_37 = local_t2p_l997_2b492acdb8_35
        value_38 = value_37
        value_39 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_17, value_18, value_19, value_38, True)
        value_40 = value_39
        value_41 = local_t2p_l993_41c02d6681_4
        return value_41
        value_42 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_42
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_88b78055d6 = False
def fn____npm_cache_packages_e149b34141797f1bdf_88b78055d6(state, local_t2p_l1214_d0c12f42cc_0, local_t2p_l1215_3a5ab4ce02_1, local_t2p_l1216_857f50a0c3_2, local_t2p_l1217_1b81d688bf_3, local_t2p_l1218_4fbac1cb27_4, local_t2p_l1219_c8cb06d6da_5, local_t2p_l1220_2a7be5cfb2_6, local_t2p_l1221_e72ebc42ad_7, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_88b78055d6"
    if not _by_value:
        local_t2p_l1217_1b81d688bf_3 = local_t2p_l1217_1b81d688bf_3._value if not local_t2p_l1217_1b81d688bf_3._state else local_t2p_l1217_1b81d688bf_3.get()
        local_t2p_l1218_4fbac1cb27_4 = local_t2p_l1218_4fbac1cb27_4._value if not local_t2p_l1218_4fbac1cb27_4._state else local_t2p_l1218_4fbac1cb27_4.get()
        local_t2p_l1219_c8cb06d6da_5 = local_t2p_l1219_c8cb06d6da_5._value if not local_t2p_l1219_c8cb06d6da_5._state else local_t2p_l1219_c8cb06d6da_5.get()
        local_t2p_l1220_2a7be5cfb2_6 = local_t2p_l1220_2a7be5cfb2_6._value if not local_t2p_l1220_2a7be5cfb2_6._state else local_t2p_l1220_2a7be5cfb2_6.get()
        local_t2p_l1221_e72ebc42ad_7 = local_t2p_l1221_e72ebc42ad_7._value if not local_t2p_l1221_e72ebc42ad_7._state else local_t2p_l1221_e72ebc42ad_7.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_88b78055d6, unit_20d5a04e0279, unit_51fda80c043a, unit_67ea2f6cc884, unit_71e806ae5b9b, unit_73e301235121, unit_7b3fe7ddb961, unit_978244ecfe9e, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_b0a1f694f5e0, unit_b33c606c9e38, unit_c5fed1039dd5, unit_d79bc5f7d0bd, unit_f8e191a28db2, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_88b78055d6:
        from pcc_npm_zod.units.v4.core.compile_d5b4072fe4.functions import part_e as unit_20d5a04e0279
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_npm_zod.units.v4.core.compile_d5b4072fe4.functions import part_2 as unit_67ea2f6cc884
        from pcc_npm_zod.units.v4.core.compile_d5b4072fe4.functions import part_4 as unit_71e806ae5b9b
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_npm_zod.units.v4.core.compile_d5b4072fe4.functions import part_1 as unit_b0a1f694f5e0
        from pcc_npm_zod.units.v4.core.compile_d5b4072fe4.functions import part_d as unit_b33c606c9e38
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_npm_zod.units.v4.core.compile_d5b4072fe4.functions import part_3 as unit_f8e191a28db2
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_88b78055d6 = True
    try:
        value_9 = local_t2p_l1221_e72ebc42ad_7
        local_t2p_l1222_94c6521933_9 = value_9
        value_11 = local_t2p_l1222_94c6521933_9
        value_12 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_13 = _storage._equal_e18b50ad06c684(value_11, value_12)
        if value_13:
            value_15 = True
            value_16 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_15,))
            value_14 = value_16
        else:
            value_17 = local_t2p_l1222_94c6521933_9
            value_14 = value_17
        value_18 = value_14
        local_t2p_l1223_4ef665522d_18 = value_18
        value_20 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "def", False, True)
        local_t2p_l1224_64b0c2da61_20 = value_20
        value_22 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "outputVar", False, True)
        local_t2p_l1225_5f46dc2204_22 = value_22
        value_24 = local_t2p_l1224_64b0c2da61_20
        value_25 = local_t2p_l1219_c8cb06d6da_5
        value_26 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_25, "_zod", True)
        value_27 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_26, "def", True)
        value_28 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_24, value_27, True)
        def value_29():
            def invoke(argument0, argument1, argument2, argument3):
                return unit_20d5a04e0279.fn____npm_cache_packages_e149b34141797f1bdf_af1c0e06d3(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
            def clone():
                return value_29()
            return _Function(unit_20d5a04e0279.fn____npm_cache_packages_e149b34141797f1bdf_af1c0e06d3, invoke, clone, state._function_code(unit_20d5a04e0279.fn____npm_cache_packages_e149b34141797f1bdf_af1c0e06d3), (state, ))
        value_30 = value_29()
        value_31 = unit_73e301235121.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_4417b5a705(state, "___npm_cache_packages_e149b34141797f1bdf7181e56e30667a353ec3e85b0e7585c78692f24071ee73c11dc3b64aa3dba401bcb276dd83e5ec7b8a5179f47df2182316020c088fd484_package_v4_core_compile_js:51944", "isExactOptional", 1.0, "function isExactOptional(schema) {\n    return schema._zod.traits?.has(\"$ZodExactOptional\") === true;\n}", True, True, value_30, True)
        value_32 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_33 = local_t2p_l1219_c8cb06d6da_5
        value_34 = _Cell(value_33)
        value_35 = _Vector([value_34], 1)
        local_t2p_l1226_e7e65226d2_35 = _Cell(value_35)
        value_37 = local_t2p_l1226_e7e65226d2_35
        value_38 = value_37
        value_39 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_31, value_32, value_38, "isExactOptional", True, True)
        value_40 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_39, True)
        if value_40:
            def value_41():
                def invoke(argument0, argument1, argument2, argument3):
                    return unit_67ea2f6cc884.fn____npm_cache_packages_e149b34141797f1bdf_efefb7567d(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                def clone():
                    return value_41()
                return _Function(unit_67ea2f6cc884.fn____npm_cache_packages_e149b34141797f1bdf_efefb7567d, invoke, clone, state._function_code(unit_67ea2f6cc884.fn____npm_cache_packages_e149b34141797f1bdf_efefb7567d), (state, ))
            value_42 = value_41()
            value_43 = unit_73e301235121.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_4417b5a705(state, "___npm_cache_packages_e149b34141797f1bdf7181e56e30667a353ec3e85b0e7585c78692f24071ee73c11dc3b64aa3dba401bcb276dd83e5ec7b8a5179f47df2182316020c088fd484_package_v4_core_compile_js:34243", "generateCheck", 4.0, "function generateCheck(doc, ctx, schema, accessor, needsValue = true) {\n    const def = schema._zod.def;\n    const type = def.type;\n    // A coercing schema would compile to the bare type test and reject what it should convert; inside a union that reads as a rejected branch, so refuse at codegen.\n    if (def.coerce) {\n        throw new ZodCompileUnsupportedError(`coercion (z.coerce.${type}())`);\n    }\n    // A node builds its output when its caller reads one, or when it carries checks of its own, since a check reads what was built. One polarity for the whole walk: this is what the node does, and it is what its children are told they need.\n    const buildsValue = needsValue || !!def.checks?.length;\n    let typeAccessor;\n    switch (type) {\n        case \"string\":\n            typeAccessor = generateStringCheck(doc, ctx, schema, accessor, buildsValue);\n            break;\n        case \"number\":\n            typeAccessor = generateNumberCheck(doc, schema, accessor);\n            break;\n        case \"boolean\":\n            typeAccessor = generateBooleanCheck(doc, accessor);\n            break;\n        case \"bigint\":\n            typeAccessor = generateBigIntCheck(doc, schema, accessor);\n            break;\n        case \"symbol\":\n            typeAccessor = generateSymbolCheck(doc, accessor);\n            break;\n        case \"undefined\":\n            typeAccessor = generateUndefinedCheck(doc, accessor);\n            break;\n        case \"null\":\n            typeAccessor = generateNullCheck(doc, accessor);\n            break;\n        case \"any\":\n        case \"unknown\":\n            // No check needed - pass through\n            typeAccessor = accessor;\n            break;\n        case \"never\":\n            doc.write(\"return INVALID;\");\n            typeAccessor = accessor;\n            break;\n        case \"void\":\n            typeAccessor = generateVoidCheck(doc, accessor);\n            break;\n        case \"nan\":\n            typeAccessor = generateNaNCheck(doc, accessor);\n            break;\n        case \"date\":\n            typeAccessor = generateDateCheck(doc, accessor);\n            break;\n        case \"object\":\n            typeAccessor = generateObjectCheck(doc, ctx, schema, accessor, buildsValue);\n            break;\n        case \"optional\":\n            typeAccessor = generateOptionalCheck(doc, ctx, schema, accessor, buildsValue);\n            break;\n        case \"nullable\":\n            typeAccessor = generateNullableCheck(doc, ctx, schema, accessor, buildsValue);\n            break;\n        case \"array\":\n            typeAccessor = generateArrayCheck(doc, ctx, schema, accessor, buildsValue);\n            break;\n        case \"literal\":\n            typeAccessor = generateLiteralCheck(doc, ctx, schema, accessor);\n            break;\n        case \"enum\":\n            typeAccessor = generateEnumCheck(doc, ctx, schema, accessor);\n            break;\n        case \"readonly\": {\n            const innerOut = generateWrapperCheck(doc, ctx, schema, accessor);\n            // Runtime freezes the parsed value (schemas.ts handleReadonlyResult).\n            const frozenVar = newVar(ctx);\n            doc.write(`const ${frozenVar} = Object.freeze(${innerOut});`);\n            typeAccessor = frozenVar;\n            break;\n        }\n        case \"success\":\n            // Runtime output is `issues.length === 0`. The fast path only reaches\n            // here when the inner check passed (failure returns INVALID and the\n            // runtime fallback reproduces the inner issues), so the output is\n            // always `true`.\n            generateWrapperCheck(doc, ctx, schema, accessor);\n            typeAccessor = \"true\";\n            break;\n        case \"default\":\n        case \"prefault\":\n            typeAccessor = generateDefaultCheck(doc, ctx, schema, accessor);\n            break;\n        case \"nonoptional\":\n            typeAccessor = generateNonOptionalCheck(doc, ctx, schema, accessor);\n            break;\n        case \"tuple\":\n            typeAccessor = generateTupleCheck(doc, ctx, schema, accessor);\n            break;\n        case \"union\":\n            typeAccessor = generateUnionCheck(doc, ctx, schema, accessor);\n            break;\n        case \"intersection\":\n            typeAccessor = generateIntersectionCheck(doc, ctx, schema, accessor);\n            break;\n        case \"record\":\n            typeAccessor = generateRecordCheck(doc, ctx, schema, accessor);\n            break;\n        case \"map\":\n            typeAccessor = generateMapCheck(doc, ctx, schema, accessor);\n            break;\n        case \"set\":\n            typeAccessor = generateSetCheck(doc, ctx, schema, accessor);\n            break;\n        case \"file\":\n            typeAccessor = generateFileCheck(doc, accessor);\n            break;\n        case \"template_literal\":\n            typeAccessor = generateTemplateLiteralCheck(doc, ctx, schema, accessor);\n            break;\n        case \"lazy\":\n            typeAccessor = generateLazyCheck(doc, ctx, schema, accessor);\n            break;\n        case \"pipe\":\n            typeAccessor = generatePipeCheck(doc, ctx, schema, accessor);\n            break;\n        case \"custom\":\n            typeAccessor = generateCustomCheck(doc, ctx, schema, accessor);\n            break;\n        case \"transform\":\n            typeAccessor = generateTransformCheck(doc, ctx, schema, accessor);\n            break;\n        case \"catch\":\n            typeAccessor = generateCatchCheck(doc, ctx, schema, accessor);\n            break;\n        default: {\n            void type;\n            throw new ZodCompileUnsupportedError(`schema type ${type}`);\n        }\n    }\n    // a node that built nothing has no checks to run: not building requires an empty check list\n    if (typeAccessor === null)\n        return null;\n    // Generate checks after the type-specific validation (may transform value)\n    return generateChecks(doc, ctx, schema, typeAccessor);\n}", True, True, value_42, True)
            value_44 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
            value_45 = local_t2p_l1217_1b81d688bf_3
            value_46 = _Cell(value_45)
            value_47 = local_t2p_l1218_4fbac1cb27_4
            value_48 = _Cell(value_47)
            value_49 = local_t2p_l1224_64b0c2da61_20
            value_50 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_49, True)
            value_51 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_50, "innerType", True)
            value_52 = _Cell(value_51)
            value_53 = local_t2p_l1220_2a7be5cfb2_6
            value_54 = _Cell(value_53)
            value_55 = local_t2p_l1223_4ef665522d_18
            value_56 = _Cell(value_55)
            value_57 = _Vector([value_46, value_48, value_52, value_54, value_56], 5)
            local_t2p_l1227_ef2c531b43_57 = _Cell(value_57)
            value_59 = local_t2p_l1227_ef2c531b43_57
            value_60 = value_59
            value_61 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_43, value_44, value_60, "generateCheck", True, True)
            return value_61
        else:
            pass
        value_62 = local_t2p_l1224_64b0c2da61_20
        value_63 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_62, True)
        value_64 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_63, "innerType", True)
        value_65 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_64, "_zod", True)
        value_66 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_65, "optin", True)
        value_67 = "defaulted"
        value_68 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_67,))
        value_69 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_66, value_68, True)
        value_70 = value_69
        value_71 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_70,))
        value_72 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_71, True)
        if value_72:
            value_73 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "outputVar", False, True)
            local_t2p_l1228_8a8582b8d4_73 = value_73
            value_75 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "branchVar", False, True)
            local_t2p_l1229_d26f282504_75 = value_75
            value_77 = local_t2p_l1228_8a8582b8d4_73
            def value_78():
                def invoke(argument0, argument1, argument2, argument3):
                    return unit_b33c606c9e38.fn____npm_cache_packages_e149b34141797f1bdf_38873a49c2(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                def clone():
                    return value_78()
                return _Function(unit_b33c606c9e38.fn____npm_cache_packages_e149b34141797f1bdf_38873a49c2, invoke, clone, state._function_code(unit_b33c606c9e38.fn____npm_cache_packages_e149b34141797f1bdf_38873a49c2), (state, ))
            value_79 = value_78()
            value_80 = unit_73e301235121.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_4417b5a705(state, "___npm_cache_packages_e149b34141797f1bdf7181e56e30667a353ec3e85b0e7585c78692f24071ee73c11dc3b64aa3dba401bcb276dd83e5ec7b8a5179f47df2182316020c088fd484_package_v4_core_compile_js:10852", "newVar", 1.0, "function newVar(ctx) {\n    return `v${ctx.varCounter++}`;\n}", True, True, value_79, True)
            value_81 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
            value_82 = local_t2p_l1218_4fbac1cb27_4
            value_83 = _Cell(value_82)
            value_84 = _Vector([value_83], 1)
            local_t2p_l1230_61b738fa33_84 = _Cell(value_84)
            value_86 = local_t2p_l1230_61b738fa33_84
            value_87 = value_86
            value_88 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_80, value_81, value_87, "newVar", True, True)
            value_89 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_77, value_88, True)
            value_90 = local_t2p_l1229_d26f282504_75
            def value_91():
                def invoke(argument0, argument1, argument2, argument3):
                    return unit_b33c606c9e38.fn____npm_cache_packages_e149b34141797f1bdf_38873a49c2(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                def clone():
                    return value_91()
                return _Function(unit_b33c606c9e38.fn____npm_cache_packages_e149b34141797f1bdf_38873a49c2, invoke, clone, state._function_code(unit_b33c606c9e38.fn____npm_cache_packages_e149b34141797f1bdf_38873a49c2), (state, ))
            value_92 = value_91()
            value_93 = unit_73e301235121.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_4417b5a705(state, "___npm_cache_packages_e149b34141797f1bdf7181e56e30667a353ec3e85b0e7585c78692f24071ee73c11dc3b64aa3dba401bcb276dd83e5ec7b8a5179f47df2182316020c088fd484_package_v4_core_compile_js:10852", "newVar", 1.0, "function newVar(ctx) {\n    return `v${ctx.varCounter++}`;\n}", True, True, value_92, True)
            value_94 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
            value_95 = local_t2p_l1218_4fbac1cb27_4
            value_96 = _Cell(value_95)
            value_97 = _Vector([value_96], 1)
            local_t2p_l1231_ab187d4a51_97 = _Cell(value_97)
            value_99 = local_t2p_l1231_ab187d4a51_97
            value_100 = value_99
            value_101 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_93, value_94, value_100, "newVar", True, True)
            value_102 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_90, value_101, True)
            value_103 = local_t2p_l1217_1b81d688bf_3
            local_t2p_l1232_a20fc405fc_103 = value_103
            value_105 = local_t2p_l1232_a20fc405fc_103
            value_106 = "write"
            value_107 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_106,))
            value_108 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_105, value_107, True)
            local_t2p_l1233_02930c609c_108 = value_108
            value_110 = local_t2p_l1232_a20fc405fc_103
            value_111 = local_t2p_l1233_02930c609c_108
            value_112 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_110, value_111, True)
            local_t2p_l1234_31d2410eb2_112 = value_112
            value_114 = local_t2p_l1234_31d2410eb2_112
            value_115 = local_t2p_l1232_a20fc405fc_103
            value_116 = local_t2p_l1233_02930c609c_108
            value_117 = "let "
            value_118 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_117,))
            value_119 = local_t2p_l1228_8a8582b8d4_73
            value_120 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_119, True)
            value_121 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTemplateText_160751____a35373537a(state, value_120, True)
            value_122 = ";"
            value_123 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_122,))
            value_124 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_121, value_123, True)
            value_125 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_118, value_124, True)
            value_126 = _Cell(value_125)
            value_127 = _Vector([value_126], 1)
            local_t2p_l1235_32a929953e_127 = _Cell(value_127)
            value_129 = local_t2p_l1235_32a929953e_127
            value_130 = value_129
            value_131 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_114, value_115, value_116, value_130, True)
            value_132 = value_131
            value_133 = local_t2p_l1217_1b81d688bf_3
            local_t2p_l1236_b2972e2f1a_133 = value_133
            value_135 = local_t2p_l1236_b2972e2f1a_133
            value_136 = "write"
            value_137 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_136,))
            value_138 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_135, value_137, True)
            local_t2p_l1237_51684aa8a9_138 = value_138
            value_140 = local_t2p_l1236_b2972e2f1a_133
            value_141 = local_t2p_l1237_51684aa8a9_138
            value_142 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_140, value_141, True)
            local_t2p_l1238_cfe46f1cdd_142 = value_142
            value_144 = local_t2p_l1238_cfe46f1cdd_142
            value_145 = local_t2p_l1236_b2972e2f1a_133
            value_146 = local_t2p_l1237_51684aa8a9_138
            value_147 = "if ("
            value_148 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_147,))
            value_149 = local_t2p_l1220_2a7be5cfb2_6
            value_150 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTemplateText_160751____a35373537a(state, value_149, True)
            value_151 = " === undefined) {"
            value_152 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_151,))
            value_153 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_150, value_152, True)
            value_154 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_148, value_153, True)
            value_155 = _Cell(value_154)
            value_156 = _Vector([value_155], 1)
            local_t2p_l1239_e2d518f83b_156 = _Cell(value_156)
            value_158 = local_t2p_l1239_e2d518f83b_156
            value_159 = value_158
            value_160 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_144, value_145, value_146, value_159, True)
            value_161 = value_160
            value_162 = local_t2p_l1217_1b81d688bf_3
            local_t2p_l1240_56958605a0_162 = value_162
            value_164 = local_t2p_l1240_56958605a0_162
            value_165 = "indented"
            value_166 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_165,))
            value_167 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_164, value_166, True)
            local_t2p_l1241_07ee27cf61_167 = value_167
            value_169 = local_t2p_l1240_56958605a0_162
            value_170 = local_t2p_l1241_07ee27cf61_167
            value_171 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_169, value_170, True)
            local_t2p_l1242_d079ed5c2a_171 = value_171
            value_173 = local_t2p_l1242_d079ed5c2a_171
            value_174 = local_t2p_l1240_56958605a0_162
            value_175 = local_t2p_l1241_07ee27cf61_167
            value_176 = local_t2p_l1218_4fbac1cb27_4
            value_177 = _Cell(value_176)
            value_178 = local_t2p_l1220_2a7be5cfb2_6
            value_179 = _Cell(value_178)
            value_180 = local_t2p_l1224_64b0c2da61_20
            value_181 = _Cell(value_180)
            value_182 = local_t2p_l1228_8a8582b8d4_73
            value_183 = _Cell(value_182)
            value_184 = local_t2p_l1229_d26f282504_75
            value_185 = _Cell(value_184)
            def value_186(capture0, capture1, capture2, capture3, capture4):
                def invoke(argument5, argument6, argument7, argument8):
                    return unit_f8e191a28db2.fn____npm_cache_packages_e149b34141797f1bdf_6d31d188a1(state, capture0, capture1, capture2, capture3, capture4, _Cell(argument5), _Cell(argument6), _Cell(argument7), _Cell(argument8))
                def clone():
                    value_187 = capture0._value if not capture0._state else capture0.get()
                    value_188 = _storage._copy_e18b50ad06c684(value_187, True)
                    value_189 = _Cell(value_188)
                    value_190 = capture1._value if not capture1._state else capture1.get()
                    value_191 = _storage._copy_e18b50ad06c684(value_190, True)
                    value_192 = _Cell(value_191)
                    value_193 = capture2._value if not capture2._state else capture2.get()
                    value_194 = _Cell(value_193)
                    value_195 = capture3._value if not capture3._state else capture3.get()
                    value_196 = _Cell(value_195)
                    value_197 = capture4._value if not capture4._state else capture4.get()
                    value_198 = _Cell(value_197)
                    return value_186(value_189, value_192, value_194, value_196, value_198)
                return _Function(unit_f8e191a28db2.fn____npm_cache_packages_e149b34141797f1bdf_6d31d188a1, invoke, clone, state._function_code(unit_f8e191a28db2.fn____npm_cache_packages_e149b34141797f1bdf_6d31d188a1), (state, capture0, capture1, capture2, capture3, capture4,))
            value_199 = value_186(value_177, value_179, value_181, value_183, value_185)
            value_200 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, "", 1.0, "(d) => {\n            d.write(`const ${branchVar} = (() => {`);\n            d.indented((d2) => {\n                const innerOutput = generateCheck(d2, ctx, def.innerType, accessor);\n                d2.write(`return ${innerOutput};`);\n            });\n            d.write(`})();`);\n            d.write(`if (${branchVar} !== INVALID) ${outputVar} = ${branchVar};`);\n        }", False, True, value_199, True)
            value_201 = _Cell(value_200)
            value_202 = _Vector([value_201], 1)
            local_t2p_l1243_5b54c06045_202 = _Cell(value_202)
            value_204 = local_t2p_l1243_5b54c06045_202
            value_205 = value_204
            value_206 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_173, value_174, value_175, value_205, True)
            value_207 = value_206
            value_208 = local_t2p_l1217_1b81d688bf_3
            local_t2p_l1244_e0127f2446_208 = value_208
            value_210 = local_t2p_l1244_e0127f2446_208
            value_211 = "write"
            value_212 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_211,))
            value_213 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_210, value_212, True)
            local_t2p_l1245_da2743213b_213 = value_213
            value_215 = local_t2p_l1244_e0127f2446_208
            value_216 = local_t2p_l1245_da2743213b_213
            value_217 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_215, value_216, True)
            local_t2p_l1246_5287da8115_217 = value_217
            value_219 = local_t2p_l1246_5287da8115_217
            value_220 = local_t2p_l1244_e0127f2446_208
            value_221 = local_t2p_l1245_da2743213b_213
            value_222 = "} else {"
            value_223 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_222,))
            value_224 = _Cell(value_223)
            value_225 = _Vector([value_224], 1)
            local_t2p_l1247_0bd84eebd7_225 = _Cell(value_225)
            value_227 = local_t2p_l1247_0bd84eebd7_225
            value_228 = value_227
            value_229 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_219, value_220, value_221, value_228, True)
            value_230 = value_229
            value_231 = local_t2p_l1217_1b81d688bf_3
            local_t2p_l1248_b638bb0326_231 = value_231
            value_233 = local_t2p_l1248_b638bb0326_231
            value_234 = "indented"
            value_235 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_234,))
            value_236 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_233, value_235, True)
            local_t2p_l1249_20ebb28f4c_236 = value_236
            value_238 = local_t2p_l1248_b638bb0326_231
            value_239 = local_t2p_l1249_20ebb28f4c_236
            value_240 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_238, value_239, True)
            local_t2p_l1250_b33f2a40c3_240 = value_240
            value_242 = local_t2p_l1250_b33f2a40c3_240
            value_243 = local_t2p_l1248_b638bb0326_231
            value_244 = local_t2p_l1249_20ebb28f4c_236
            value_245 = local_t2p_l1218_4fbac1cb27_4
            value_246 = _Cell(value_245)
            value_247 = local_t2p_l1220_2a7be5cfb2_6
            value_248 = _Cell(value_247)
            value_249 = local_t2p_l1224_64b0c2da61_20
            value_250 = _Cell(value_249)
            value_251 = local_t2p_l1228_8a8582b8d4_73
            value_252 = _Cell(value_251)
            def value_253(capture0, capture1, capture2, capture3):
                def invoke(argument4, argument5, argument6, argument7):
                    return unit_71e806ae5b9b.fn____npm_cache_packages_e149b34141797f1bdf_00b5838f1d(state, capture0, capture1, capture2, capture3, _Cell(argument4), _Cell(argument5), _Cell(argument6), _Cell(argument7))
                def clone():
                    value_254 = capture0._value if not capture0._state else capture0.get()
                    value_255 = _storage._copy_e18b50ad06c684(value_254, True)
                    value_256 = _Cell(value_255)
                    value_257 = capture1._value if not capture1._state else capture1.get()
                    value_258 = _storage._copy_e18b50ad06c684(value_257, True)
                    value_259 = _Cell(value_258)
                    value_260 = capture2._value if not capture2._state else capture2.get()
                    value_261 = _Cell(value_260)
                    value_262 = capture3._value if not capture3._state else capture3.get()
                    value_263 = _Cell(value_262)
                    return value_253(value_256, value_259, value_261, value_263)
                return _Function(unit_71e806ae5b9b.fn____npm_cache_packages_e149b34141797f1bdf_00b5838f1d, invoke, clone, state._function_code(unit_71e806ae5b9b.fn____npm_cache_packages_e149b34141797f1bdf_00b5838f1d), (state, capture0, capture1, capture2, capture3,))
            value_264 = value_253(value_246, value_248, value_250, value_252)
            value_265 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, "", 1.0, "(d) => {\n            const innerOutput = generateCheck(d, ctx, def.innerType, accessor);\n            d.write(`${outputVar} = ${innerOutput};`);\n        }", False, True, value_264, True)
            value_266 = _Cell(value_265)
            value_267 = _Vector([value_266], 1)
            local_t2p_l1251_5e5d7c8318_267 = _Cell(value_267)
            value_269 = local_t2p_l1251_5e5d7c8318_267
            value_270 = value_269
            value_271 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_242, value_243, value_244, value_270, True)
            value_272 = value_271
            value_273 = local_t2p_l1217_1b81d688bf_3
            local_t2p_l1252_ccf57baf2e_273 = value_273
            value_275 = local_t2p_l1252_ccf57baf2e_273
            value_276 = "write"
            value_277 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_276,))
            value_278 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_275, value_277, True)
            local_t2p_l1253_e44fae6421_278 = value_278
            value_280 = local_t2p_l1252_ccf57baf2e_273
            value_281 = local_t2p_l1253_e44fae6421_278
            value_282 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_280, value_281, True)
            local_t2p_l1254_322aa9bc6c_282 = value_282
            value_284 = local_t2p_l1254_322aa9bc6c_282
            value_285 = local_t2p_l1252_ccf57baf2e_273
            value_286 = local_t2p_l1253_e44fae6421_278
            value_287 = "}"
            value_288 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_287,))
            value_289 = _Cell(value_288)
            value_290 = _Vector([value_289], 1)
            local_t2p_l1255_7c2e749da2_290 = _Cell(value_290)
            value_292 = local_t2p_l1255_7c2e749da2_290
            value_293 = value_292
            value_294 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_284, value_285, value_286, value_293, True)
            value_295 = value_294
            value_296 = local_t2p_l1228_8a8582b8d4_73
            value_297 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_296, True)
            return value_297
        else:
            pass
        value_298 = local_t2p_l1225_5f46dc2204_22
        value_299 = local_t2p_l1223_4ef665522d_18
        value_300 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_299, True)
        if value_300:
            def value_302():
                def invoke(argument0, argument1, argument2, argument3):
                    return unit_b33c606c9e38.fn____npm_cache_packages_e149b34141797f1bdf_38873a49c2(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                def clone():
                    return value_302()
                return _Function(unit_b33c606c9e38.fn____npm_cache_packages_e149b34141797f1bdf_38873a49c2, invoke, clone, state._function_code(unit_b33c606c9e38.fn____npm_cache_packages_e149b34141797f1bdf_38873a49c2), (state, ))
            value_303 = value_302()
            value_304 = unit_73e301235121.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_4417b5a705(state, "___npm_cache_packages_e149b34141797f1bdf7181e56e30667a353ec3e85b0e7585c78692f24071ee73c11dc3b64aa3dba401bcb276dd83e5ec7b8a5179f47df2182316020c088fd484_package_v4_core_compile_js:10852", "newVar", 1.0, "function newVar(ctx) {\n    return `v${ctx.varCounter++}`;\n}", True, True, value_303, True)
            value_305 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
            value_306 = local_t2p_l1218_4fbac1cb27_4
            value_307 = _Cell(value_306)
            value_308 = _Vector([value_307], 1)
            local_t2p_l1256_db7b8302ba_308 = _Cell(value_308)
            value_310 = local_t2p_l1256_db7b8302ba_308
            value_311 = value_310
            value_312 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_304, value_305, value_311, "newVar", True, True)
            value_301 = value_312
        else:
            value_313 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_1
            value_301 = value_313
        value_314 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_298, value_301, True)
        value_315 = local_t2p_l1225_5f46dc2204_22
        value_316 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_315, True)
        value_317 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_316, True)
        if value_317:
            value_318 = local_t2p_l1217_1b81d688bf_3
            local_t2p_l1257_e4bec27cc2_318 = value_318
            value_320 = local_t2p_l1257_e4bec27cc2_318
            value_321 = "write"
            value_322 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_321,))
            value_323 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_320, value_322, True)
            local_t2p_l1258_ee2b8dadb8_323 = value_323
            value_325 = local_t2p_l1257_e4bec27cc2_318
            value_326 = local_t2p_l1258_ee2b8dadb8_323
            value_327 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_325, value_326, True)
            local_t2p_l1259_a8d27df13c_327 = value_327
            value_329 = local_t2p_l1259_a8d27df13c_327
            value_330 = local_t2p_l1257_e4bec27cc2_318
            value_331 = local_t2p_l1258_ee2b8dadb8_323
            value_332 = "let "
            value_333 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_332,))
            value_334 = local_t2p_l1225_5f46dc2204_22
            value_335 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_334, True)
            value_336 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTemplateText_160751____a35373537a(state, value_335, True)
            value_337 = ";"
            value_338 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_337,))
            value_339 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_336, value_338, True)
            value_340 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_333, value_339, True)
            value_341 = _Cell(value_340)
            value_342 = _Vector([value_341], 1)
            local_t2p_l1260_54ede439a7_342 = _Cell(value_342)
            value_344 = local_t2p_l1260_54ede439a7_342
            value_345 = value_344
            value_346 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_329, value_330, value_331, value_345, True)
            value_347 = value_346
        else:
            pass
        value_348 = local_t2p_l1217_1b81d688bf_3
        local_t2p_l1261_b8de300dd3_348 = value_348
        value_350 = local_t2p_l1261_b8de300dd3_348
        value_351 = "write"
        value_352 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_351,))
        value_353 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_350, value_352, True)
        local_t2p_l1262_54f2257155_353 = value_353
        value_355 = local_t2p_l1261_b8de300dd3_348
        value_356 = local_t2p_l1262_54f2257155_353
        value_357 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_355, value_356, True)
        local_t2p_l1263_ded13b6c2a_357 = value_357
        value_359 = local_t2p_l1263_ded13b6c2a_357
        value_360 = local_t2p_l1261_b8de300dd3_348
        value_361 = local_t2p_l1262_54f2257155_353
        value_362 = "if ("
        value_363 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_362,))
        value_364 = local_t2p_l1220_2a7be5cfb2_6
        value_365 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTemplateText_160751____a35373537a(state, value_364, True)
        value_366 = " !== undefined) {"
        value_367 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_366,))
        value_368 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_365, value_367, True)
        value_369 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_363, value_368, True)
        value_370 = _Cell(value_369)
        value_371 = _Vector([value_370], 1)
        local_t2p_l1264_205ab2dc4c_371 = _Cell(value_371)
        value_373 = local_t2p_l1264_205ab2dc4c_371
        value_374 = value_373
        value_375 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_359, value_360, value_361, value_374, True)
        value_376 = value_375
        value_377 = local_t2p_l1217_1b81d688bf_3
        local_t2p_l1265_ed8f8ec145_377 = value_377
        value_379 = local_t2p_l1265_ed8f8ec145_377
        value_380 = "indented"
        value_381 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_380,))
        value_382 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_379, value_381, True)
        local_t2p_l1266_4b898b4f34_382 = value_382
        value_384 = local_t2p_l1265_ed8f8ec145_377
        value_385 = local_t2p_l1266_4b898b4f34_382
        value_386 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_384, value_385, True)
        local_t2p_l1267_d33e6ac9cb_386 = value_386
        value_388 = local_t2p_l1267_d33e6ac9cb_386
        value_389 = local_t2p_l1265_ed8f8ec145_377
        value_390 = local_t2p_l1266_4b898b4f34_382
        value_391 = local_t2p_l1218_4fbac1cb27_4
        value_392 = _Cell(value_391)
        value_393 = local_t2p_l1220_2a7be5cfb2_6
        value_394 = _Cell(value_393)
        value_395 = local_t2p_l1223_4ef665522d_18
        value_396 = _Cell(value_395)
        value_397 = local_t2p_l1224_64b0c2da61_20
        value_398 = _Cell(value_397)
        value_399 = local_t2p_l1225_5f46dc2204_22
        value_400 = _Cell(value_399)
        def value_401(capture0, capture1, capture2, capture3, capture4):
            def invoke(argument5, argument6, argument7, argument8):
                return unit_b0a1f694f5e0.fn____npm_cache_packages_e149b34141797f1bdf_c0342d254f(state, capture0, capture1, capture2, capture3, capture4, _Cell(argument5), _Cell(argument6), _Cell(argument7), _Cell(argument8))
            def clone():
                value_402 = capture0._value if not capture0._state else capture0.get()
                value_403 = _storage._copy_e18b50ad06c684(value_402, True)
                value_404 = _Cell(value_403)
                value_405 = capture1._value if not capture1._state else capture1.get()
                value_406 = _storage._copy_e18b50ad06c684(value_405, True)
                value_407 = _Cell(value_406)
                value_408 = capture2._value if not capture2._state else capture2.get()
                value_409 = _storage._copy_e18b50ad06c684(value_408, True)
                value_410 = _Cell(value_409)
                value_411 = capture3._value if not capture3._state else capture3.get()
                value_412 = _Cell(value_411)
                value_413 = capture4._value if not capture4._state else capture4.get()
                value_414 = _Cell(value_413)
                return value_401(value_404, value_407, value_410, value_412, value_414)
            return _Function(unit_b0a1f694f5e0.fn____npm_cache_packages_e149b34141797f1bdf_c0342d254f, invoke, clone, state._function_code(unit_b0a1f694f5e0.fn____npm_cache_packages_e149b34141797f1bdf_c0342d254f), (state, capture0, capture1, capture2, capture3, capture4,))
        value_415 = value_401(value_392, value_394, value_396, value_398, value_400)
        value_416 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, "", 1.0, "(d) => {\n        const innerOutput = generateCheck(d, ctx, def.innerType, accessor, buildsValue);\n        if (outputVar && innerOutput !== null)\n            d.write(`${outputVar} = ${innerOutput};`);\n    }", False, True, value_415, True)
        value_417 = _Cell(value_416)
        value_418 = _Vector([value_417], 1)
        local_t2p_l1268_099379b84d_418 = _Cell(value_418)
        value_420 = local_t2p_l1268_099379b84d_418
        value_421 = value_420
        value_422 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_388, value_389, value_390, value_421, True)
        value_423 = value_422
        value_424 = local_t2p_l1217_1b81d688bf_3
        local_t2p_l1269_3d3f5a42c0_424 = value_424
        value_426 = local_t2p_l1269_3d3f5a42c0_424
        value_427 = "write"
        value_428 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_427,))
        value_429 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_426, value_428, True)
        local_t2p_l1270_8ea8a6f395_429 = value_429
        value_431 = local_t2p_l1269_3d3f5a42c0_424
        value_432 = local_t2p_l1270_8ea8a6f395_429
        value_433 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_431, value_432, True)
        local_t2p_l1271_b9456dd8da_433 = value_433
        value_435 = local_t2p_l1271_b9456dd8da_433
        value_436 = local_t2p_l1269_3d3f5a42c0_424
        value_437 = local_t2p_l1270_8ea8a6f395_429
        value_438 = "}"
        value_439 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_438,))
        value_440 = _Cell(value_439)
        value_441 = _Vector([value_440], 1)
        local_t2p_l1272_9f2f24446b_441 = _Cell(value_441)
        value_443 = local_t2p_l1272_9f2f24446b_441
        value_444 = value_443
        value_445 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_435, value_436, value_437, value_444, True)
        value_446 = value_445
        value_447 = local_t2p_l1225_5f46dc2204_22
        value_448 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_447, True)
        return value_448
        value_449 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_449
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_a29c99242e = False
def fn____npm_cache_packages_e149b34141797f1bdf_a29c99242e(state, local_t2p_l1453_f235627b99_0, local_t2p_l1454_ea662182fb_1, local_t2p_l1455_12aa55b642_2, local_t2p_l1456_c9ca9afa10_3, local_t2p_l1457_fed9838c88_4, local_t2p_l1458_85e10000f8_5, local_t2p_l1459_5bea5bb229_6, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_a29c99242e"
    if not _by_value:
        local_t2p_l1456_c9ca9afa10_3 = local_t2p_l1456_c9ca9afa10_3._value if not local_t2p_l1456_c9ca9afa10_3._state else local_t2p_l1456_c9ca9afa10_3.get()
        local_t2p_l1457_fed9838c88_4 = local_t2p_l1457_fed9838c88_4._value if not local_t2p_l1457_fed9838c88_4._state else local_t2p_l1457_fed9838c88_4.get()
        local_t2p_l1458_85e10000f8_5 = local_t2p_l1458_85e10000f8_5._value if not local_t2p_l1458_85e10000f8_5._state else local_t2p_l1458_85e10000f8_5.get()
        local_t2p_l1459_5bea5bb229_6 = local_t2p_l1459_5bea5bb229_6._value if not local_t2p_l1459_5bea5bb229_6._state else local_t2p_l1459_5bea5bb229_6.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_a29c99242e, unit_27fa1200fdb8, unit_2fd2b32da27f, unit_3d0c4d3b503e, unit_51fda80c043a, unit_5f1acd6a945c, unit_73e301235121, unit_7b3fe7ddb961, unit_932fa0dc201b, unit_978244ecfe9e, unit_9cf40e83cb9a, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_c5fed1039dd5, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_a29c99242e:
        from pcc_npm_zod.units.v4.core import util_ddfb7f8cc2 as unit_27fa1200fdb8
        from pcc_npm_zod.units.v4.core import compile_d5b4072fe4 as unit_2fd2b32da27f
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_npm_zod.units.v4.core.compile_d5b4072fe4.functions import part_0 as unit_932fa0dc201b
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_a29c99242e = True
    try:
        value_8 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "def", False, True)
        local_t2p_l1460_7bb92ece33_8 = value_8
        value_10 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "values", False, True)
        local_t2p_l1461_aebc4dd60f_10 = value_10
        value_12 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "value", False, True)
        local_t2p_l1462_2b7c72c32e_12 = value_12
        value_14 = local_t2p_l1460_7bb92ece33_8
        value_15 = local_t2p_l1458_85e10000f8_5
        value_16 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_15, "_zod", True)
        value_17 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_16, "def", True)
        value_18 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_14, value_17, True)
        value_19 = local_t2p_l1461_aebc4dd60f_10
        value_20 = local_t2p_l1460_7bb92ece33_8
        value_21 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_20, True)
        value_22 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_21, "values", True)
        value_23 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_19, value_22, True)
        value_24 = local_t2p_l1461_aebc4dd60f_10
        value_25 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_24, True)
        value_26 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_25, "length", True)
        value_27 = 1.0
        value_28 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_27,))
        value_29 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_26, value_28, True)
        value_30 = not (value_29)
        value_31 = value_30
        value_32 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_31,))
        value_33 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_32, True)
        if value_33:
            value_34 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "literalSet", False, True)
            local_t2p_l1463_1d138152f1_34 = value_34
            value_36 = local_t2p_l1463_1d138152f1_34
            def value_37():
                def invoke(argument0, argument1, argument2, argument3):
                    return unit_932fa0dc201b.fn____npm_cache_packages_e149b34141797f1bdf_ed1db57fcd(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                def clone():
                    return value_37()
                return _Function(unit_932fa0dc201b.fn____npm_cache_packages_e149b34141797f1bdf_ed1db57fcd, invoke, clone, state._function_code(unit_932fa0dc201b.fn____npm_cache_packages_e149b34141797f1bdf_ed1db57fcd), (state, ))
            value_38 = value_37()
            value_39 = unit_73e301235121.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_4417b5a705(state, "___npm_cache_packages_e149b34141797f1bdf7181e56e30667a353ec3e85b0e7585c78692f24071ee73c11dc3b64aa3dba401bcb276dd83e5ec7b8a5179f47df2182316020c088fd484_package_v4_core_compile_js:10185", "addConstant", 2.0, "function addConstant(ctx, value) {\n    // Check if we already have this constant\n    for (const [name, v] of ctx.constants) {\n        if (v === value)\n            return name;\n    }\n    const name = `c${ctx.constantCounter++}`;\n    ctx.constants.set(name, value);\n    return name;\n}", True, True, value_38, True)
            value_40 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
            value_41 = local_t2p_l1457_fed9838c88_4
            value_42 = _Cell(value_41)
            value_43 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "Set", True, True)
            value_44 = local_t2p_l1461_aebc4dd60f_10
            value_45 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_44, True)
            value_46 = _Cell(value_45)
            value_47 = _Vector([value_46], 1)
            local_t2p_l1464_3128207296_47 = _Cell(value_47)
            value_49 = local_t2p_l1464_3128207296_47
            value_50 = value_49
            value_51 = unit_73e301235121.fn_t2p_rt_core_ts_jsConstruct_93262____3fd04064d5(state, value_43, value_50, True)
            value_52 = _Cell(value_51)
            value_53 = _Vector([value_42, value_52], 2)
            local_t2p_l1465_f4a0fcda21_53 = _Cell(value_53)
            value_55 = local_t2p_l1465_f4a0fcda21_53
            value_56 = value_55
            value_57 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_39, value_40, value_56, "addConstant", True, True)
            value_58 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_36, value_57, True)
            value_59 = local_t2p_l1456_c9ca9afa10_3
            local_t2p_l1466_d158c475a8_59 = value_59
            value_61 = local_t2p_l1466_d158c475a8_59
            value_62 = "write"
            value_63 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_62,))
            value_64 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_61, value_63, True)
            local_t2p_l1467_43e691ddd3_64 = value_64
            value_66 = local_t2p_l1466_d158c475a8_59
            value_67 = local_t2p_l1467_43e691ddd3_64
            value_68 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_66, value_67, True)
            local_t2p_l1468_99361554e0_68 = value_68
            value_70 = local_t2p_l1468_99361554e0_68
            value_71 = local_t2p_l1466_d158c475a8_59
            value_72 = local_t2p_l1467_43e691ddd3_64
            value_73 = "if (!"
            value_74 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_73,))
            value_75 = local_t2p_l1463_1d138152f1_34
            value_76 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_75, True)
            value_77 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTemplateText_160751____a35373537a(state, value_76, True)
            value_78 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_74, value_77, True)
            value_79 = ".has("
            value_80 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_79,))
            value_81 = local_t2p_l1459_5bea5bb229_6
            value_82 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTemplateText_160751____a35373537a(state, value_81, True)
            value_83 = ")) return INVALID;"
            value_84 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_83,))
            value_85 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_82, value_84, True)
            value_86 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_80, value_85, True)
            value_87 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_78, value_86, True)
            value_88 = _Cell(value_87)
            value_89 = _Vector([value_88], 1)
            local_t2p_l1469_c888454b4f_89 = _Cell(value_89)
            value_91 = local_t2p_l1469_c888454b4f_89
            value_92 = value_91
            value_93 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_70, value_71, value_72, value_92, True)
            value_94 = value_93
            value_95 = local_t2p_l1459_5bea5bb229_6
            raise _Return(value_95)
        else:
            pass
        value_96 = local_t2p_l1462_2b7c72c32e_12
        value_97 = local_t2p_l1461_aebc4dd60f_10
        value_98 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_97, True)
        value_99 = 0.0
        value_100 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_99,))
        value_101 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsGetKey_358758____d3e7ff3efc(state, value_98, value_100, True)
        value_102 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_96, value_101, True)
        value_103 = local_t2p_l1462_2b7c72c32e_12
        value_104 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_103, True)
        value_105 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsTypeof_133334____fcc7812e26(state, value_104, True)
        value_106 = value_105
        value_107 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_106,))
        value_108 = "number"
        value_109 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_108,))
        value_110 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_107, value_109, True)
        value_111 = value_110
        value_112 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_111,))
        local_t2p_l1470_f9526dd42e_112 = value_112
        value_114 = local_t2p_l1470_f9526dd42e_112
        value_115 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_114, True)
        if value_115:
            value_117 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "Number", True, True)
            local_t2p_l1471_c1b24d0379_117 = value_117
            value_119 = local_t2p_l1471_c1b24d0379_117
            value_120 = "isNaN"
            value_121 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_120,))
            value_122 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_119, value_121, True)
            local_t2p_l1472_3e9a4efca9_122 = value_122
            value_124 = local_t2p_l1471_c1b24d0379_117
            value_125 = local_t2p_l1472_3e9a4efca9_122
            value_126 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_124, value_125, True)
            local_t2p_l1473_33b15d7068_126 = value_126
            value_128 = local_t2p_l1473_33b15d7068_126
            value_129 = local_t2p_l1471_c1b24d0379_117
            value_130 = local_t2p_l1472_3e9a4efca9_122
            value_131 = local_t2p_l1462_2b7c72c32e_12
            value_132 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_131, True)
            value_133 = _Cell(value_132)
            value_134 = _Vector([value_133], 1)
            local_t2p_l1474_7692a397d6_134 = _Cell(value_134)
            value_136 = local_t2p_l1474_7692a397d6_134
            value_137 = value_136
            value_138 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_128, value_129, value_130, value_137, True)
            value_139 = value_138
            value_116 = value_139
        else:
            value_140 = local_t2p_l1470_f9526dd42e_112
            value_116 = value_140
        value_141 = value_116
        value_142 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_141, True)
        if value_142:
            value_143 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "literalSet", False, True)
            local_t2p_l1475_3ec11760ae_143 = value_143
            value_145 = local_t2p_l1475_3ec11760ae_143
            def value_146():
                def invoke(argument0, argument1, argument2, argument3):
                    return unit_932fa0dc201b.fn____npm_cache_packages_e149b34141797f1bdf_ed1db57fcd(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                def clone():
                    return value_146()
                return _Function(unit_932fa0dc201b.fn____npm_cache_packages_e149b34141797f1bdf_ed1db57fcd, invoke, clone, state._function_code(unit_932fa0dc201b.fn____npm_cache_packages_e149b34141797f1bdf_ed1db57fcd), (state, ))
            value_147 = value_146()
            value_148 = unit_73e301235121.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_4417b5a705(state, "___npm_cache_packages_e149b34141797f1bdf7181e56e30667a353ec3e85b0e7585c78692f24071ee73c11dc3b64aa3dba401bcb276dd83e5ec7b8a5179f47df2182316020c088fd484_package_v4_core_compile_js:10185", "addConstant", 2.0, "function addConstant(ctx, value) {\n    // Check if we already have this constant\n    for (const [name, v] of ctx.constants) {\n        if (v === value)\n            return name;\n    }\n    const name = `c${ctx.constantCounter++}`;\n    ctx.constants.set(name, value);\n    return name;\n}", True, True, value_147, True)
            value_149 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
            value_150 = local_t2p_l1457_fed9838c88_4
            value_151 = _Cell(value_150)
            value_152 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "Set", True, True)
            value_153 = local_t2p_l1461_aebc4dd60f_10
            value_154 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_153, True)
            value_155 = _Cell(value_154)
            value_156 = _Vector([value_155], 1)
            local_t2p_l1476_18da7eec56_156 = _Cell(value_156)
            value_158 = local_t2p_l1476_18da7eec56_156
            value_159 = value_158
            value_160 = unit_73e301235121.fn_t2p_rt_core_ts_jsConstruct_93262____3fd04064d5(state, value_152, value_159, True)
            value_161 = _Cell(value_160)
            value_162 = _Vector([value_151, value_161], 2)
            local_t2p_l1477_e6f7eae089_162 = _Cell(value_162)
            value_164 = local_t2p_l1477_e6f7eae089_162
            value_165 = value_164
            value_166 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_148, value_149, value_165, "addConstant", True, True)
            value_167 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_145, value_166, True)
            value_168 = local_t2p_l1456_c9ca9afa10_3
            local_t2p_l1478_9de4f182bf_168 = value_168
            value_170 = local_t2p_l1478_9de4f182bf_168
            value_171 = "write"
            value_172 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_171,))
            value_173 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_170, value_172, True)
            local_t2p_l1479_a540d97b25_173 = value_173
            value_175 = local_t2p_l1478_9de4f182bf_168
            value_176 = local_t2p_l1479_a540d97b25_173
            value_177 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_175, value_176, True)
            local_t2p_l1480_981f205935_177 = value_177
            value_179 = local_t2p_l1480_981f205935_177
            value_180 = local_t2p_l1478_9de4f182bf_168
            value_181 = local_t2p_l1479_a540d97b25_173
            value_182 = "if (!"
            value_183 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_182,))
            value_184 = local_t2p_l1475_3ec11760ae_143
            value_185 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_184, True)
            value_186 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTemplateText_160751____a35373537a(state, value_185, True)
            value_187 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_183, value_186, True)
            value_188 = ".has("
            value_189 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_188,))
            value_190 = local_t2p_l1459_5bea5bb229_6
            value_191 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTemplateText_160751____a35373537a(state, value_190, True)
            value_192 = ")) return INVALID;"
            value_193 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_192,))
            value_194 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_191, value_193, True)
            value_195 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_189, value_194, True)
            value_196 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_187, value_195, True)
            value_197 = _Cell(value_196)
            value_198 = _Vector([value_197], 1)
            local_t2p_l1481_4fb054f1df_198 = _Cell(value_198)
            value_200 = local_t2p_l1481_4fb054f1df_198
            value_201 = value_200
            value_202 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_179, value_180, value_181, value_201, True)
            value_203 = value_202
            value_204 = local_t2p_l1459_5bea5bb229_6
            raise _Return(value_204)
        else:
            pass
        local_t2p_l1482_aa6db7a8dd_204 = True
        value_206 = local_t2p_l1482_aa6db7a8dd_204
        if value_206:
            value_207 = local_t2p_l1462_2b7c72c32e_12
            value_208 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_207, True)
            value_209 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsTypeof_133334____fcc7812e26(state, value_208, True)
            value_210 = value_209
            value_211 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_210,))
            value_212 = "string"
            value_213 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_212,))
            value_214 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_211, value_213, True)
            value_215 = value_214
            value_216 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_215,))
            value_217 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_216, True)
            if value_217:
                local_t2p_l1482_aa6db7a8dd_204 = False
                value_218 = local_t2p_l1456_c9ca9afa10_3
                local_t2p_l1483_6c868bb847_218 = value_218
                value_220 = local_t2p_l1483_6c868bb847_218
                value_221 = "write"
                value_222 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_221,))
                value_223 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_220, value_222, True)
                local_t2p_l1484_3f2dd37de8_223 = value_223
                value_225 = local_t2p_l1483_6c868bb847_218
                value_226 = local_t2p_l1484_3f2dd37de8_223
                value_227 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_225, value_226, True)
                local_t2p_l1485_573a8904c7_227 = value_227
                value_229 = local_t2p_l1485_573a8904c7_227
                value_230 = local_t2p_l1483_6c868bb847_218
                value_231 = local_t2p_l1484_3f2dd37de8_223
                def value_232():
                    nonlocal local_t2p_l1456_c9ca9afa10_3, local_t2p_l1457_fed9838c88_4, local_t2p_l1458_85e10000f8_5, local_t2p_l1459_5bea5bb229_6, local_t2p_l1482_aa6db7a8dd_204
                    value_233 = "if ("
                    value_234 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_233,))
                    value_235 = local_t2p_l1459_5bea5bb229_6
                    value_236 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTemplateText_160751____a35373537a(state, value_235, True)
                    value_237 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_234, value_236, True)
                    value_238 = " !== "
                    value_239 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_238,))
                    value_240 = state.global____npm_cache_packages_e149b34141797f1bdf_c2a4b062bd
                    value_240 = value_240._value if not value_240._state else value_240.get()
                    value_241 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleGetName_7e1a8f3bbb(state, value_240, True)
                    local_t2p_l1486_be99b795f5_241 = value_241
                    value_243 = local_t2p_l1486_be99b795f5_241
                    value_244 = "esc"
                    value_245 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_244,))
                    value_246 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_243, value_245, True)
                    local_t2p_l1487_b1015d86fd_246 = value_246
                    value_248 = local_t2p_l1486_be99b795f5_241
                    value_249 = local_t2p_l1487_b1015d86fd_246
                    value_250 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_248, value_249, True)
                    local_t2p_l1488_22110936e9_250 = value_250
                    value_252 = local_t2p_l1488_22110936e9_250
                    value_253 = local_t2p_l1486_be99b795f5_241
                    value_254 = local_t2p_l1487_b1015d86fd_246
                    value_255 = local_t2p_l1462_2b7c72c32e_12
                    value_256 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_255, True)
                    value_257 = _Cell(value_256)
                    value_258 = _Vector([value_257], 1)
                    local_t2p_l1489_0387b22330_258 = _Cell(value_258)
                    value_260 = local_t2p_l1489_0387b22330_258
                    value_261 = value_260
                    value_262 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_252, value_253, value_254, value_261, True)
                    value_263 = value_262
                    value_264 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTemplateText_160751____a35373537a(state, value_263, True)
                    value_265 = ") return INVALID;"
                    value_266 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_265,))
                    value_267 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_264, value_266, True)
                    value_268 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_239, value_267, True)
                    value_269 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_237, value_268, True)
                    value_270 = _Cell(value_269)
                    value_271 = _Vector([value_270], 1)
                    local_t2p_l1490_39ba8a5477_271 = _Cell(value_271)
                    value_273 = local_t2p_l1490_39ba8a5477_271
                    value_274 = value_273
                    return value_274
                value_275 = value_232()
                value_276 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_229, value_230, value_231, value_275, True)
                value_277 = value_276
            else:
                pass
        else:
            pass
        value_278 = local_t2p_l1482_aa6db7a8dd_204
        if value_278:
            value_279 = local_t2p_l1462_2b7c72c32e_12
            value_280 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_279, True)
            value_281 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsTypeof_133334____fcc7812e26(state, value_280, True)
            value_282 = value_281
            value_283 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_282,))
            value_284 = "number"
            value_285 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_284,))
            value_286 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_283, value_285, True)
            value_287 = value_286
            value_288 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_287,))
            local_t2p_l1491_dd7adf9f24_288 = value_288
            value_290 = local_t2p_l1491_dd7adf9f24_288
            value_291 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_290, True)
            if value_291:
                value_293 = local_t2p_l1491_dd7adf9f24_288
                value_292 = value_293
            else:
                value_294 = local_t2p_l1462_2b7c72c32e_12
                value_295 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_294, True)
                value_296 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsTypeof_133334____fcc7812e26(state, value_295, True)
                value_297 = value_296
                value_298 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_297,))
                value_299 = "boolean"
                value_300 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_299,))
                value_301 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_298, value_300, True)
                value_302 = value_301
                value_303 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_302,))
                value_292 = value_303
            value_304 = value_292
            value_305 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_304, True)
            if value_305:
                local_t2p_l1482_aa6db7a8dd_204 = False
                value_306 = local_t2p_l1456_c9ca9afa10_3
                local_t2p_l1492_348720cefc_306 = value_306
                value_308 = local_t2p_l1492_348720cefc_306
                value_309 = "write"
                value_310 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_309,))
                value_311 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_308, value_310, True)
                local_t2p_l1493_3e03d262cd_311 = value_311
                value_313 = local_t2p_l1492_348720cefc_306
                value_314 = local_t2p_l1493_3e03d262cd_311
                value_315 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_313, value_314, True)
                local_t2p_l1494_94e871ed7a_315 = value_315
                value_317 = local_t2p_l1494_94e871ed7a_315
                value_318 = local_t2p_l1492_348720cefc_306
                value_319 = local_t2p_l1493_3e03d262cd_311
                def value_320():
                    nonlocal local_t2p_l1456_c9ca9afa10_3, local_t2p_l1457_fed9838c88_4, local_t2p_l1458_85e10000f8_5, local_t2p_l1459_5bea5bb229_6, local_t2p_l1482_aa6db7a8dd_204
                    value_321 = "if ("
                    value_322 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_321,))
                    value_323 = local_t2p_l1459_5bea5bb229_6
                    value_324 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTemplateText_160751____a35373537a(state, value_323, True)
                    value_325 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_322, value_324, True)
                    value_326 = " !== "
                    value_327 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_326,))
                    value_328 = local_t2p_l1462_2b7c72c32e_12
                    value_329 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_328, True)
                    value_330 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTemplateText_160751____a35373537a(state, value_329, True)
                    value_331 = ") return INVALID;"
                    value_332 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_331,))
                    value_333 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_330, value_332, True)
                    value_334 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_327, value_333, True)
                    value_335 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_325, value_334, True)
                    value_336 = _Cell(value_335)
                    value_337 = _Vector([value_336], 1)
                    local_t2p_l1495_4f1b626b35_337 = _Cell(value_337)
                    value_339 = local_t2p_l1495_4f1b626b35_337
                    value_340 = value_339
                    return value_340
                value_341 = value_320()
                value_342 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_317, value_318, value_319, value_341, True)
                value_343 = value_342
            else:
                pass
        else:
            pass
        value_344 = local_t2p_l1482_aa6db7a8dd_204
        if value_344:
            value_345 = local_t2p_l1462_2b7c72c32e_12
            value_346 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_345, True)
            value_347 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_1
            value_348 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_346, value_347, True)
            value_349 = value_348
            value_350 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_349,))
            value_351 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_350, True)
            if value_351:
                local_t2p_l1482_aa6db7a8dd_204 = False
                value_352 = local_t2p_l1456_c9ca9afa10_3
                local_t2p_l1496_8947c97303_352 = value_352
                value_354 = local_t2p_l1496_8947c97303_352
                value_355 = "write"
                value_356 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_355,))
                value_357 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_354, value_356, True)
                local_t2p_l1497_9cb091352b_357 = value_357
                value_359 = local_t2p_l1496_8947c97303_352
                value_360 = local_t2p_l1497_9cb091352b_357
                value_361 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_359, value_360, True)
                local_t2p_l1498_b2674d39a4_361 = value_361
                value_363 = local_t2p_l1498_b2674d39a4_361
                value_364 = local_t2p_l1496_8947c97303_352
                value_365 = local_t2p_l1497_9cb091352b_357
                def value_366():
                    nonlocal local_t2p_l1456_c9ca9afa10_3, local_t2p_l1457_fed9838c88_4, local_t2p_l1458_85e10000f8_5, local_t2p_l1459_5bea5bb229_6, local_t2p_l1482_aa6db7a8dd_204
                    value_367 = "if ("
                    value_368 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_367,))
                    value_369 = local_t2p_l1459_5bea5bb229_6
                    value_370 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTemplateText_160751____a35373537a(state, value_369, True)
                    value_371 = " !== null) return INVALID;"
                    value_372 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_371,))
                    value_373 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_370, value_372, True)
                    value_374 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_368, value_373, True)
                    value_375 = _Cell(value_374)
                    value_376 = _Vector([value_375], 1)
                    local_t2p_l1499_42784488eb_376 = _Cell(value_376)
                    value_378 = local_t2p_l1499_42784488eb_376
                    value_379 = value_378
                    return value_379
                value_380 = value_366()
                value_381 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_363, value_364, value_365, value_380, True)
                value_382 = value_381
            else:
                pass
        else:
            pass
        value_383 = local_t2p_l1482_aa6db7a8dd_204
        if value_383:
            value_384 = local_t2p_l1462_2b7c72c32e_12
            value_385 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_384, True)
            value_386 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "undefined", True, True)
            value_387 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_385, value_386, True)
            value_388 = value_387
            value_389 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_388,))
            value_390 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_389, True)
            if value_390:
                local_t2p_l1482_aa6db7a8dd_204 = False
                value_391 = local_t2p_l1456_c9ca9afa10_3
                local_t2p_l1500_256fbf4309_391 = value_391
                value_393 = local_t2p_l1500_256fbf4309_391
                value_394 = "write"
                value_395 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_394,))
                value_396 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_393, value_395, True)
                local_t2p_l1501_29f929da22_396 = value_396
                value_398 = local_t2p_l1500_256fbf4309_391
                value_399 = local_t2p_l1501_29f929da22_396
                value_400 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_398, value_399, True)
                local_t2p_l1502_4282b984c5_400 = value_400
                value_402 = local_t2p_l1502_4282b984c5_400
                value_403 = local_t2p_l1500_256fbf4309_391
                value_404 = local_t2p_l1501_29f929da22_396
                def value_405():
                    nonlocal local_t2p_l1456_c9ca9afa10_3, local_t2p_l1457_fed9838c88_4, local_t2p_l1458_85e10000f8_5, local_t2p_l1459_5bea5bb229_6, local_t2p_l1482_aa6db7a8dd_204
                    value_406 = "if ("
                    value_407 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_406,))
                    value_408 = local_t2p_l1459_5bea5bb229_6
                    value_409 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTemplateText_160751____a35373537a(state, value_408, True)
                    value_410 = " !== undefined) return INVALID;"
                    value_411 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_410,))
                    value_412 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_409, value_411, True)
                    value_413 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_407, value_412, True)
                    value_414 = _Cell(value_413)
                    value_415 = _Vector([value_414], 1)
                    local_t2p_l1503_c15165fe78_415 = _Cell(value_415)
                    value_417 = local_t2p_l1503_c15165fe78_415
                    value_418 = value_417
                    return value_418
                value_419 = value_405()
                value_420 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_402, value_403, value_404, value_419, True)
                value_421 = value_420
            else:
                pass
        else:
            pass
        value_422 = local_t2p_l1482_aa6db7a8dd_204
        if value_422:
            value_423 = local_t2p_l1462_2b7c72c32e_12
            value_424 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_423, True)
            value_425 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsTypeof_133334____fcc7812e26(state, value_424, True)
            value_426 = value_425
            value_427 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_426,))
            value_428 = "bigint"
            value_429 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_428,))
            value_430 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_427, value_429, True)
            value_431 = value_430
            value_432 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_431,))
            value_433 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_432, True)
            if value_433:
                local_t2p_l1482_aa6db7a8dd_204 = False
                value_434 = local_t2p_l1456_c9ca9afa10_3
                local_t2p_l1504_5bcf5dec1c_434 = value_434
                value_436 = local_t2p_l1504_5bcf5dec1c_434
                value_437 = "write"
                value_438 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_437,))
                value_439 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_436, value_438, True)
                local_t2p_l1505_d5ef840ef8_439 = value_439
                value_441 = local_t2p_l1504_5bcf5dec1c_434
                value_442 = local_t2p_l1505_d5ef840ef8_439
                value_443 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_441, value_442, True)
                local_t2p_l1506_64be332e84_443 = value_443
                value_445 = local_t2p_l1506_64be332e84_443
                value_446 = local_t2p_l1504_5bcf5dec1c_434
                value_447 = local_t2p_l1505_d5ef840ef8_439
                def value_448():
                    nonlocal local_t2p_l1456_c9ca9afa10_3, local_t2p_l1457_fed9838c88_4, local_t2p_l1458_85e10000f8_5, local_t2p_l1459_5bea5bb229_6, local_t2p_l1482_aa6db7a8dd_204
                    value_449 = "if ("
                    value_450 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_449,))
                    value_451 = local_t2p_l1459_5bea5bb229_6
                    value_452 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTemplateText_160751____a35373537a(state, value_451, True)
                    value_453 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_450, value_452, True)
                    value_454 = " !== "
                    value_455 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_454,))
                    value_456 = local_t2p_l1462_2b7c72c32e_12
                    value_457 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_456, True)
                    value_458 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTemplateText_160751____a35373537a(state, value_457, True)
                    value_459 = "n) return INVALID;"
                    value_460 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_459,))
                    value_461 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_458, value_460, True)
                    value_462 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_455, value_461, True)
                    value_463 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_453, value_462, True)
                    value_464 = _Cell(value_463)
                    value_465 = _Vector([value_464], 1)
                    local_t2p_l1507_9728d5a870_465 = _Cell(value_465)
                    value_467 = local_t2p_l1507_9728d5a870_465
                    value_468 = value_467
                    return value_468
                value_469 = value_448()
                value_470 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_445, value_446, value_447, value_469, True)
                value_471 = value_470
            else:
                pass
        else:
            pass
        value_472 = local_t2p_l1482_aa6db7a8dd_204
        if value_472:
            value_473 = state.global____npm_cache_packages_e149b34141797f1bdf_d13e0cabbb
            value_473 = value_473._value if not value_473._state else value_473.get()
            value_474 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_473, "ZodCompileUnsupportedError", True)
            value_475 = "literal type "
            value_476 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_475,))
            value_477 = local_t2p_l1462_2b7c72c32e_12
            value_478 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_477, True)
            value_479 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsTypeof_133334____fcc7812e26(state, value_478, True)
            value_480 = value_479
            value_481 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_480,))
            value_482 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTemplateText_160751____a35373537a(state, value_481, True)
            value_483 = ""
            value_484 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_483,))
            value_485 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_482, value_484, True)
            value_486 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_476, value_485, True)
            value_487 = _Cell(value_486)
            value_488 = _Vector([value_487], 1)
            local_t2p_l1508_b6b480bde9_488 = _Cell(value_488)
            value_490 = local_t2p_l1508_b6b480bde9_488
            value_491 = value_490
            value_492 = unit_73e301235121.fn_t2p_rt_core_ts_jsConstruct_93262____3fd04064d5(state, value_474, value_491, True)
            raise _Thrown("_exception_e18b50ad06c684", value_492, True)
        else:
            pass
        value_493 = local_t2p_l1459_5bea5bb229_6
        raise _Return(value_493)
        value_494 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        raise _Return(value_494)
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_009043dc63 = False
def fn____npm_cache_packages_e149b34141797f1bdf_009043dc63(state, local_t2p_l2048_d7dbde51e2_0, local_t2p_l2049_64bdd6372b_1, local_t2p_l2050_4153e5699b_2, local_t2p_l2051_e7ca4a2013_3, local_t2p_l2052_3fc2f58468_4, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_009043dc63"
    if not _by_value:
        local_t2p_l2051_e7ca4a2013_3 = local_t2p_l2051_e7ca4a2013_3._value if not local_t2p_l2051_e7ca4a2013_3._state else local_t2p_l2051_e7ca4a2013_3.get()
        local_t2p_l2052_3fc2f58468_4 = local_t2p_l2052_3fc2f58468_4._value if not local_t2p_l2052_3fc2f58468_4._state else local_t2p_l2052_3fc2f58468_4.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_009043dc63, unit_27fa1200fdb8, unit_51fda80c043a, unit_5f1acd6a945c, unit_73e301235121, unit_7b3fe7ddb961, unit_932fa0dc201b, unit_978244ecfe9e, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_c5fed1039dd5, unit_d79bc5f7d0bd, unit_eb829ee37b31
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_009043dc63:
        from pcc_npm_zod.units.v4.core import util_ddfb7f8cc2 as unit_27fa1200fdb8
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_npm_zod.units.v4.core.compile_d5b4072fe4.functions import part_0 as unit_932fa0dc201b
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_009043dc63 = True
    try:
        value_6 = local_t2p_l2052_3fc2f58468_4
        value_7 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsTypeof_133334____fcc7812e26(state, value_6, True)
        value_8 = value_7
        value_9 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_8,))
        value_10 = "string"
        value_11 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_10,))
        value_12 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_9, value_11, True)
        value_13 = value_12
        value_14 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_13,))
        value_15 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_14, True)
        if value_15:
            value_16 = state.global____npm_cache_packages_e149b34141797f1bdf_c2a4b062bd
            value_16 = value_16._value if not value_16._state else value_16.get()
            value_17 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleGetName_7e1a8f3bbb(state, value_16, True)
            local_t2p_l2053_417bc2a860_17 = value_17
            value_19 = local_t2p_l2053_417bc2a860_17
            value_20 = "esc"
            value_21 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_20,))
            value_22 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_19, value_21, True)
            local_t2p_l2054_6957ba8b43_22 = value_22
            value_24 = local_t2p_l2053_417bc2a860_17
            value_25 = local_t2p_l2054_6957ba8b43_22
            value_26 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_24, value_25, True)
            local_t2p_l2055_903339b70d_26 = value_26
            value_28 = local_t2p_l2055_903339b70d_26
            value_29 = local_t2p_l2053_417bc2a860_17
            value_30 = local_t2p_l2054_6957ba8b43_22
            value_31 = local_t2p_l2052_3fc2f58468_4
            value_32 = _Cell(value_31)
            value_33 = _Vector([value_32], 1)
            local_t2p_l2056_5152425bb9_33 = _Cell(value_33)
            value_35 = local_t2p_l2056_5152425bb9_33
            value_36 = value_35
            value_37 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_28, value_29, value_30, value_36, True)
            value_38 = value_37
            return value_38
        else:
            pass
        def value_39():
            def invoke(argument0, argument1, argument2, argument3):
                return unit_932fa0dc201b.fn____npm_cache_packages_e149b34141797f1bdf_ed1db57fcd(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
            def clone():
                return value_39()
            return _Function(unit_932fa0dc201b.fn____npm_cache_packages_e149b34141797f1bdf_ed1db57fcd, invoke, clone, state._function_code(unit_932fa0dc201b.fn____npm_cache_packages_e149b34141797f1bdf_ed1db57fcd), (state, ))
        value_40 = value_39()
        value_41 = unit_73e301235121.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_4417b5a705(state, "___npm_cache_packages_e149b34141797f1bdf7181e56e30667a353ec3e85b0e7585c78692f24071ee73c11dc3b64aa3dba401bcb276dd83e5ec7b8a5179f47df2182316020c088fd484_package_v4_core_compile_js:10185", "addConstant", 2.0, "function addConstant(ctx, value) {\n    // Check if we already have this constant\n    for (const [name, v] of ctx.constants) {\n        if (v === value)\n            return name;\n    }\n    const name = `c${ctx.constantCounter++}`;\n    ctx.constants.set(name, value);\n    return name;\n}", True, True, value_40, True)
        value_42 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_43 = local_t2p_l2051_e7ca4a2013_3
        value_44 = _Cell(value_43)
        value_45 = local_t2p_l2052_3fc2f58468_4
        value_46 = _Cell(value_45)
        value_47 = _Vector([value_44, value_46], 2)
        local_t2p_l2057_144e9cf091_47 = _Cell(value_47)
        value_49 = local_t2p_l2057_144e9cf091_47
        value_50 = value_49
        value_51 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_41, value_42, value_50, "addConstant", True, True)
        return value_51
        value_52 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_52
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_d27b78f6b9 = False
def fn____npm_cache_packages_e149b34141797f1bdf_d27b78f6b9(state) -> None:
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_d27b78f6b9"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_d27b78f6b9, unit_2fd2b32da27f, unit_51fda80c043a, unit_71e806ae5b9b, unit_73e301235121, unit_7b3fe7ddb961, unit_8bbb157562b1, unit_9cf40e83cb9a, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_d79bc5f7d0bd, unit_d8c8de904049, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_d27b78f6b9:
        from pcc_npm_zod.units.v4.core import compile_d5b4072fe4 as unit_2fd2b32da27f
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_npm_zod.units.v4.core.compile_d5b4072fe4.functions import part_4 as unit_71e806ae5b9b
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_npm_zod.units.v4.core.compile_d5b4072fe4.functions import part_7 as unit_d8c8de904049
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_d27b78f6b9 = True
    try:
        value_1 = state.global____npm_cache_packages_e149b34141797f1bdf_0f80d51e97
        value_1 = value_1._value if not value_1._state else value_1.get()
        value_2 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "Symbol", True, True)
        local_t2p_l2337_9ad04fbb3f_2 = value_2
        value_4 = local_t2p_l2337_9ad04fbb3f_2
        value_5 = "for"
        value_6 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_5,))
        value_7 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_4, value_6, True)
        local_t2p_l2338_8fc45c7d22_7 = value_7
        value_9 = local_t2p_l2337_9ad04fbb3f_2
        value_10 = local_t2p_l2338_8fc45c7d22_7
        value_11 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_9, value_10, True)
        local_t2p_l2339_171167be62_11 = value_11
        value_13 = local_t2p_l2339_171167be62_11
        value_14 = local_t2p_l2337_9ad04fbb3f_2
        value_15 = local_t2p_l2338_8fc45c7d22_7
        value_16 = "zod.compile.invalid"
        value_17 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_16,))
        value_18 = _Cell(value_17)
        value_19 = _Vector([value_18], 1)
        local_t2p_l2340_8fa05b7b78_19 = _Cell(value_19)
        value_21 = local_t2p_l2340_8fa05b7b78_19
        value_22 = value_21
        value_23 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_13, value_14, value_15, value_22, True)
        value_24 = value_23
        value_25 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_1, value_24, True)
        value_26 = state.global____npm_cache_packages_e149b34141797f1bdf_0652280c1c
        value_26 = value_26._value if not value_26._state else value_26.get()
        value_27 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "Symbol", True, True)
        local_t2p_l2341_083491e715_27 = value_27
        value_29 = local_t2p_l2341_083491e715_27
        value_30 = "for"
        value_31 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_30,))
        value_32 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_29, value_31, True)
        local_t2p_l2342_2f737e7ace_32 = value_32
        value_34 = local_t2p_l2341_083491e715_27
        value_35 = local_t2p_l2342_2f737e7ace_32
        value_36 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_34, value_35, True)
        local_t2p_l2343_dd5209a7e6_36 = value_36
        value_38 = local_t2p_l2343_dd5209a7e6_36
        value_39 = local_t2p_l2341_083491e715_27
        value_40 = local_t2p_l2342_2f737e7ace_32
        value_41 = "zod.compile.fallback"
        value_42 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_41,))
        value_43 = _Cell(value_42)
        value_44 = _Vector([value_43], 1)
        local_t2p_l2344_70d877a1d5_44 = _Cell(value_44)
        value_46 = local_t2p_l2344_70d877a1d5_44
        value_47 = value_46
        value_48 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_38, value_39, value_40, value_47, True)
        value_49 = value_48
        value_50 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_26, value_49, True)
        value_51 = state.global____npm_cache_packages_e149b34141797f1bdf_9a949a3422
        value_51 = value_51._value if not value_51._state else value_51.get()
        value_52 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "ZodCompileAsyncError", False, True)
        local_t2p_l2345_cd29fafb41_52 = value_52
        value_54 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "Error", True, True)
        local_t2p_l2346_a1a331084c_54 = value_54
        value_56 = local_t2p_l2345_cd29fafb41_52
        value_57 = _Cell(value_56)
        value_58 = local_t2p_l2346_a1a331084c_54
        value_59 = _Cell(value_58)
        def value_60(capture0, capture1):
            def invoke(argument2, argument3, argument4):
                return unit_71e806ae5b9b.fn____npm_cache_packages_e149b34141797f1bdf_99ac6c7fd1(state, capture0, capture1, _Cell(argument2), _Cell(argument3), _Cell(argument4))
            def clone():
                value_61 = capture0._value if not capture0._state else capture0.get()
                value_62 = _Cell(value_61)
                value_63 = capture1._value if not capture1._state else capture1.get()
                value_64 = _storage._copy_e18b50ad06c684(value_63, True)
                value_65 = _Cell(value_64)
                return value_60(value_62, value_65)
            return _Function(unit_71e806ae5b9b.fn____npm_cache_packages_e149b34141797f1bdf_99ac6c7fd1, invoke, clone, state._function_code(unit_71e806ae5b9b.fn____npm_cache_packages_e149b34141797f1bdf_99ac6c7fd1), (state, capture0, capture1,))
        value_66 = value_60(value_57, value_59)
        value_67 = local_t2p_l2346_a1a331084c_54
        value_68 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsSourceDerivedClassNew_8_ed5bc98dac(state, "ZodCompileAsyncError", value_66, value_67, True)
        local_t2p_l2347_7bbaf5969e_68 = value_68
        value_70 = local_t2p_l2347_7bbaf5969e_68
        value_71 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_70, "prototype", True)
        local_t2p_l2348_bc727b0b5f_71 = value_71
        value_73 = local_t2p_l2345_cd29fafb41_52
        value_74 = local_t2p_l2347_7bbaf5969e_68
        value_75 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_73, value_74, True)
        value_76 = local_t2p_l2347_7bbaf5969e_68
        value_77 = value_76
        value_78 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_51, value_77, True)
        value_79 = state.global____npm_cache_packages_e149b34141797f1bdf_d13e0cabbb
        value_79 = value_79._value if not value_79._state else value_79.get()
        value_80 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "ZodCompileUnsupportedError", False, True)
        local_t2p_l2349_f13839ddf0_80 = value_80
        value_82 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "Error", True, True)
        local_t2p_l2350_da6fda5d85_82 = value_82
        value_84 = local_t2p_l2349_f13839ddf0_80
        value_85 = _Cell(value_84)
        value_86 = local_t2p_l2350_da6fda5d85_82
        value_87 = _Cell(value_86)
        def value_88(capture0, capture1):
            def invoke(argument2, argument3, argument4):
                return unit_d8c8de904049.fn____npm_cache_packages_e149b34141797f1bdf_1d2b18b4cc(state, capture0, capture1, _Cell(argument2), _Cell(argument3), _Cell(argument4))
            def clone():
                value_89 = capture0._value if not capture0._state else capture0.get()
                value_90 = _Cell(value_89)
                value_91 = capture1._value if not capture1._state else capture1.get()
                value_92 = _storage._copy_e18b50ad06c684(value_91, True)
                value_93 = _Cell(value_92)
                return value_88(value_90, value_93)
            return _Function(unit_d8c8de904049.fn____npm_cache_packages_e149b34141797f1bdf_1d2b18b4cc, invoke, clone, state._function_code(unit_d8c8de904049.fn____npm_cache_packages_e149b34141797f1bdf_1d2b18b4cc), (state, capture0, capture1,))
        value_94 = value_88(value_85, value_87)
        value_95 = local_t2p_l2350_da6fda5d85_82
        value_96 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsSourceDerivedClassNew_8_ed5bc98dac(state, "ZodCompileUnsupportedError", value_94, value_95, True)
        local_t2p_l2351_6554d40a5d_96 = value_96
        value_98 = local_t2p_l2351_6554d40a5d_96
        value_99 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_98, "prototype", True)
        local_t2p_l2352_17d3714f0e_99 = value_99
        value_101 = local_t2p_l2349_f13839ddf0_80
        value_102 = local_t2p_l2351_6554d40a5d_96
        value_103 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_101, value_102, True)
        value_104 = local_t2p_l2351_6554d40a5d_96
        value_105 = value_104
        value_106 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_79, value_105, True)
        value_107 = state.global____npm_cache_packages_e149b34141797f1bdf_306b91a0e9
        value_107 = value_107._value if not value_107._state else value_107.get()
        value_108 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "Set", True, True)
        value_109 = "max_size"
        value_110 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_109,))
        value_111 = _Cell(value_110)
        value_112 = "min_size"
        value_113 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_112,))
        value_114 = _Cell(value_113)
        value_115 = "size_equals"
        value_116 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_115,))
        value_117 = _Cell(value_116)
        value_118 = "max_length"
        value_119 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_118,))
        value_120 = _Cell(value_119)
        value_121 = "min_length"
        value_122 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_121,))
        value_123 = _Cell(value_122)
        value_124 = "length_equals"
        value_125 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_124,))
        value_126 = _Cell(value_125)
        value_127 = _Vector([value_111, value_114, value_117, value_120, value_123, value_126], 6)
        local_t2p_l2353_543e622721_127 = _Cell(value_127)
        value_129 = local_t2p_l2353_543e622721_127
        value_130 = value_129
        value_131 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArrayNew_64670____2ea65cc3ef(state, value_130, True)
        value_132 = _Cell(value_131)
        value_133 = _Vector([value_132], 1)
        local_t2p_l2354_660a0812e7_133 = _Cell(value_133)
        value_135 = local_t2p_l2354_660a0812e7_133
        value_136 = value_135
        value_137 = unit_73e301235121.fn_t2p_rt_core_ts_jsConstruct_93262____3fd04064d5(state, value_108, value_136, True)
        value_138 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_107, value_137, True)
        value_139 = state.global____npm_cache_packages_e149b34141797f1bdf_d1fc089de8
        value_139 = value_139._value if not value_139._state else value_139.get()
        value_140 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "Set", True, True)
        value_141 = "cidrv4"
        value_142 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_141,))
        value_143 = _Cell(value_142)
        value_144 = "cuid"
        value_145 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_144,))
        value_146 = _Cell(value_145)
        value_147 = "cuid2"
        value_148 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_147,))
        value_149 = _Cell(value_148)
        value_150 = "date"
        value_151 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_150,))
        value_152 = _Cell(value_151)
        value_153 = "datetime"
        value_154 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_153,))
        value_155 = _Cell(value_154)
        value_156 = "duration"
        value_157 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_156,))
        value_158 = _Cell(value_157)
        value_159 = "e164"
        value_160 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_159,))
        value_161 = _Cell(value_160)
        value_162 = "email"
        value_163 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_162,))
        value_164 = _Cell(value_163)
        value_165 = "emoji"
        value_166 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_165,))
        value_167 = _Cell(value_166)
        value_168 = "ends_with"
        value_169 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_168,))
        value_170 = _Cell(value_169)
        value_171 = "guid"
        value_172 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_171,))
        value_173 = _Cell(value_172)
        value_174 = "includes"
        value_175 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_174,))
        value_176 = _Cell(value_175)
        value_177 = "ipv4"
        value_178 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_177,))
        value_179 = _Cell(value_178)
        value_180 = "ksuid"
        value_181 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_180,))
        value_182 = _Cell(value_181)
        value_183 = "lowercase"
        value_184 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_183,))
        value_185 = _Cell(value_184)
        value_186 = "mac"
        value_187 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_186,))
        value_188 = _Cell(value_187)
        value_189 = "nanoid"
        value_190 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_189,))
        value_191 = _Cell(value_190)
        value_192 = "regex"
        value_193 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_192,))
        value_194 = _Cell(value_193)
        value_195 = "starts_with"
        value_196 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_195,))
        value_197 = _Cell(value_196)
        value_198 = "time"
        value_199 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_198,))
        value_200 = _Cell(value_199)
        value_201 = "ulid"
        value_202 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_201,))
        value_203 = _Cell(value_202)
        value_204 = "uppercase"
        value_205 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_204,))
        value_206 = _Cell(value_205)
        value_207 = "uuid"
        value_208 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_207,))
        value_209 = _Cell(value_208)
        value_210 = "xid"
        value_211 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_210,))
        value_212 = _Cell(value_211)
        value_213 = _Vector([value_143, value_146, value_149, value_152, value_155, value_158, value_161, value_164, value_167, value_170, value_173, value_176, value_179, value_182, value_185, value_188, value_191, value_194, value_197, value_200, value_203, value_206, value_209, value_212], 24)
        local_t2p_l2355_3bb19a01d8_213 = _Cell(value_213)
        value_215 = local_t2p_l2355_3bb19a01d8_213
        value_216 = value_215
        value_217 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArrayNew_64670____2ea65cc3ef(state, value_216, True)
        value_218 = _Cell(value_217)
        value_219 = _Vector([value_218], 1)
        local_t2p_l2356_53befdf30a_219 = _Cell(value_219)
        value_221 = local_t2p_l2356_53befdf30a_219
        value_222 = value_221
        value_223 = unit_73e301235121.fn_t2p_rt_core_ts_jsConstruct_93262____3fd04064d5(state, value_140, value_222, True)
        value_224 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_139, value_223, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_af6070c12a = False
def fn____npm_cache_packages_e149b34141797f1bdf_af6070c12a(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_af6070c12a"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_af6070c12a, unit_05c5b9600a1d
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_af6070c12a:
        from pcc_npm_zod.units.v4.core import core_16267fbb1d as unit_05c5b9600a1d
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_af6070c12a = True
    _leaf_result = None
    value_1 = state.global____npm_cache_packages_e149b34141797f1bdf_63a5eda812
    value_1 = value_1._value if not value_1._state else value_1.get()
    _leaf_result = value_1
    return _leaf_result

_linked_fn____npm_cache_packages_e149b34141797f1bdf_46cbccff3a = False
def fn____npm_cache_packages_e149b34141797f1bdf_46cbccff3a(state, local_t2p_l2680_bff87c0e41_0, local_t2p_l2681_1849d71306_1, local_t2p_l2682_caff49f910_2, local_t2p_l2683_2c4d508d0a_3, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_46cbccff3a"
    if not _by_value:
        local_t2p_l2680_bff87c0e41_0 = local_t2p_l2680_bff87c0e41_0._value if not local_t2p_l2680_bff87c0e41_0._state else local_t2p_l2680_bff87c0e41_0.get()
        local_t2p_l2681_1849d71306_1 = local_t2p_l2681_1849d71306_1._value if not local_t2p_l2681_1849d71306_1._state else local_t2p_l2681_1849d71306_1.get()
        local_t2p_l2683_2c4d508d0a_3 = local_t2p_l2683_2c4d508d0a_3._value if not local_t2p_l2683_2c4d508d0a_3._state else local_t2p_l2683_2c4d508d0a_3.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_46cbccff3a, unit_51fda80c043a
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_46cbccff3a:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_46cbccff3a = True
    try:
        value_5 = local_t2p_l2681_1849d71306_1
        value_6 = _Cell(value_5)
        value_7 = local_t2p_l2683_2c4d508d0a_3
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l2680_bff87c0e41_0
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l2683_2c4d508d0a_3
        value_12 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_11, 0.0, True)
        value_13 = local_t2p_l2683_2c4d508d0a_3
        value_14 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_13, 1.0, True)
        value_15 = fn____npm_cache_packages_e149b34141797f1bdf_489cf67a16(state, value_6, value_8, value_10, value_12, value_14, True)
        return value_15
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_6871d386c1 = False
def fn____npm_cache_packages_e149b34141797f1bdf_6871d386c1(state, local_t2p_l2712_173d379e21_0, local_t2p_l2713_4d73d1a0a8_1, local_t2p_l2714_5f09b40455_2, local_t2p_l2715_8533fecfc4_3, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_6871d386c1"
    if not _by_value:
        local_t2p_l2712_173d379e21_0 = local_t2p_l2712_173d379e21_0._value if not local_t2p_l2712_173d379e21_0._state else local_t2p_l2712_173d379e21_0.get()
        local_t2p_l2713_4d73d1a0a8_1 = local_t2p_l2713_4d73d1a0a8_1._value if not local_t2p_l2713_4d73d1a0a8_1._state else local_t2p_l2713_4d73d1a0a8_1.get()
        local_t2p_l2715_8533fecfc4_3 = local_t2p_l2715_8533fecfc4_3._value if not local_t2p_l2715_8533fecfc4_3._state else local_t2p_l2715_8533fecfc4_3.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_6871d386c1, unit_51fda80c043a, unit_f8e191a28db2
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_6871d386c1:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_npm_zod.units.v4.core.compile_d5b4072fe4.functions import part_3 as unit_f8e191a28db2
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_6871d386c1 = True
    try:
        value_5 = local_t2p_l2713_4d73d1a0a8_1
        value_6 = _Cell(value_5)
        value_7 = local_t2p_l2715_8533fecfc4_3
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l2712_173d379e21_0
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l2715_8533fecfc4_3
        value_12 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_11, 0.0, True)
        value_13 = local_t2p_l2715_8533fecfc4_3
        value_14 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_13, 1.0, True)
        value_15 = local_t2p_l2715_8533fecfc4_3
        value_16 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_15, 2.0, True)
        value_17 = local_t2p_l2715_8533fecfc4_3
        value_18 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_17, 3.0, True)
        value_19 = local_t2p_l2715_8533fecfc4_3
        value_20 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_19, 4.0, True)
        value_21 = unit_f8e191a28db2.fn____npm_cache_packages_e149b34141797f1bdf_044e12bc71(state, value_6, value_8, value_10, value_12, value_14, value_16, value_18, value_20, True)
        return value_21
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_d614c14e76 = False
def fn____npm_cache_packages_e149b34141797f1bdf_d614c14e76(state, local_t2p_l2770_a2500dc49a_0, local_t2p_l2771_750fd8f00f_1, local_t2p_l2772_2f3dbbb2c9_2, local_t2p_l2773_6a20345c5f_3, local_t2p_l2774_9c6f0d3278_4, local_t2p_l2775_f58ca8aef3_5, local_t2p_l2776_5b73c7619d_6, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_d614c14e76"
    if not _by_value:
        local_t2p_l2770_a2500dc49a_0 = local_t2p_l2770_a2500dc49a_0._value if not local_t2p_l2770_a2500dc49a_0._state else local_t2p_l2770_a2500dc49a_0.get()
        local_t2p_l2771_750fd8f00f_1 = local_t2p_l2771_750fd8f00f_1._value if not local_t2p_l2771_750fd8f00f_1._state else local_t2p_l2771_750fd8f00f_1.get()
        local_t2p_l2772_2f3dbbb2c9_2 = local_t2p_l2772_2f3dbbb2c9_2._value if not local_t2p_l2772_2f3dbbb2c9_2._state else local_t2p_l2772_2f3dbbb2c9_2.get()
        local_t2p_l2776_5b73c7619d_6 = local_t2p_l2776_5b73c7619d_6._value if not local_t2p_l2776_5b73c7619d_6._state else local_t2p_l2776_5b73c7619d_6.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_d614c14e76, unit_51fda80c043a, unit_7b3fe7ddb961, unit_978244ecfe9e, unit_a28d0c353178, unit_ac2a4879f67a, unit_d79bc5f7d0bd
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_d614c14e76:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_d614c14e76 = True
    try:
        value_8 = local_t2p_l2776_5b73c7619d_6
        local_t2p_l2777_fe9804094c_8 = value_8
        value_10 = local_t2p_l2777_fe9804094c_8
        value_11 = "write"
        value_12 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_11,))
        value_13 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_10, value_12, True)
        local_t2p_l2778_f72c3ae2ed_13 = value_13
        value_15 = local_t2p_l2777_fe9804094c_8
        value_16 = local_t2p_l2778_f72c3ae2ed_13
        value_17 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_15, value_16, True)
        local_t2p_l2779_f1688a00a4_17 = value_17
        value_19 = local_t2p_l2779_f1688a00a4_17
        value_20 = local_t2p_l2777_fe9804094c_8
        value_21 = local_t2p_l2778_f72c3ae2ed_13
        value_22 = "if ("
        value_23 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_22,))
        value_24 = local_t2p_l2771_750fd8f00f_1
        value_25 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_24, True)
        value_26 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTemplateText_160751____a35373537a(state, value_25, True)
        value_27 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_23, value_26, True)
        value_28 = " in "
        value_29 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_28,))
        value_30 = local_t2p_l2770_a2500dc49a_0
        value_31 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTemplateText_160751____a35373537a(state, value_30, True)
        value_32 = ") return INVALID;"
        value_33 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_32,))
        value_34 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_31, value_33, True)
        value_35 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_29, value_34, True)
        value_36 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_27, value_35, True)
        value_37 = _Cell(value_36)
        value_38 = _Vector([value_37], 1)
        local_t2p_l2780_f94fce7664_38 = _Cell(value_38)
        value_40 = local_t2p_l2780_f94fce7664_38
        value_41 = value_40
        value_42 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_19, value_20, value_21, value_41, True)
        value_43 = value_42
        value_44 = local_t2p_l2776_5b73c7619d_6
        local_t2p_l2781_9e59dacc4d_44 = value_44
        value_46 = local_t2p_l2781_9e59dacc4d_44
        value_47 = "write"
        value_48 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_47,))
        value_49 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_46, value_48, True)
        local_t2p_l2782_f8b153b9a7_49 = value_49
        value_51 = local_t2p_l2781_9e59dacc4d_44
        value_52 = local_t2p_l2782_f8b153b9a7_49
        value_53 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_51, value_52, True)
        local_t2p_l2783_ca3cacd1eb_53 = value_53
        value_55 = local_t2p_l2783_ca3cacd1eb_53
        value_56 = local_t2p_l2781_9e59dacc4d_44
        value_57 = local_t2p_l2782_f8b153b9a7_49
        value_58 = ""
        value_59 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_58,))
        value_60 = local_t2p_l2772_2f3dbbb2c9_2
        value_61 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_60, True)
        value_62 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTemplateText_160751____a35373537a(state, value_61, True)
        value_63 = " = undefined;"
        value_64 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_63,))
        value_65 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_62, value_64, True)
        value_66 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_59, value_65, True)
        value_67 = _Cell(value_66)
        value_68 = _Vector([value_67], 1)
        local_t2p_l2784_ded9404392_68 = _Cell(value_68)
        value_70 = local_t2p_l2784_ded9404392_68
        value_71 = value_70
        value_72 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_55, value_56, value_57, value_71, True)
        value_73 = value_72
        value_74 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_74
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_96e8ffaf84 = False
def fn____npm_cache_packages_e149b34141797f1bdf_96e8ffaf84(state, local_t2p_l2830_06e9b8a91d_0, local_t2p_l2831_ff698e289d_1, local_t2p_l2832_bc805943a5_2, local_t2p_l2833_48273588a6_3, local_t2p_l2834_9e271826bf_4, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_96e8ffaf84"
    if not _by_value:
        local_t2p_l2830_06e9b8a91d_0 = local_t2p_l2830_06e9b8a91d_0._value if not local_t2p_l2830_06e9b8a91d_0._state else local_t2p_l2830_06e9b8a91d_0.get()
        local_t2p_l2834_9e271826bf_4 = local_t2p_l2834_9e271826bf_4._value if not local_t2p_l2834_9e271826bf_4._state else local_t2p_l2834_9e271826bf_4.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_96e8ffaf84, unit_3096248fcb8f, unit_3d0c4d3b503e, unit_73e301235121, unit_978244ecfe9e, unit_a28d0c353178, unit_a3f5c78ce292, unit_d68edc6a040f, unit_d79bc5f7d0bd
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_96e8ffaf84:
        from pcc_npm_zod.units.v4.core.compile_d5b4072fe4.functions import part_5 as unit_3096248fcb8f
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_npm_zod.units.v4.core.compile_d5b4072fe4.functions import part_c as unit_d68edc6a040f
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_96e8ffaf84 = True
    try:
        def value_6():
            def invoke(argument0, argument1, argument2, argument3):
                return unit_3096248fcb8f.fn____npm_cache_packages_e149b34141797f1bdf_c8735e9c13(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
            def clone():
                return value_6()
            return _Function(unit_3096248fcb8f.fn____npm_cache_packages_e149b34141797f1bdf_c8735e9c13, invoke, clone, state._function_code(unit_3096248fcb8f.fn____npm_cache_packages_e149b34141797f1bdf_c8735e9c13), (state, ))
        value_7 = value_6()
        value_8 = unit_73e301235121.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_4417b5a705(state, "___npm_cache_packages_e149b34141797f1bdf7181e56e30667a353ec3e85b0e7585c78692f24071ee73c11dc3b64aa3dba401bcb276dd83e5ec7b8a5179f47df2182316020c088fd484_package_v4_core_compile_js:54977", "mayOmitUndefined", 1.0, "function mayOmitUndefined(schema) {\n    return (schema._zod.optin !== \"defaulted\" || schema._zod.optout === \"optional\") && mayOutputUndefined(schema);\n}", True, True, value_7, True)
        value_9 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_10 = local_t2p_l2830_06e9b8a91d_0
        value_11 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_10, True)
        value_12 = local_t2p_l2834_9e271826bf_4
        value_13 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsGetKey_358758____d3e7ff3efc(state, value_11, value_12, True)
        value_14 = _Cell(value_13)
        value_15 = _Vector([value_14], 1)
        local_t2p_l2835_b54cb63013_15 = _Cell(value_15)
        value_17 = local_t2p_l2835_b54cb63013_15
        value_18 = value_17
        value_19 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_8, value_9, value_18, "mayOmitUndefined", True, True)
        local_t2p_l2836_8b350e58bf_19 = value_19
        value_21 = local_t2p_l2836_8b350e58bf_19
        value_22 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_21, True)
        if value_22:
            value_24 = local_t2p_l2836_8b350e58bf_19
            value_23 = value_24
        else:
            def value_25():
                def invoke(argument0, argument1, argument2, argument3):
                    return unit_d68edc6a040f.fn____npm_cache_packages_e149b34141797f1bdf_1252c9f3d7(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                def clone():
                    return value_25()
                return _Function(unit_d68edc6a040f.fn____npm_cache_packages_e149b34141797f1bdf_1252c9f3d7, invoke, clone, state._function_code(unit_d68edc6a040f.fn____npm_cache_packages_e149b34141797f1bdf_1252c9f3d7), (state, ))
            value_26 = value_25()
            value_27 = unit_73e301235121.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_4417b5a705(state, "___npm_cache_packages_e149b34141797f1bdf7181e56e30667a353ec3e85b0e7585c78692f24071ee73c11dc3b64aa3dba401bcb276dd83e5ec7b8a5179f47df2182316020c088fd484_package_v4_core_compile_js:54858", "dropsWhenAbsent", 1.0, "function dropsWhenAbsent(schema) {\n    return schema._zod.optin === \"optional\" && schema._zod.optout === \"optional\";\n}", True, True, value_26, True)
            value_28 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
            value_29 = local_t2p_l2830_06e9b8a91d_0
            value_30 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_29, True)
            value_31 = local_t2p_l2834_9e271826bf_4
            value_32 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsGetKey_358758____d3e7ff3efc(state, value_30, value_31, True)
            value_33 = _Cell(value_32)
            value_34 = _Vector([value_33], 1)
            local_t2p_l2837_08f82a80b7_34 = _Cell(value_34)
            value_36 = local_t2p_l2837_08f82a80b7_34
            value_37 = value_36
            value_38 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_27, value_28, value_37, "dropsWhenAbsent", True, True)
            value_23 = value_38
        value_39 = value_23
        return value_39
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_274680ba51 = False
def fn____npm_cache_packages_e149b34141797f1bdf_274680ba51(state, local_t2p_l2993_e5cea47005_0, local_t2p_l2994_cd3209d387_1, local_t2p_l2995_862335a8ef_2, local_t2p_l2996_476de69057_3, local_t2p_l2997_9edd02748a_4, local_t2p_l2998_84fcc5a97f_5, local_t2p_l2999_1add79faf1_6, local_t2p_l3000_0369104f6f_7, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_274680ba51"
    if not _by_value:
        local_t2p_l2993_e5cea47005_0 = local_t2p_l2993_e5cea47005_0._value if not local_t2p_l2993_e5cea47005_0._state else local_t2p_l2993_e5cea47005_0.get()
        local_t2p_l2994_cd3209d387_1 = local_t2p_l2994_cd3209d387_1._value if not local_t2p_l2994_cd3209d387_1._state else local_t2p_l2994_cd3209d387_1.get()
        local_t2p_l2995_862335a8ef_2 = local_t2p_l2995_862335a8ef_2._value if not local_t2p_l2995_862335a8ef_2._state else local_t2p_l2995_862335a8ef_2.get()
        local_t2p_l2996_476de69057_3 = local_t2p_l2996_476de69057_3._value if not local_t2p_l2996_476de69057_3._state else local_t2p_l2996_476de69057_3.get()
        local_t2p_l3000_0369104f6f_7 = local_t2p_l3000_0369104f6f_7._value if not local_t2p_l3000_0369104f6f_7._state else local_t2p_l3000_0369104f6f_7.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_274680ba51, unit_51fda80c043a, unit_67ea2f6cc884, unit_73e301235121, unit_7b3fe7ddb961, unit_978244ecfe9e, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_d79bc5f7d0bd, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_274680ba51:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_npm_zod.units.v4.core.compile_d5b4072fe4.functions import part_2 as unit_67ea2f6cc884
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_274680ba51 = True
    try:
        value_9 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "innerOutput", False, True)
        local_t2p_l3001_4271ffbde1_9 = value_9
        value_11 = local_t2p_l3001_4271ffbde1_9
        def value_12():
            def invoke(argument0, argument1, argument2, argument3):
                return unit_67ea2f6cc884.fn____npm_cache_packages_e149b34141797f1bdf_efefb7567d(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
            def clone():
                return value_12()
            return _Function(unit_67ea2f6cc884.fn____npm_cache_packages_e149b34141797f1bdf_efefb7567d, invoke, clone, state._function_code(unit_67ea2f6cc884.fn____npm_cache_packages_e149b34141797f1bdf_efefb7567d), (state, ))
        value_13 = value_12()
        value_14 = unit_73e301235121.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_4417b5a705(state, "___npm_cache_packages_e149b34141797f1bdf7181e56e30667a353ec3e85b0e7585c78692f24071ee73c11dc3b64aa3dba401bcb276dd83e5ec7b8a5179f47df2182316020c088fd484_package_v4_core_compile_js:34243", "generateCheck", 4.0, "function generateCheck(doc, ctx, schema, accessor, needsValue = true) {\n    const def = schema._zod.def;\n    const type = def.type;\n    // A coercing schema would compile to the bare type test and reject what it should convert; inside a union that reads as a rejected branch, so refuse at codegen.\n    if (def.coerce) {\n        throw new ZodCompileUnsupportedError(`coercion (z.coerce.${type}())`);\n    }\n    // A node builds its output when its caller reads one, or when it carries checks of its own, since a check reads what was built. One polarity for the whole walk: this is what the node does, and it is what its children are told they need.\n    const buildsValue = needsValue || !!def.checks?.length;\n    let typeAccessor;\n    switch (type) {\n        case \"string\":\n            typeAccessor = generateStringCheck(doc, ctx, schema, accessor, buildsValue);\n            break;\n        case \"number\":\n            typeAccessor = generateNumberCheck(doc, schema, accessor);\n            break;\n        case \"boolean\":\n            typeAccessor = generateBooleanCheck(doc, accessor);\n            break;\n        case \"bigint\":\n            typeAccessor = generateBigIntCheck(doc, schema, accessor);\n            break;\n        case \"symbol\":\n            typeAccessor = generateSymbolCheck(doc, accessor);\n            break;\n        case \"undefined\":\n            typeAccessor = generateUndefinedCheck(doc, accessor);\n            break;\n        case \"null\":\n            typeAccessor = generateNullCheck(doc, accessor);\n            break;\n        case \"any\":\n        case \"unknown\":\n            // No check needed - pass through\n            typeAccessor = accessor;\n            break;\n        case \"never\":\n            doc.write(\"return INVALID;\");\n            typeAccessor = accessor;\n            break;\n        case \"void\":\n            typeAccessor = generateVoidCheck(doc, accessor);\n            break;\n        case \"nan\":\n            typeAccessor = generateNaNCheck(doc, accessor);\n            break;\n        case \"date\":\n            typeAccessor = generateDateCheck(doc, accessor);\n            break;\n        case \"object\":\n            typeAccessor = generateObjectCheck(doc, ctx, schema, accessor, buildsValue);\n            break;\n        case \"optional\":\n            typeAccessor = generateOptionalCheck(doc, ctx, schema, accessor, buildsValue);\n            break;\n        case \"nullable\":\n            typeAccessor = generateNullableCheck(doc, ctx, schema, accessor, buildsValue);\n            break;\n        case \"array\":\n            typeAccessor = generateArrayCheck(doc, ctx, schema, accessor, buildsValue);\n            break;\n        case \"literal\":\n            typeAccessor = generateLiteralCheck(doc, ctx, schema, accessor);\n            break;\n        case \"enum\":\n            typeAccessor = generateEnumCheck(doc, ctx, schema, accessor);\n            break;\n        case \"readonly\": {\n            const innerOut = generateWrapperCheck(doc, ctx, schema, accessor);\n            // Runtime freezes the parsed value (schemas.ts handleReadonlyResult).\n            const frozenVar = newVar(ctx);\n            doc.write(`const ${frozenVar} = Object.freeze(${innerOut});`);\n            typeAccessor = frozenVar;\n            break;\n        }\n        case \"success\":\n            // Runtime output is `issues.length === 0`. The fast path only reaches\n            // here when the inner check passed (failure returns INVALID and the\n            // runtime fallback reproduces the inner issues), so the output is\n            // always `true`.\n            generateWrapperCheck(doc, ctx, schema, accessor);\n            typeAccessor = \"true\";\n            break;\n        case \"default\":\n        case \"prefault\":\n            typeAccessor = generateDefaultCheck(doc, ctx, schema, accessor);\n            break;\n        case \"nonoptional\":\n            typeAccessor = generateNonOptionalCheck(doc, ctx, schema, accessor);\n            break;\n        case \"tuple\":\n            typeAccessor = generateTupleCheck(doc, ctx, schema, accessor);\n            break;\n        case \"union\":\n            typeAccessor = generateUnionCheck(doc, ctx, schema, accessor);\n            break;\n        case \"intersection\":\n            typeAccessor = generateIntersectionCheck(doc, ctx, schema, accessor);\n            break;\n        case \"record\":\n            typeAccessor = generateRecordCheck(doc, ctx, schema, accessor);\n            break;\n        case \"map\":\n            typeAccessor = generateMapCheck(doc, ctx, schema, accessor);\n            break;\n        case \"set\":\n            typeAccessor = generateSetCheck(doc, ctx, schema, accessor);\n            break;\n        case \"file\":\n            typeAccessor = generateFileCheck(doc, accessor);\n            break;\n        case \"template_literal\":\n            typeAccessor = generateTemplateLiteralCheck(doc, ctx, schema, accessor);\n            break;\n        case \"lazy\":\n            typeAccessor = generateLazyCheck(doc, ctx, schema, accessor);\n            break;\n        case \"pipe\":\n            typeAccessor = generatePipeCheck(doc, ctx, schema, accessor);\n            break;\n        case \"custom\":\n            typeAccessor = generateCustomCheck(doc, ctx, schema, accessor);\n            break;\n        case \"transform\":\n            typeAccessor = generateTransformCheck(doc, ctx, schema, accessor);\n            break;\n        case \"catch\":\n            typeAccessor = generateCatchCheck(doc, ctx, schema, accessor);\n            break;\n        default: {\n            void type;\n            throw new ZodCompileUnsupportedError(`schema type ${type}`);\n        }\n    }\n    // a node that built nothing has no checks to run: not building requires an empty check list\n    if (typeAccessor === null)\n        return null;\n    // Generate checks after the type-specific validation (may transform value)\n    return generateChecks(doc, ctx, schema, typeAccessor);\n}", True, True, value_13, True)
        value_15 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_16 = local_t2p_l3000_0369104f6f_7
        value_17 = _Cell(value_16)
        value_18 = local_t2p_l2993_e5cea47005_0
        value_19 = _Cell(value_18)
        value_20 = local_t2p_l2995_862335a8ef_2
        value_21 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_20, True)
        value_22 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_21, "innerType", True)
        value_23 = _Cell(value_22)
        value_24 = local_t2p_l2994_cd3209d387_1
        value_25 = _Cell(value_24)
        value_26 = _Vector([value_17, value_19, value_23, value_25], 4)
        local_t2p_l3002_91894a82a2_26 = _Cell(value_26)
        value_28 = local_t2p_l3002_91894a82a2_26
        value_29 = value_28
        value_30 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_14, value_15, value_29, "generateCheck", True, True)
        value_31 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_11, value_30, True)
        value_32 = local_t2p_l3000_0369104f6f_7
        local_t2p_l3003_bab5fb34ad_32 = value_32
        value_34 = local_t2p_l3003_bab5fb34ad_32
        value_35 = "write"
        value_36 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_35,))
        value_37 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_34, value_36, True)
        local_t2p_l3004_fceeff3972_37 = value_37
        value_39 = local_t2p_l3003_bab5fb34ad_32
        value_40 = local_t2p_l3004_fceeff3972_37
        value_41 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_39, value_40, True)
        local_t2p_l3005_9c00d9758b_41 = value_41
        value_43 = local_t2p_l3005_9c00d9758b_41
        value_44 = local_t2p_l3003_bab5fb34ad_32
        value_45 = local_t2p_l3004_fceeff3972_37
        value_46 = ""
        value_47 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_46,))
        value_48 = local_t2p_l2996_476de69057_3
        value_49 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_48, True)
        value_50 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTemplateText_160751____a35373537a(state, value_49, True)
        value_51 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_47, value_50, True)
        value_52 = " = "
        value_53 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_52,))
        value_54 = local_t2p_l3001_4271ffbde1_9
        value_55 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_54, True)
        value_56 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTemplateText_160751____a35373537a(state, value_55, True)
        value_57 = ";"
        value_58 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_57,))
        value_59 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_56, value_58, True)
        value_60 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_53, value_59, True)
        value_61 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_51, value_60, True)
        value_62 = _Cell(value_61)
        value_63 = _Vector([value_62], 1)
        local_t2p_l3006_1fb9c51a75_63 = _Cell(value_63)
        value_65 = local_t2p_l3006_1fb9c51a75_63
        value_66 = value_65
        value_67 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_43, value_44, value_45, value_66, True)
        value_68 = value_67
        value_69 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_69
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_33a52bcd21 = False
def fn____npm_cache_packages_e149b34141797f1bdf_33a52bcd21(state, local_t2p_l3119_29b6ccba9a_0, local_t2p_l3120_f328fcec97_1, local_t2p_l3121_ba47a88579_2, local_t2p_l3122_b8f189c34b_3, local_t2p_l3123_8779e9e419_4, local_t2p_l3124_e78ff10980_5, local_t2p_l3125_a94cffe735_6, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_33a52bcd21"
    if not _by_value:
        local_t2p_l3119_29b6ccba9a_0 = local_t2p_l3119_29b6ccba9a_0._value if not local_t2p_l3119_29b6ccba9a_0._state else local_t2p_l3119_29b6ccba9a_0.get()
        local_t2p_l3120_f328fcec97_1 = local_t2p_l3120_f328fcec97_1._value if not local_t2p_l3120_f328fcec97_1._state else local_t2p_l3120_f328fcec97_1.get()
        local_t2p_l3121_ba47a88579_2 = local_t2p_l3121_ba47a88579_2._value if not local_t2p_l3121_ba47a88579_2._state else local_t2p_l3121_ba47a88579_2.get()
        local_t2p_l3125_a94cffe735_6 = local_t2p_l3125_a94cffe735_6._value if not local_t2p_l3125_a94cffe735_6._state else local_t2p_l3125_a94cffe735_6.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_33a52bcd21, unit_51fda80c043a, unit_7b3fe7ddb961, unit_978244ecfe9e, unit_a28d0c353178, unit_ac2a4879f67a, unit_d79bc5f7d0bd
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_33a52bcd21:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_33a52bcd21 = True
    try:
        value_8 = local_t2p_l3125_a94cffe735_6
        local_t2p_l3126_7f01332f94_8 = value_8
        value_10 = local_t2p_l3126_7f01332f94_8
        value_11 = "write"
        value_12 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_11,))
        value_13 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_10, value_12, True)
        local_t2p_l3127_07d2b2bf3b_13 = value_13
        value_15 = local_t2p_l3126_7f01332f94_8
        value_16 = local_t2p_l3127_07d2b2bf3b_13
        value_17 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_15, value_16, True)
        local_t2p_l3128_288a314170_17 = value_17
        value_19 = local_t2p_l3128_288a314170_17
        value_20 = local_t2p_l3126_7f01332f94_8
        value_21 = local_t2p_l3127_07d2b2bf3b_13
        value_22 = ""
        value_23 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_22,))
        value_24 = local_t2p_l3119_29b6ccba9a_0
        value_25 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_24, True)
        value_26 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTemplateText_160751____a35373537a(state, value_25, True)
        value_27 = " = "
        value_28 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_27,))
        value_29 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_26, value_28, True)
        value_30 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_23, value_29, True)
        value_31 = local_t2p_l3121_ba47a88579_2
        value_32 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_31, True)
        value_33 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTemplateText_160751____a35373537a(state, value_32, True)
        value_34 = "("
        value_35 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_34,))
        value_36 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_33, value_35, True)
        value_37 = local_t2p_l3120_f328fcec97_1
        value_38 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_37, True)
        value_39 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTemplateText_160751____a35373537a(state, value_38, True)
        value_40 = "());"
        value_41 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_40,))
        value_42 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_39, value_41, True)
        value_43 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_36, value_42, True)
        value_44 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_30, value_43, True)
        value_45 = _Cell(value_44)
        value_46 = _Vector([value_45], 1)
        local_t2p_l3129_0def057774_46 = _Cell(value_46)
        value_48 = local_t2p_l3129_0def057774_46
        value_49 = value_48
        value_50 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_19, value_20, value_21, value_49, True)
        value_51 = value_50
        value_52 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_52
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_6961f7fb37 = False
def fn____npm_cache_packages_e149b34141797f1bdf_6961f7fb37(state, local_t2p_l3177_c1217855ad_0, local_t2p_l3178_41261fd596_1, local_t2p_l3179_b8e978b532_2, local_t2p_l3180_387094f3e4_3, local_t2p_l3181_7b1289f2a0_4, local_t2p_l3182_aa5aa39658_5, local_t2p_l3183_acf21de5dd_6, local_t2p_l3184_c8889b45c8_7, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_6961f7fb37"
    if not _by_value:
        local_t2p_l3177_c1217855ad_0 = local_t2p_l3177_c1217855ad_0._value if not local_t2p_l3177_c1217855ad_0._state else local_t2p_l3177_c1217855ad_0.get()
        local_t2p_l3178_41261fd596_1 = local_t2p_l3178_41261fd596_1._value if not local_t2p_l3178_41261fd596_1._state else local_t2p_l3178_41261fd596_1.get()
        local_t2p_l3179_b8e978b532_2 = local_t2p_l3179_b8e978b532_2._value if not local_t2p_l3179_b8e978b532_2._state else local_t2p_l3179_b8e978b532_2.get()
        local_t2p_l3180_387094f3e4_3 = local_t2p_l3180_387094f3e4_3._value if not local_t2p_l3180_387094f3e4_3._state else local_t2p_l3180_387094f3e4_3.get()
        local_t2p_l3181_7b1289f2a0_4 = local_t2p_l3181_7b1289f2a0_4._value if not local_t2p_l3181_7b1289f2a0_4._state else local_t2p_l3181_7b1289f2a0_4.get()
        local_t2p_l3182_aa5aa39658_5 = local_t2p_l3182_aa5aa39658_5._value if not local_t2p_l3182_aa5aa39658_5._state else local_t2p_l3182_aa5aa39658_5.get()
        local_t2p_l3184_c8889b45c8_7 = local_t2p_l3184_c8889b45c8_7._value if not local_t2p_l3184_c8889b45c8_7._state else local_t2p_l3184_c8889b45c8_7.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_6961f7fb37, unit_51fda80c043a, unit_d8c8de904049
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_6961f7fb37:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_npm_zod.units.v4.core.compile_d5b4072fe4.functions import part_7 as unit_d8c8de904049
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_6961f7fb37 = True
    try:
        value_9 = local_t2p_l3177_c1217855ad_0
        value_10 = local_t2p_l3178_41261fd596_1
        value_11 = local_t2p_l3179_b8e978b532_2
        value_12 = local_t2p_l3180_387094f3e4_3
        value_13 = local_t2p_l3184_c8889b45c8_7
        value_14 = _Cell(value_13)
        value_15 = local_t2p_l3181_7b1289f2a0_4
        value_16 = _Cell(value_15)
        value_17 = local_t2p_l3182_aa5aa39658_5
        value_18 = _Cell(value_17)
        value_19 = local_t2p_l3184_c8889b45c8_7
        value_20 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_19, 0.0, True)
        value_21 = unit_d8c8de904049.fn____npm_cache_packages_e149b34141797f1bdf_5377eddc2a(state, value_9, value_10, value_11, value_12, value_14, value_16, value_18, value_20, True)
        return value_21
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_b3535aa787 = False
def fn____npm_cache_packages_e149b34141797f1bdf_b3535aa787(state, local_t2p_l3232_9ee610461c_0, local_t2p_l3233_dadc03ec19_1, local_t2p_l3234_0d7bef37b3_2, local_t2p_l3235_8ad622198f_3, local_t2p_l3236_51ea311a8c_4, local_t2p_l3237_7843472b51_5, local_t2p_l3238_a976f5c348_6, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_b3535aa787"
    if not _by_value:
        local_t2p_l3232_9ee610461c_0 = local_t2p_l3232_9ee610461c_0._value if not local_t2p_l3232_9ee610461c_0._state else local_t2p_l3232_9ee610461c_0.get()
        local_t2p_l3233_dadc03ec19_1 = local_t2p_l3233_dadc03ec19_1._value if not local_t2p_l3233_dadc03ec19_1._state else local_t2p_l3233_dadc03ec19_1.get()
        local_t2p_l3234_0d7bef37b3_2 = local_t2p_l3234_0d7bef37b3_2._value if not local_t2p_l3234_0d7bef37b3_2._state else local_t2p_l3234_0d7bef37b3_2.get()
        local_t2p_l3235_8ad622198f_3 = local_t2p_l3235_8ad622198f_3._value if not local_t2p_l3235_8ad622198f_3._state else local_t2p_l3235_8ad622198f_3.get()
        local_t2p_l3236_51ea311a8c_4 = local_t2p_l3236_51ea311a8c_4._value if not local_t2p_l3236_51ea311a8c_4._state else local_t2p_l3236_51ea311a8c_4.get()
        local_t2p_l3238_a976f5c348_6 = local_t2p_l3238_a976f5c348_6._value if not local_t2p_l3238_a976f5c348_6._state else local_t2p_l3238_a976f5c348_6.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_b3535aa787, unit_51fda80c043a, unit_b0a1f694f5e0
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_b3535aa787:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_npm_zod.units.v4.core.compile_d5b4072fe4.functions import part_1 as unit_b0a1f694f5e0
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_b3535aa787 = True
    try:
        value_8 = local_t2p_l3232_9ee610461c_0
        value_9 = local_t2p_l3233_dadc03ec19_1
        value_10 = local_t2p_l3234_0d7bef37b3_2
        value_11 = local_t2p_l3238_a976f5c348_6
        value_12 = _Cell(value_11)
        value_13 = local_t2p_l3235_8ad622198f_3
        value_14 = _Cell(value_13)
        value_15 = local_t2p_l3236_51ea311a8c_4
        value_16 = _Cell(value_15)
        value_17 = local_t2p_l3238_a976f5c348_6
        value_18 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_17, 0.0, True)
        value_19 = unit_b0a1f694f5e0.fn____npm_cache_packages_e149b34141797f1bdf_57faf3c068(state, value_8, value_9, value_10, value_12, value_14, value_16, value_18, True)
        return value_19
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_38754bd3a2 = False
def fn____npm_cache_packages_e149b34141797f1bdf_38754bd3a2(state, local_t2p_l3346_feac028b09_0, local_t2p_l3347_982862c29c_1, local_t2p_l3348_9c6f42f660_2, local_t2p_l3349_21a39c7a33_3, local_t2p_l3350_cb4a3d49c2_4, local_t2p_l3351_37a63b0dd7_5, local_t2p_l3352_6ac09cb387_6, local_t2p_l3353_2216a74225_7, local_t2p_l3354_ea9d3c9293_8, local_t2p_l3355_5d9054c667_9, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_38754bd3a2"
    if not _by_value:
        local_t2p_l3346_feac028b09_0 = local_t2p_l3346_feac028b09_0._value if not local_t2p_l3346_feac028b09_0._state else local_t2p_l3346_feac028b09_0.get()
        local_t2p_l3347_982862c29c_1 = local_t2p_l3347_982862c29c_1._value if not local_t2p_l3347_982862c29c_1._state else local_t2p_l3347_982862c29c_1.get()
        local_t2p_l3348_9c6f42f660_2 = local_t2p_l3348_9c6f42f660_2._value if not local_t2p_l3348_9c6f42f660_2._state else local_t2p_l3348_9c6f42f660_2.get()
        local_t2p_l3349_21a39c7a33_3 = local_t2p_l3349_21a39c7a33_3._value if not local_t2p_l3349_21a39c7a33_3._state else local_t2p_l3349_21a39c7a33_3.get()
        local_t2p_l3350_cb4a3d49c2_4 = local_t2p_l3350_cb4a3d49c2_4._value if not local_t2p_l3350_cb4a3d49c2_4._state else local_t2p_l3350_cb4a3d49c2_4.get()
        local_t2p_l3351_37a63b0dd7_5 = local_t2p_l3351_37a63b0dd7_5._value if not local_t2p_l3351_37a63b0dd7_5._state else local_t2p_l3351_37a63b0dd7_5.get()
        local_t2p_l3352_6ac09cb387_6 = local_t2p_l3352_6ac09cb387_6._value if not local_t2p_l3352_6ac09cb387_6._state else local_t2p_l3352_6ac09cb387_6.get()
        local_t2p_l3353_2216a74225_7 = local_t2p_l3353_2216a74225_7._value if not local_t2p_l3353_2216a74225_7._state else local_t2p_l3353_2216a74225_7.get()
        local_t2p_l3355_5d9054c667_9 = local_t2p_l3355_5d9054c667_9._value if not local_t2p_l3355_5d9054c667_9._state else local_t2p_l3355_5d9054c667_9.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_38754bd3a2, unit_444b26dc5b65, unit_51fda80c043a
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_38754bd3a2:
        from pcc_npm_zod.units.v4.core.compile_d5b4072fe4.functions import part_b as unit_444b26dc5b65
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_38754bd3a2 = True
    try:
        value_11 = local_t2p_l3346_feac028b09_0
        value_12 = local_t2p_l3347_982862c29c_1
        value_13 = local_t2p_l3348_9c6f42f660_2
        value_14 = local_t2p_l3349_21a39c7a33_3
        value_15 = local_t2p_l3350_cb4a3d49c2_4
        value_16 = local_t2p_l3351_37a63b0dd7_5
        value_17 = local_t2p_l3355_5d9054c667_9
        value_18 = _Cell(value_17)
        value_19 = local_t2p_l3352_6ac09cb387_6
        value_20 = _Cell(value_19)
        value_21 = local_t2p_l3353_2216a74225_7
        value_22 = _Cell(value_21)
        value_23 = local_t2p_l3355_5d9054c667_9
        value_24 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_23, 0.0, True)
        value_25 = unit_444b26dc5b65.fn____npm_cache_packages_e149b34141797f1bdf_9058dfee3e(state, value_11, value_12, value_13, value_14, value_15, value_16, value_18, value_20, value_22, value_24, True)
        return value_25
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_aaf223dfa6 = False
def fn____npm_cache_packages_e149b34141797f1bdf_aaf223dfa6(state, local_t2p_l3366_581440afe5_0, local_t2p_l3367_be212fd8c5_1, local_t2p_l3368_dc984f49db_2, local_t2p_l3369_acfb73e2cc_3, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_aaf223dfa6"
    if not _by_value:
        local_t2p_l3366_581440afe5_0 = local_t2p_l3366_581440afe5_0._value if not local_t2p_l3366_581440afe5_0._state else local_t2p_l3366_581440afe5_0.get()
        local_t2p_l3367_be212fd8c5_1 = local_t2p_l3367_be212fd8c5_1._value if not local_t2p_l3367_be212fd8c5_1._state else local_t2p_l3367_be212fd8c5_1.get()
        local_t2p_l3369_acfb73e2cc_3 = local_t2p_l3369_acfb73e2cc_3._value if not local_t2p_l3369_acfb73e2cc_3._state else local_t2p_l3369_acfb73e2cc_3.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_aaf223dfa6, unit_51fda80c043a, unit_932fa0dc201b
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_aaf223dfa6:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_npm_zod.units.v4.core.compile_d5b4072fe4.functions import part_0 as unit_932fa0dc201b
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_aaf223dfa6 = True
    try:
        value_5 = local_t2p_l3369_acfb73e2cc_3
        value_6 = _Cell(value_5)
        value_7 = local_t2p_l3366_581440afe5_0
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l3367_be212fd8c5_1
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l3369_acfb73e2cc_3
        value_12 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_11, 0.0, True)
        value_13 = unit_932fa0dc201b.fn____npm_cache_packages_e149b34141797f1bdf_5c1bebf067(state, value_6, value_8, value_10, value_12, True)
        return value_13
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_21bc67c794 = False
def fn____npm_cache_packages_e149b34141797f1bdf_21bc67c794(state, local_t2p_l3398_792d8bd1de_0, local_t2p_l3399_1233cb1172_1, local_t2p_l3400_32e76cf25c_2, local_t2p_l3401_8f31919b13_3, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_21bc67c794"
    if not _by_value:
        local_t2p_l3398_792d8bd1de_0 = local_t2p_l3398_792d8bd1de_0._value if not local_t2p_l3398_792d8bd1de_0._state else local_t2p_l3398_792d8bd1de_0.get()
        local_t2p_l3399_1233cb1172_1 = local_t2p_l3399_1233cb1172_1._value if not local_t2p_l3399_1233cb1172_1._state else local_t2p_l3399_1233cb1172_1.get()
        local_t2p_l3401_8f31919b13_3 = local_t2p_l3401_8f31919b13_3._value if not local_t2p_l3401_8f31919b13_3._state else local_t2p_l3401_8f31919b13_3.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_21bc67c794, unit_20d5a04e0279, unit_51fda80c043a
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_21bc67c794:
        from pcc_npm_zod.units.v4.core.compile_d5b4072fe4.functions import part_e as unit_20d5a04e0279
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_21bc67c794 = True
    try:
        value_5 = local_t2p_l3399_1233cb1172_1
        value_6 = _Cell(value_5)
        value_7 = local_t2p_l3401_8f31919b13_3
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l3398_792d8bd1de_0
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l3401_8f31919b13_3
        value_12 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_11, 0.0, True)
        value_13 = local_t2p_l3401_8f31919b13_3
        value_14 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_13, 1.0, True)
        value_15 = local_t2p_l3401_8f31919b13_3
        value_16 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_15, 2.0, True)
        value_17 = unit_20d5a04e0279.fn____npm_cache_packages_e149b34141797f1bdf_98ca7d3933(state, value_6, value_8, value_10, value_12, value_14, value_16, True)
        return value_17
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_3c81a01e7d = False
def fn____npm_cache_packages_e149b34141797f1bdf_3c81a01e7d(state, local_t2p_l3441_0678027da0_0, local_t2p_l3442_1323d90cc9_1, local_t2p_l3443_b18d8a1614_2, local_t2p_l3444_f1d2d15340_3, local_t2p_l3445_fef477ac8b_4, local_t2p_l3446_624f51f0cd_5, local_t2p_l3447_fb377e4c0a_6, local_t2p_l3448_6dc95846fa_7, local_t2p_l3449_c758abe69d_8, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_3c81a01e7d"
    if not _by_value:
        local_t2p_l3441_0678027da0_0 = local_t2p_l3441_0678027da0_0._value if not local_t2p_l3441_0678027da0_0._state else local_t2p_l3441_0678027da0_0.get()
        local_t2p_l3442_1323d90cc9_1 = local_t2p_l3442_1323d90cc9_1._value if not local_t2p_l3442_1323d90cc9_1._state else local_t2p_l3442_1323d90cc9_1.get()
        local_t2p_l3443_b18d8a1614_2 = local_t2p_l3443_b18d8a1614_2._value if not local_t2p_l3443_b18d8a1614_2._state else local_t2p_l3443_b18d8a1614_2.get()
        local_t2p_l3444_f1d2d15340_3 = local_t2p_l3444_f1d2d15340_3._value if not local_t2p_l3444_f1d2d15340_3._state else local_t2p_l3444_f1d2d15340_3.get()
        local_t2p_l3445_fef477ac8b_4 = local_t2p_l3445_fef477ac8b_4._value if not local_t2p_l3445_fef477ac8b_4._state else local_t2p_l3445_fef477ac8b_4.get()
        local_t2p_l3449_c758abe69d_8 = local_t2p_l3449_c758abe69d_8._value if not local_t2p_l3449_c758abe69d_8._state else local_t2p_l3449_c758abe69d_8.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_3c81a01e7d, unit_51fda80c043a, unit_7b3fe7ddb961, unit_978244ecfe9e, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_c5fed1039dd5, unit_d79bc5f7d0bd
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_3c81a01e7d:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_3c81a01e7d = True
    try:
        value_10 = local_t2p_l3449_c758abe69d_8
        local_t2p_l3450_4d56c8ac06_10 = value_10
        value_12 = local_t2p_l3450_4d56c8ac06_10
        value_13 = "write"
        value_14 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_13,))
        value_15 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_12, value_14, True)
        local_t2p_l3451_d935fdf43f_15 = value_15
        value_17 = local_t2p_l3450_4d56c8ac06_10
        value_18 = local_t2p_l3451_d935fdf43f_15
        value_19 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_17, value_18, True)
        local_t2p_l3452_c8393e8ce0_19 = value_19
        value_21 = local_t2p_l3452_c8393e8ce0_19
        value_22 = local_t2p_l3450_4d56c8ac06_10
        value_23 = local_t2p_l3451_d935fdf43f_15
        value_24 = "if ("
        value_25 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_24,))
        value_26 = local_t2p_l3445_fef477ac8b_4
        value_27 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_26, True)
        value_28 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTemplateText_160751____a35373537a(state, value_27, True)
        value_29 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_25, value_28, True)
        value_30 = ".has("
        value_31 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_30,))
        value_32 = local_t2p_l3443_b18d8a1614_2
        value_33 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_32, True)
        value_34 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTemplateText_160751____a35373537a(state, value_33, True)
        value_35 = ")) continue;"
        value_36 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_35,))
        value_37 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_34, value_36, True)
        value_38 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_31, value_37, True)
        value_39 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_29, value_38, True)
        value_40 = _Cell(value_39)
        value_41 = _Vector([value_40], 1)
        local_t2p_l3453_36e3b45c01_41 = _Cell(value_41)
        value_43 = local_t2p_l3453_36e3b45c01_41
        value_44 = value_43
        value_45 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_21, value_22, value_23, value_44, True)
        value_46 = value_45
        value_47 = local_t2p_l3444_f1d2d15340_3
        value_48 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_47, True)
        value_49 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_48, "mode", True)
        value_50 = "loose"
        value_51 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_50,))
        value_52 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_49, value_51, True)
        value_53 = value_52
        value_54 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_53,))
        value_55 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_54, True)
        if value_55:
            value_56 = local_t2p_l3449_c758abe69d_8
            local_t2p_l3454_e1ee2b0f22_56 = value_56
            value_58 = local_t2p_l3454_e1ee2b0f22_56
            value_59 = "write"
            value_60 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_59,))
            value_61 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_58, value_60, True)
            local_t2p_l3455_4a2a5aa69a_61 = value_61
            value_63 = local_t2p_l3454_e1ee2b0f22_56
            value_64 = local_t2p_l3455_4a2a5aa69a_61
            value_65 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_63, value_64, True)
            local_t2p_l3456_e2f22c3609_65 = value_65
            value_67 = local_t2p_l3456_e2f22c3609_65
            value_68 = local_t2p_l3454_e1ee2b0f22_56
            value_69 = local_t2p_l3455_4a2a5aa69a_61
            value_70 = "if ("
            value_71 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_70,))
            value_72 = local_t2p_l3443_b18d8a1614_2
            value_73 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_72, True)
            value_74 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTemplateText_160751____a35373537a(state, value_73, True)
            value_75 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_71, value_74, True)
            value_76 = " !== \"__proto__\") "
            value_77 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_76,))
            value_78 = local_t2p_l3442_1323d90cc9_1
            value_79 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_78, True)
            value_80 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTemplateText_160751____a35373537a(state, value_79, True)
            value_81 = "["
            value_82 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_81,))
            value_83 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_80, value_82, True)
            value_84 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_77, value_83, True)
            value_85 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_75, value_84, True)
            value_86 = local_t2p_l3443_b18d8a1614_2
            value_87 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_86, True)
            value_88 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTemplateText_160751____a35373537a(state, value_87, True)
            value_89 = "] = "
            value_90 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_89,))
            value_91 = local_t2p_l3441_0678027da0_0
            value_92 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTemplateText_160751____a35373537a(state, value_91, True)
            value_93 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_90, value_92, True)
            value_94 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_88, value_93, True)
            value_95 = "["
            value_96 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_95,))
            value_97 = local_t2p_l3443_b18d8a1614_2
            value_98 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_97, True)
            value_99 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTemplateText_160751____a35373537a(state, value_98, True)
            value_100 = "];"
            value_101 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_100,))
            value_102 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_99, value_101, True)
            value_103 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_96, value_102, True)
            value_104 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_94, value_103, True)
            value_105 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_85, value_104, True)
            value_106 = _Cell(value_105)
            value_107 = _Vector([value_106], 1)
            local_t2p_l3457_b763ec8194_107 = _Cell(value_107)
            value_109 = local_t2p_l3457_b763ec8194_107
            value_110 = value_109
            value_111 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_67, value_68, value_69, value_110, True)
            value_112 = value_111
        else:
            value_113 = local_t2p_l3449_c758abe69d_8
            local_t2p_l3458_696b705923_113 = value_113
            value_115 = local_t2p_l3458_696b705923_113
            value_116 = "write"
            value_117 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_116,))
            value_118 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_115, value_117, True)
            local_t2p_l3459_74a0134125_118 = value_118
            value_120 = local_t2p_l3458_696b705923_113
            value_121 = local_t2p_l3459_74a0134125_118
            value_122 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_120, value_121, True)
            local_t2p_l3460_6f95e04e75_122 = value_122
            value_124 = local_t2p_l3460_6f95e04e75_122
            value_125 = local_t2p_l3458_696b705923_113
            value_126 = local_t2p_l3459_74a0134125_118
            value_127 = "return INVALID;"
            value_128 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_127,))
            value_129 = _Cell(value_128)
            value_130 = _Vector([value_129], 1)
            local_t2p_l3461_0318d228cb_130 = _Cell(value_130)
            value_132 = local_t2p_l3461_0318d228cb_130
            value_133 = value_132
            value_134 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_124, value_125, value_126, value_133, True)
            value_135 = value_134
        value_136 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_136
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_ad3e551d13 = False
def fn____npm_cache_packages_e149b34141797f1bdf_ad3e551d13(state, local_t2p_l3747_6cc147f393_0, local_t2p_l3748_2ca975e932_1, local_t2p_l3749_ddf729d1cf_2, local_t2p_l3750_ca245db5a2_3, local_t2p_l3751_d7472ef9a3_4, local_t2p_l3752_44b396f017_5, local_t2p_l3753_73125dc865_6, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_ad3e551d13"
    if not _by_value:
        local_t2p_l3747_6cc147f393_0 = local_t2p_l3747_6cc147f393_0._value if not local_t2p_l3747_6cc147f393_0._state else local_t2p_l3747_6cc147f393_0.get()
        local_t2p_l3748_2ca975e932_1 = local_t2p_l3748_2ca975e932_1._value if not local_t2p_l3748_2ca975e932_1._state else local_t2p_l3748_2ca975e932_1.get()
        local_t2p_l3749_ddf729d1cf_2 = local_t2p_l3749_ddf729d1cf_2._value if not local_t2p_l3749_ddf729d1cf_2._state else local_t2p_l3749_ddf729d1cf_2.get()
        local_t2p_l3750_ca245db5a2_3 = local_t2p_l3750_ca245db5a2_3._value if not local_t2p_l3750_ca245db5a2_3._state else local_t2p_l3750_ca245db5a2_3.get()
        local_t2p_l3751_d7472ef9a3_4 = local_t2p_l3751_d7472ef9a3_4._value if not local_t2p_l3751_d7472ef9a3_4._state else local_t2p_l3751_d7472ef9a3_4.get()
        local_t2p_l3753_73125dc865_6 = local_t2p_l3753_73125dc865_6._value if not local_t2p_l3753_73125dc865_6._state else local_t2p_l3753_73125dc865_6.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_ad3e551d13, unit_51fda80c043a, unit_e96060603661
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_ad3e551d13:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_npm_zod.units.v4.core.compile_d5b4072fe4.functions import part_8 as unit_e96060603661
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_ad3e551d13 = True
    try:
        value_8 = local_t2p_l3747_6cc147f393_0
        value_9 = local_t2p_l3748_2ca975e932_1
        value_10 = local_t2p_l3749_ddf729d1cf_2
        value_11 = local_t2p_l3753_73125dc865_6
        value_12 = _Cell(value_11)
        value_13 = local_t2p_l3750_ca245db5a2_3
        value_14 = _Cell(value_13)
        value_15 = local_t2p_l3751_d7472ef9a3_4
        value_16 = _Cell(value_15)
        value_17 = local_t2p_l3753_73125dc865_6
        value_18 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_17, 0.0, True)
        value_19 = unit_e96060603661.fn____npm_cache_packages_e149b34141797f1bdf_d34907054b(state, value_8, value_9, value_10, value_12, value_14, value_16, value_18, True)
        return value_19
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_0bbaf9479f = False
def fn____npm_cache_packages_e149b34141797f1bdf_0bbaf9479f(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_0bbaf9479f"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_0bbaf9479f, unit_2fd2b32da27f
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_0bbaf9479f:
        from pcc_npm_zod.units.v4.core import compile_d5b4072fe4 as unit_2fd2b32da27f
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_0bbaf9479f = True
    _leaf_result = None
    value_1 = state.global____npm_cache_packages_e149b34141797f1bdf_d13e0cabbb
    value_1 = value_1._value if not value_1._state else value_1.get()
    _leaf_result = value_1
    return _leaf_result
