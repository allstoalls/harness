# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_npm_zod._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _leave, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_npm_zod import _values as _storage
_linked_fn____npm_cache_packages_e149b34141797f1bdf_76777c745c = False
def fn____npm_cache_packages_e149b34141797f1bdf_76777c745c(state, local_t2p_l1_135d58562b_0, local_t2p_l2_2f5406a576_1, local_t2p_l3_4724bf89c3_2, local_t2p_l4_683efe3e44_3, local_t2p_l5_b0cb50bf84_4, local_t2p_l6_67104717c4_5, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_76777c745c"
    if not _by_value:
        local_t2p_l4_683efe3e44_3 = local_t2p_l4_683efe3e44_3._value if not local_t2p_l4_683efe3e44_3._state else local_t2p_l4_683efe3e44_3.get()
        local_t2p_l5_b0cb50bf84_4 = local_t2p_l5_b0cb50bf84_4._value if not local_t2p_l5_b0cb50bf84_4._state else local_t2p_l5_b0cb50bf84_4.get()
        local_t2p_l6_67104717c4_5 = local_t2p_l6_67104717c4_5._value if not local_t2p_l6_67104717c4_5._state else local_t2p_l6_67104717c4_5.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_76777c745c, unit_27fa1200fdb8, unit_51fda80c043a, unit_5f1acd6a945c, unit_7b3fe7ddb961, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_d79bc5f7d0bd, unit_eb829ee37b31
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_76777c745c:
        from pcc_npm_zod.units.v4.core import util_ddfb7f8cc2 as unit_27fa1200fdb8
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_76777c745c = True
    try:
        value_7 = local_t2p_l4_683efe3e44_3
        value_8 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_7, "issues", True)
        value_9 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_8, "length", True)
        value_10 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_9, True)
        if value_10:
            value_11 = local_t2p_l5_b0cb50bf84_4
            value_12 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_11, "issues", True)
            local_t2p_l7_cf2c831fd4_12 = value_12
            value_14 = local_t2p_l7_cf2c831fd4_12
            value_15 = "push"
            value_16 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_15,))
            value_17 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_14, value_16, True)
            local_t2p_l8_73d7c64049_17 = value_17
            value_19 = local_t2p_l7_cf2c831fd4_12
            value_20 = local_t2p_l8_73d7c64049_17
            value_21 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_19, value_20, True)
            local_t2p_l9_48b1474cb7_21 = value_21
            value_23 = local_t2p_l9_48b1474cb7_21
            value_24 = local_t2p_l7_cf2c831fd4_12
            value_25 = local_t2p_l8_73d7c64049_17
            value_26 = _Vector([], 0)
            local_t2p_l10_bfb1783f2d_26 = _Cell(value_26)
            value_28 = local_t2p_l10_bfb1783f2d_26
            value_29 = state.global____npm_cache_packages_e149b34141797f1bdf_c2a4b062bd
            value_29 = value_29._value if not value_29._state else value_29.get()
            value_30 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleGetName_7e1a8f3bbb(state, value_29, True)
            local_t2p_l11_3de17e38ad_30 = value_30
            value_32 = local_t2p_l11_3de17e38ad_30
            value_33 = "prefixIssues"
            value_34 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_33,))
            value_35 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_32, value_34, True)
            local_t2p_l12_ce5cecb714_35 = value_35
            value_37 = local_t2p_l11_3de17e38ad_30
            value_38 = local_t2p_l12_ce5cecb714_35
            value_39 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_37, value_38, True)
            local_t2p_l13_7c5e0b83ce_39 = value_39
            value_41 = local_t2p_l13_7c5e0b83ce_39
            value_42 = local_t2p_l11_3de17e38ad_30
            value_43 = local_t2p_l12_ce5cecb714_35
            value_44 = local_t2p_l6_67104717c4_5
            value_45 = _Cell(value_44)
            value_46 = local_t2p_l4_683efe3e44_3
            value_47 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_46, "issues", True)
            value_48 = _Cell(value_47)
            value_49 = _Vector([value_45, value_48], 2)
            local_t2p_l14_1e0578a88a_49 = _Cell(value_49)
            value_51 = local_t2p_l14_1e0578a88a_49
            value_52 = value_51
            value_53 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_41, value_42, value_43, value_52, True)
            value_54 = value_53
            value_55 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsSpreadInto_290131____204991c9a2(state, value_28, value_54, True)
            value_56 = local_t2p_l10_bfb1783f2d_26
            value_57 = value_56
            value_58 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_23, value_24, value_25, value_57, True)
            value_59 = value_58
        else:
            pass
        value_60 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_60
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_80e7e0855e = False
def fn____npm_cache_packages_e149b34141797f1bdf_80e7e0855e(state, local_t2p_l149_a3697c3e83_0, local_t2p_l150_e87f8ce08f_1, local_t2p_l151_9fc4f6207a_2, local_t2p_l152_3241db987f_3, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_80e7e0855e"
    if not _by_value:
        local_t2p_l152_3241db987f_3 = local_t2p_l152_3241db987f_3._value if not local_t2p_l152_3241db987f_3._state else local_t2p_l152_3241db987f_3.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_80e7e0855e, unit_27fa1200fdb8, unit_51fda80c043a, unit_5f1acd6a945c, unit_7b3fe7ddb961, unit_9cf40e83cb9a, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_c5fed1039dd5, unit_d79bc5f7d0bd, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_80e7e0855e:
        from pcc_npm_zod.units.v4.core import util_ddfb7f8cc2 as unit_27fa1200fdb8
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_80e7e0855e = True
    try:
        value_5 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "val", False, True)
        local_t2p_l153_32630c5be0_5 = value_5
        value_7 = local_t2p_l153_32630c5be0_5
        value_8 = local_t2p_l152_3241db987f_3
        value_9 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_8, "value", True)
        value_10 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_7, value_9, True)
        value_11 = state.global____npm_cache_packages_e149b34141797f1bdf_c2a4b062bd
        value_11 = value_11._value if not value_11._state else value_11.get()
        value_12 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleGetName_7e1a8f3bbb(state, value_11, True)
        local_t2p_l154_d6377fcd0c_12 = value_12
        value_14 = local_t2p_l154_d6377fcd0c_12
        value_15 = "nullish"
        value_16 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_15,))
        value_17 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_14, value_16, True)
        local_t2p_l155_a896252f35_17 = value_17
        value_19 = local_t2p_l154_d6377fcd0c_12
        value_20 = local_t2p_l155_a896252f35_17
        value_21 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_19, value_20, True)
        local_t2p_l156_cfe87aebb9_21 = value_21
        value_23 = local_t2p_l156_cfe87aebb9_21
        value_24 = local_t2p_l154_d6377fcd0c_12
        value_25 = local_t2p_l155_a896252f35_17
        value_26 = local_t2p_l153_32630c5be0_5
        value_27 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_26, True)
        value_28 = _Cell(value_27)
        value_29 = _Vector([value_28], 1)
        local_t2p_l157_50fb04dc1b_29 = _Cell(value_29)
        value_31 = local_t2p_l157_50fb04dc1b_29
        value_32 = value_31
        value_33 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_23, value_24, value_25, value_32, True)
        value_34 = value_33
        value_35 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_34, True)
        value_36 = not (value_35)
        value_37 = value_36
        value_38 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_37,))
        local_t2p_l158_d72a5b5a82_38 = value_38
        value_40 = local_t2p_l158_d72a5b5a82_38
        value_41 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_40, True)
        if value_41:
            value_43 = local_t2p_l153_32630c5be0_5
            value_44 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_43, True)
            value_45 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_44, "length", True)
            value_46 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "undefined", True, True)
            value_47 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_45, value_46, True)
            value_48 = not (value_47)
            value_49 = value_48
            value_50 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_49,))
            value_42 = value_50
        else:
            value_51 = local_t2p_l158_d72a5b5a82_38
            value_42 = value_51
        value_52 = value_42
        return value_52
        value_53 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_53
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_925cdd2780 = False
def fn____npm_cache_packages_e149b34141797f1bdf_925cdd2780(state, local_t2p_l187_a8ac76b31e_0, local_t2p_l188_42f5e9db0d_1, local_t2p_l189_8a5c294126_2, local_t2p_l190_f685e4f0ec_3, local_t2p_l191_cb775d94fb_4, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_925cdd2780"
    if not _by_value:
        local_t2p_l190_f685e4f0ec_3 = local_t2p_l190_f685e4f0ec_3._value if not local_t2p_l190_f685e4f0ec_3._state else local_t2p_l190_f685e4f0ec_3.get()
        local_t2p_l191_cb775d94fb_4 = local_t2p_l191_cb775d94fb_4._value if not local_t2p_l191_cb775d94fb_4._state else local_t2p_l191_cb775d94fb_4.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_925cdd2780, unit_24be71d3a32a, unit_3d0c4d3b503e, unit_4d89f1d7a209, unit_51fda80c043a, unit_7b3fe7ddb961, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_cf0af30de88f, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_925cdd2780:
        from pcc_npm_zod.units.v4.core.checks_200a5b4b9e.functions import part_c as unit_24be71d3a32a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_npm_zod.units.v4.core import checks_200a5b4b9e as unit_cf0af30de88f
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_925cdd2780 = True
    try:
        value_6 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "origin", False, True)
        local_t2p_l192_b4c235048b_6 = value_6
        value_8 = state.global____npm_cache_packages_e149b34141797f1bdf_60155db9a6
        value_8 = value_8._value if not value_8._state else value_8.get()
        value_9 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_8, "$ZodCheck", True)
        local_t2p_l193_447a231ebb_9 = value_9
        value_11 = local_t2p_l193_447a231ebb_9
        value_12 = "init"
        value_13 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_12,))
        value_14 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_11, value_13, True)
        local_t2p_l194_cfeac37c04_14 = value_14
        value_16 = local_t2p_l193_447a231ebb_9
        value_17 = local_t2p_l194_cfeac37c04_14
        value_18 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_16, value_17, True)
        local_t2p_l195_c327a541d6_18 = value_18
        value_20 = local_t2p_l195_c327a541d6_18
        value_21 = local_t2p_l193_447a231ebb_9
        value_22 = local_t2p_l194_cfeac37c04_14
        value_23 = local_t2p_l190_f685e4f0ec_3
        value_24 = _Cell(value_23)
        value_25 = local_t2p_l191_cb775d94fb_4
        value_26 = _Cell(value_25)
        value_27 = _Vector([value_24, value_26], 2)
        local_t2p_l196_c7afb23433_27 = _Cell(value_27)
        value_29 = local_t2p_l196_c7afb23433_27
        value_30 = value_29
        value_31 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_20, value_21, value_22, value_30, True)
        value_32 = value_31
        value_33 = local_t2p_l192_b4c235048b_6
        value_34 = state.global____npm_cache_packages_e149b34141797f1bdf_bef6bccabc
        value_34 = value_34._value if not value_34._state else value_34.get()
        value_35 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_34, "numericOriginMap", True)
        value_36 = local_t2p_l191_cb775d94fb_4
        value_37 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_36, "value", True)
        value_38 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsTypeof_133334____fcc7812e26(state, value_37, True)
        value_39 = value_38
        value_40 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_39,))
        value_41 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsGetKey_358758____d3e7ff3efc(state, value_35, value_40, True)
        value_42 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_33, value_41, True)
        value_43 = local_t2p_l190_f685e4f0ec_3
        value_44 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_43, "_zod", True)
        local_t2p_l197_205f8a75d2_44 = value_44
        value_46 = "check"
        value_47 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_46,))
        local_t2p_l198_da5bf2b888_47 = value_47
        value_49 = local_t2p_l190_f685e4f0ec_3
        value_50 = _Cell(value_49)
        value_51 = local_t2p_l191_cb775d94fb_4
        value_52 = _Cell(value_51)
        value_53 = local_t2p_l192_b4c235048b_6
        value_54 = _Cell(value_53)
        def value_55(capture0, capture1, capture2):
            def invoke(argument3, argument4, argument5, argument6):
                return unit_24be71d3a32a.fn____npm_cache_packages_e149b34141797f1bdf_733b877dd7(state, capture0, capture1, capture2, _Cell(argument3), _Cell(argument4), _Cell(argument5), _Cell(argument6))
            def clone():
                value_56 = capture0._value if not capture0._state else capture0.get()
                value_57 = _storage._copy_e18b50ad06c684(value_56, True)
                value_58 = _Cell(value_57)
                value_59 = capture1._value if not capture1._state else capture1.get()
                value_60 = _storage._copy_e18b50ad06c684(value_59, True)
                value_61 = _Cell(value_60)
                value_62 = capture2._value if not capture2._state else capture2.get()
                value_63 = _Cell(value_62)
                return value_55(value_58, value_61, value_63)
            return _Function(unit_24be71d3a32a.fn____npm_cache_packages_e149b34141797f1bdf_733b877dd7, invoke, clone, state._function_code(unit_24be71d3a32a.fn____npm_cache_packages_e149b34141797f1bdf_733b877dd7), (state, capture0, capture1, capture2,))
        value_64 = value_55(value_50, value_52, value_54)
        value_65 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, "", 1.0, "(payload) => {\n        if (def.inclusive ? payload.value <= def.value : payload.value < def.value) {\n            return;\n        }\n        payload.issues.push({\n            origin: numericOriginMap[typeof payload.value] ?? origin,\n            code: \"too_big\",\n            maximum: typeof def.value === \"object\" ? def.value.getTime() : def.value,\n            input: payload.value,\n            inclusive: def.inclusive,\n            inst,\n            continue: !def.abort,\n        });\n    }", False, True, value_64, True)
        local_t2p_l199_7c77063e68_65 = value_65
        value_67 = local_t2p_l197_205f8a75d2_44
        value_68 = local_t2p_l198_da5bf2b888_47
        value_69 = local_t2p_l199_7c77063e68_65
        value_70 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSetKeyMode_354490____2404afdcf5(state, value_67, value_68, value_69, True, True)
        value_71 = local_t2p_l199_7c77063e68_65
        value_72 = value_71
        value_73 = value_72
        value_74 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_74
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_1f2a8b6f3e = False
def fn____npm_cache_packages_e149b34141797f1bdf_1f2a8b6f3e(state, local_t2p_l204_5d2babe075_0, local_t2p_l205_1523613f66_1, local_t2p_l206_5d7f623191_2, local_t2p_l207_f203ca8f52_3, local_t2p_l208_22c452a454_4, local_t2p_l209_724b6680cc_5, local_t2p_l210_0f00f135c2_6, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_1f2a8b6f3e"
    if not _by_value:
        local_t2p_l204_5d2babe075_0 = local_t2p_l204_5d2babe075_0._value if not local_t2p_l204_5d2babe075_0._state else local_t2p_l204_5d2babe075_0.get()
        local_t2p_l205_1523613f66_1 = local_t2p_l205_1523613f66_1._value if not local_t2p_l205_1523613f66_1._state else local_t2p_l205_1523613f66_1.get()
        local_t2p_l206_5d7f623191_2 = local_t2p_l206_5d7f623191_2._value if not local_t2p_l206_5d7f623191_2._state else local_t2p_l206_5d7f623191_2.get()
        local_t2p_l210_0f00f135c2_6 = local_t2p_l210_0f00f135c2_6._value if not local_t2p_l210_0f00f135c2_6._state else local_t2p_l210_0f00f135c2_6.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_1f2a8b6f3e, unit_232313f05355, unit_3d0c4d3b503e, unit_51fda80c043a, unit_7b3fe7ddb961, unit_8bbb157562b1, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_c5fed1039dd5, unit_cf0af30de88f, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_1f2a8b6f3e:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_npm_zod.units.v4.core import checks_200a5b4b9e as unit_cf0af30de88f
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_1f2a8b6f3e = True
    try:
        value_8 = local_t2p_l205_1523613f66_1
        value_9 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_8, "inclusive", True)
        value_10 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_9, True)
        if value_10:
            value_12 = local_t2p_l210_0f00f135c2_6
            value_13 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_12, "value", True)
            value_14 = local_t2p_l205_1523613f66_1
            value_15 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_14, "value", True)
            value_16 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsRelational_371362____bcab9ade95(state, value_13, value_15, "Ge", True)
            value_17 = value_16
            value_18 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_17,))
            value_11 = value_18
        else:
            value_19 = local_t2p_l210_0f00f135c2_6
            value_20 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_19, "value", True)
            value_21 = local_t2p_l205_1523613f66_1
            value_22 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_21, "value", True)
            value_23 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsRelational_371362____bcab9ade95(state, value_20, value_22, "Gt", True)
            value_24 = value_23
            value_25 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_24,))
            value_11 = value_25
        value_26 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_11, True)
        if value_26:
            value_27 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
            return value_27
        else:
            pass
        value_28 = local_t2p_l210_0f00f135c2_6
        value_29 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_28, "issues", True)
        local_t2p_l211_804722c2e7_29 = value_29
        value_31 = local_t2p_l211_804722c2e7_29
        value_32 = "push"
        value_33 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_32,))
        value_34 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_31, value_33, True)
        local_t2p_l212_c44a312e45_34 = value_34
        value_36 = local_t2p_l211_804722c2e7_29
        value_37 = local_t2p_l212_c44a312e45_34
        value_38 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_36, value_37, True)
        local_t2p_l213_82c75efeee_38 = value_38
        value_40 = local_t2p_l213_82c75efeee_38
        value_41 = local_t2p_l211_804722c2e7_29
        value_42 = local_t2p_l212_c44a312e45_34
        value_43 = unit_232313f05355.fn_t2p_rt_core_ts_jsObjectNew_21134____b62172c965(state)
        local_t2p_l214_0cab2ba1c0_43 = value_43
        value_45 = local_t2p_l214_0cab2ba1c0_43
        value_46 = state.global____npm_cache_packages_e149b34141797f1bdf_bef6bccabc
        value_46 = value_46._value if not value_46._state else value_46.get()
        value_47 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_46, "numericOriginMap", True)
        value_48 = local_t2p_l210_0f00f135c2_6
        value_49 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_48, "value", True)
        value_50 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsTypeof_133334____fcc7812e26(state, value_49, True)
        value_51 = value_50
        value_52 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_51,))
        value_53 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsGetKey_358758____d3e7ff3efc(state, value_47, value_52, True)
        local_t2p_l215_d22d0faa12_53 = value_53
        value_55 = local_t2p_l215_d22d0faa12_53
        value_56 = value_55.tag
        value_57 = value_56 == 0
        value_58 = value_57
        if not value_57:
            value_59 = local_t2p_l215_d22d0faa12_53
            value_60 = value_59.tag
            value_61 = value_60 == 1
            value_58 = value_61
        if value_58:
            value_63 = local_t2p_l206_5d7f623191_2
            value_64 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_63, True)
            value_62 = value_64
        else:
            value_65 = local_t2p_l215_d22d0faa12_53
            value_62 = value_65
        value_66 = value_62
        value_67 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_45, "origin", value_66, True)
        value_68 = local_t2p_l214_0cab2ba1c0_43
        value_69 = "too_small"
        value_70 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_69,))
        value_71 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_68, "code", value_70, True)
        value_72 = local_t2p_l214_0cab2ba1c0_43
        value_73 = local_t2p_l205_1523613f66_1
        value_74 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_73, "value", True)
        value_75 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsTypeof_133334____fcc7812e26(state, value_74, True)
        value_76 = value_75
        value_77 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_76,))
        value_78 = "object"
        value_79 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_78,))
        value_80 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_77, value_79, True)
        value_81 = value_80
        value_82 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_81,))
        value_83 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_82, True)
        if value_83:
            value_85 = local_t2p_l205_1523613f66_1
            value_86 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_85, "value", True)
            local_t2p_l216_8c17a7d239_86 = value_86
            value_88 = local_t2p_l216_8c17a7d239_86
            value_89 = "getTime"
            value_90 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_89,))
            value_91 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_88, value_90, True)
            local_t2p_l217_b4ca42f6f8_91 = value_91
            value_93 = local_t2p_l216_8c17a7d239_86
            value_94 = local_t2p_l217_b4ca42f6f8_91
            value_95 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_93, value_94, True)
            local_t2p_l218_d0778f7314_95 = value_95
            value_97 = local_t2p_l218_d0778f7314_95
            value_98 = local_t2p_l216_8c17a7d239_86
            value_99 = local_t2p_l217_b4ca42f6f8_91
            value_100 = _Vector([], 0)
            local_t2p_l219_02df5149c4_100 = _Cell(value_100)
            value_102 = local_t2p_l219_02df5149c4_100
            value_103 = value_102
            value_104 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_97, value_98, value_99, value_103, True)
            value_105 = value_104
            value_84 = value_105
        else:
            value_106 = local_t2p_l205_1523613f66_1
            value_107 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_106, "value", True)
            value_84 = value_107
        value_108 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_72, "minimum", value_84, True)
        value_109 = local_t2p_l214_0cab2ba1c0_43
        value_110 = local_t2p_l210_0f00f135c2_6
        value_111 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_110, "value", True)
        value_112 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_109, "input", value_111, True)
        value_113 = local_t2p_l214_0cab2ba1c0_43
        value_114 = local_t2p_l205_1523613f66_1
        value_115 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_114, "inclusive", True)
        value_116 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_113, "inclusive", value_115, True)
        value_117 = local_t2p_l214_0cab2ba1c0_43
        value_118 = local_t2p_l204_5d2babe075_0
        value_119 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_117, "inst", value_118, True)
        value_120 = local_t2p_l214_0cab2ba1c0_43
        value_121 = local_t2p_l205_1523613f66_1
        value_122 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_121, "abort", True)
        value_123 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_122, True)
        value_124 = not (value_123)
        value_125 = value_124
        value_126 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_125,))
        value_127 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_120, "continue", value_126, True)
        value_128 = local_t2p_l214_0cab2ba1c0_43
        value_129 = value_128
        value_130 = _Cell(value_129)
        value_131 = _Vector([value_130], 1)
        local_t2p_l220_e44eb8cb0e_131 = _Cell(value_131)
        value_133 = local_t2p_l220_e44eb8cb0e_131
        value_134 = value_133
        value_135 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_40, value_41, value_42, value_134, True)
        value_136 = value_135
        value_137 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_137
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_47a9b38487 = False
def fn____npm_cache_packages_e149b34141797f1bdf_47a9b38487(state, local_t2p_l271_bf8de92c10_0, local_t2p_l272_de3e04135b_1, local_t2p_l273_599ca134c8_2, local_t2p_l274_814c01004e_3, local_t2p_l275_13f950b6f8_4, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_47a9b38487"
    if not _by_value:
        local_t2p_l274_814c01004e_3 = local_t2p_l274_814c01004e_3._value if not local_t2p_l274_814c01004e_3._state else local_t2p_l274_814c01004e_3.get()
        local_t2p_l275_13f950b6f8_4 = local_t2p_l275_13f950b6f8_4._value if not local_t2p_l275_13f950b6f8_4._state else local_t2p_l275_13f950b6f8_4.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_47a9b38487, unit_001fbc40a058, unit_4d89f1d7a209, unit_51fda80c043a, unit_7b3fe7ddb961, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_cf0af30de88f, unit_d79bc5f7d0bd, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_47a9b38487:
        from pcc_npm_zod.units.v4.core.checks_200a5b4b9e.functions import part_1 as unit_001fbc40a058
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_npm_zod.units.v4.core import checks_200a5b4b9e as unit_cf0af30de88f
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_47a9b38487 = True
    try:
        value_6 = state.global____npm_cache_packages_e149b34141797f1bdf_60155db9a6
        value_6 = value_6._value if not value_6._state else value_6.get()
        value_7 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_6, "$ZodCheck", True)
        local_t2p_l276_55f02fefb6_7 = value_7
        value_9 = local_t2p_l276_55f02fefb6_7
        value_10 = "init"
        value_11 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_10,))
        value_12 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_9, value_11, True)
        local_t2p_l277_0aa4415d08_12 = value_12
        value_14 = local_t2p_l276_55f02fefb6_7
        value_15 = local_t2p_l277_0aa4415d08_12
        value_16 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_14, value_15, True)
        local_t2p_l278_ed361bf816_16 = value_16
        value_18 = local_t2p_l278_ed361bf816_16
        value_19 = local_t2p_l276_55f02fefb6_7
        value_20 = local_t2p_l277_0aa4415d08_12
        value_21 = local_t2p_l274_814c01004e_3
        value_22 = _Cell(value_21)
        value_23 = local_t2p_l275_13f950b6f8_4
        value_24 = _Cell(value_23)
        value_25 = _Vector([value_22, value_24], 2)
        local_t2p_l279_6d31a1df08_25 = _Cell(value_25)
        value_27 = local_t2p_l279_6d31a1df08_25
        value_28 = value_27
        value_29 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_18, value_19, value_20, value_28, True)
        value_30 = value_29
        value_31 = local_t2p_l274_814c01004e_3
        value_32 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_31, "_zod", True)
        local_t2p_l280_ccb2842d97_32 = value_32
        value_34 = "check"
        value_35 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_34,))
        local_t2p_l281_864fd093f5_35 = value_35
        value_37 = local_t2p_l274_814c01004e_3
        value_38 = _Cell(value_37)
        value_39 = local_t2p_l275_13f950b6f8_4
        value_40 = _Cell(value_39)
        def value_41(capture0, capture1):
            def invoke(argument2, argument3, argument4, argument5):
                return unit_001fbc40a058.fn____npm_cache_packages_e149b34141797f1bdf_3289f12f35(state, capture0, capture1, _Cell(argument2), _Cell(argument3), _Cell(argument4), _Cell(argument5))
            def clone():
                value_42 = capture0._value if not capture0._state else capture0.get()
                value_43 = _storage._copy_e18b50ad06c684(value_42, True)
                value_44 = _Cell(value_43)
                value_45 = capture1._value if not capture1._state else capture1.get()
                value_46 = _storage._copy_e18b50ad06c684(value_45, True)
                value_47 = _Cell(value_46)
                return value_41(value_44, value_47)
            return _Function(unit_001fbc40a058.fn____npm_cache_packages_e149b34141797f1bdf_3289f12f35, invoke, clone, state._function_code(unit_001fbc40a058.fn____npm_cache_packages_e149b34141797f1bdf_3289f12f35), (state, capture0, capture1,))
        value_48 = value_41(value_38, value_40)
        value_49 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, "", 1.0, "(payload) => {\n        if (typeof payload.value !== typeof def.value)\n            throw new Error(\"Cannot mix number and bigint in multiple_of check.\");\n        const isMultiple = typeof payload.value === \"bigint\"\n            ? // `value % 0n` throws, and nothing is a multiple of zero — the number branch already fails this way via NaN\n                def.value !== BigInt(0) && payload.value % def.value === BigInt(0)\n            : util.floatSafeRemainder(payload.value, def.value) === 0;\n        if (isMultiple)\n            return;\n        payload.issues.push({\n            origin: typeof payload.value,\n            code: \"not_multiple_of\",\n            divisor: def.value,\n            input: payload.value,\n            inst,\n            continue: !def.abort,\n        });\n    }", False, True, value_48, True)
        local_t2p_l282_eccd916f33_49 = value_49
        value_51 = local_t2p_l280_ccb2842d97_32
        value_52 = local_t2p_l281_864fd093f5_35
        value_53 = local_t2p_l282_eccd916f33_49
        value_54 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSetKeyMode_354490____2404afdcf5(state, value_51, value_52, value_53, True, True)
        value_55 = local_t2p_l282_eccd916f33_49
        value_56 = value_55
        value_57 = value_56
        value_58 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_58
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_8d6ba78673 = False
def fn____npm_cache_packages_e149b34141797f1bdf_8d6ba78673(state, local_t2p_l283_a60f7df81f_0, local_t2p_l284_dfa7d30a39_1, local_t2p_l285_2425caa580_2, local_t2p_l286_8dc26dbca8_3, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_8d6ba78673"
    if not _by_value:
        local_t2p_l283_a60f7df81f_0 = local_t2p_l283_a60f7df81f_0._value if not local_t2p_l283_a60f7df81f_0._state else local_t2p_l283_a60f7df81f_0.get()
        local_t2p_l284_dfa7d30a39_1 = local_t2p_l284_dfa7d30a39_1._value if not local_t2p_l284_dfa7d30a39_1._state else local_t2p_l284_dfa7d30a39_1.get()
        local_t2p_l286_8dc26dbca8_3 = local_t2p_l286_8dc26dbca8_3._value if not local_t2p_l286_8dc26dbca8_3._state else local_t2p_l286_8dc26dbca8_3.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_8d6ba78673, unit_51fda80c043a
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_8d6ba78673:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_8d6ba78673 = True
    try:
        value_5 = local_t2p_l286_8dc26dbca8_3
        value_6 = _Cell(value_5)
        value_7 = local_t2p_l283_a60f7df81f_0
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l284_dfa7d30a39_1
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l286_8dc26dbca8_3
        value_12 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_11, 0.0, True)
        value_13 = local_t2p_l286_8dc26dbca8_3
        value_14 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_13, 1.0, True)
        value_15 = fn____npm_cache_packages_e149b34141797f1bdf_47a9b38487(state, value_6, value_8, value_10, value_12, value_14, True)
        return value_15
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_331c5c3acf = False
def fn____npm_cache_packages_e149b34141797f1bdf_331c5c3acf(state, local_t2p_l433_9754cc4ce1_0, local_t2p_l434_82ee72bd7a_1, local_t2p_l435_db9aa165d2_2, local_t2p_l436_f9299e6a57_3, local_t2p_l437_889804e607_4, local_t2p_l438_aa2616c465_5, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_331c5c3acf"
    if not _by_value:
        local_t2p_l433_9754cc4ce1_0 = local_t2p_l433_9754cc4ce1_0._value if not local_t2p_l433_9754cc4ce1_0._state else local_t2p_l433_9754cc4ce1_0.get()
        local_t2p_l434_82ee72bd7a_1 = local_t2p_l434_82ee72bd7a_1._value if not local_t2p_l434_82ee72bd7a_1._state else local_t2p_l434_82ee72bd7a_1.get()
        local_t2p_l438_aa2616c465_5 = local_t2p_l438_aa2616c465_5._value if not local_t2p_l438_aa2616c465_5._state else local_t2p_l438_aa2616c465_5.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_331c5c3acf, unit_232313f05355, unit_27fa1200fdb8, unit_51fda80c043a, unit_5f1acd6a945c, unit_7b3fe7ddb961, unit_8bbb157562b1, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_d79bc5f7d0bd, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_331c5c3acf:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_npm_zod.units.v4.core import util_ddfb7f8cc2 as unit_27fa1200fdb8
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_331c5c3acf = True
    try:
        value_7 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "input", False, True)
        local_t2p_l439_3c123da189_7 = value_7
        value_9 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "size", False, True)
        local_t2p_l440_8d797c0d3a_9 = value_9
        value_11 = local_t2p_l439_3c123da189_7
        value_12 = local_t2p_l438_aa2616c465_5
        value_13 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_12, "value", True)
        value_14 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_11, value_13, True)
        value_15 = local_t2p_l440_8d797c0d3a_9
        value_16 = local_t2p_l439_3c123da189_7
        value_17 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_16, True)
        value_18 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_17, "size", True)
        value_19 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_15, value_18, True)
        value_20 = local_t2p_l440_8d797c0d3a_9
        value_21 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_20, True)
        value_22 = local_t2p_l434_82ee72bd7a_1
        value_23 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_22, "maximum", True)
        value_24 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsRelational_371362____bcab9ade95(state, value_21, value_23, "Le", True)
        value_25 = value_24
        value_26 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_25,))
        value_27 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_26, True)
        if value_27:
            value_28 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
            return value_28
        else:
            pass
        value_29 = local_t2p_l438_aa2616c465_5
        value_30 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_29, "issues", True)
        local_t2p_l441_8510a59661_30 = value_30
        value_32 = local_t2p_l441_8510a59661_30
        value_33 = "push"
        value_34 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_33,))
        value_35 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_32, value_34, True)
        local_t2p_l442_981916214f_35 = value_35
        value_37 = local_t2p_l441_8510a59661_30
        value_38 = local_t2p_l442_981916214f_35
        value_39 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_37, value_38, True)
        local_t2p_l443_7cdff1acde_39 = value_39
        value_41 = local_t2p_l443_7cdff1acde_39
        value_42 = local_t2p_l441_8510a59661_30
        value_43 = local_t2p_l442_981916214f_35
        value_44 = unit_232313f05355.fn_t2p_rt_core_ts_jsObjectNew_21134____b62172c965(state)
        local_t2p_l444_0c7325cf67_44 = value_44
        value_46 = local_t2p_l444_0c7325cf67_44
        value_47 = state.global____npm_cache_packages_e149b34141797f1bdf_c2a4b062bd
        value_47 = value_47._value if not value_47._state else value_47.get()
        value_48 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleGetName_7e1a8f3bbb(state, value_47, True)
        local_t2p_l445_8af2c7bced_48 = value_48
        value_50 = local_t2p_l445_8af2c7bced_48
        value_51 = "getSizableOrigin"
        value_52 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_51,))
        value_53 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_50, value_52, True)
        local_t2p_l446_a340583acc_53 = value_53
        value_55 = local_t2p_l445_8af2c7bced_48
        value_56 = local_t2p_l446_a340583acc_53
        value_57 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_55, value_56, True)
        local_t2p_l447_55e12650b7_57 = value_57
        value_59 = local_t2p_l447_55e12650b7_57
        value_60 = local_t2p_l445_8af2c7bced_48
        value_61 = local_t2p_l446_a340583acc_53
        value_62 = local_t2p_l439_3c123da189_7
        value_63 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_62, True)
        value_64 = _Cell(value_63)
        value_65 = _Vector([value_64], 1)
        local_t2p_l448_5962b1b3fa_65 = _Cell(value_65)
        value_67 = local_t2p_l448_5962b1b3fa_65
        value_68 = value_67
        value_69 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_59, value_60, value_61, value_68, True)
        value_70 = value_69
        value_71 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_46, "origin", value_70, True)
        value_72 = local_t2p_l444_0c7325cf67_44
        value_73 = "too_big"
        value_74 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_73,))
        value_75 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_72, "code", value_74, True)
        value_76 = local_t2p_l444_0c7325cf67_44
        value_77 = local_t2p_l434_82ee72bd7a_1
        value_78 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_77, "maximum", True)
        value_79 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_76, "maximum", value_78, True)
        value_80 = local_t2p_l444_0c7325cf67_44
        value_81 = True
        value_82 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_81,))
        value_83 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_80, "inclusive", value_82, True)
        value_84 = local_t2p_l444_0c7325cf67_44
        value_85 = local_t2p_l439_3c123da189_7
        value_86 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_85, True)
        value_87 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_84, "input", value_86, True)
        value_88 = local_t2p_l444_0c7325cf67_44
        value_89 = local_t2p_l433_9754cc4ce1_0
        value_90 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_88, "inst", value_89, True)
        value_91 = local_t2p_l444_0c7325cf67_44
        value_92 = local_t2p_l434_82ee72bd7a_1
        value_93 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_92, "abort", True)
        value_94 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_93, True)
        value_95 = not (value_94)
        value_96 = value_95
        value_97 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_96,))
        value_98 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_91, "continue", value_97, True)
        value_99 = local_t2p_l444_0c7325cf67_44
        value_100 = value_99
        value_101 = _Cell(value_100)
        value_102 = _Vector([value_101], 1)
        local_t2p_l449_a4336b834a_102 = _Cell(value_102)
        value_104 = local_t2p_l449_a4336b834a_102
        value_105 = value_104
        value_106 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_41, value_42, value_43, value_105, True)
        value_107 = value_106
        value_108 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_108
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_00c9c5e098 = False
def fn____npm_cache_packages_e149b34141797f1bdf_00c9c5e098(state, local_t2p_l754_13cbea76dc_0, local_t2p_l755_ee96717f92_1, local_t2p_l756_af3588b420_2, local_t2p_l757_7ae637eae5_3, local_t2p_l758_dbb6fcd482_4, local_t2p_l759_cb36c8a1f3_5, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_00c9c5e098"
    if not _by_value:
        local_t2p_l754_13cbea76dc_0 = local_t2p_l754_13cbea76dc_0._value if not local_t2p_l754_13cbea76dc_0._state else local_t2p_l754_13cbea76dc_0.get()
        local_t2p_l755_ee96717f92_1 = local_t2p_l755_ee96717f92_1._value if not local_t2p_l755_ee96717f92_1._state else local_t2p_l755_ee96717f92_1.get()
        local_t2p_l756_af3588b420_2 = local_t2p_l756_af3588b420_2._value if not local_t2p_l756_af3588b420_2._state else local_t2p_l756_af3588b420_2.get()
        local_t2p_l757_7ae637eae5_3 = local_t2p_l757_7ae637eae5_3._value if not local_t2p_l757_7ae637eae5_3._state else local_t2p_l757_7ae637eae5_3.get()
        local_t2p_l759_cb36c8a1f3_5 = local_t2p_l759_cb36c8a1f3_5._value if not local_t2p_l759_cb36c8a1f3_5._state else local_t2p_l759_cb36c8a1f3_5.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_00c9c5e098, unit_51fda80c043a, unit_98aa1c93a33f
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_00c9c5e098:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_npm_zod.units.v4.core.checks_200a5b4b9e.functions import part_6 as unit_98aa1c93a33f
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_00c9c5e098 = True
    try:
        value_7 = local_t2p_l754_13cbea76dc_0
        value_8 = local_t2p_l755_ee96717f92_1
        value_9 = local_t2p_l759_cb36c8a1f3_5
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l756_af3588b420_2
        value_12 = _Cell(value_11)
        value_13 = local_t2p_l757_7ae637eae5_3
        value_14 = _Cell(value_13)
        value_15 = local_t2p_l759_cb36c8a1f3_5
        value_16 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_15, 0.0, True)
        value_17 = unit_98aa1c93a33f.fn____npm_cache_packages_e149b34141797f1bdf_e2e2e5f721(state, value_7, value_8, value_10, value_12, value_14, value_16, True)
        return value_17
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_1176c96fef = False
def fn____npm_cache_packages_e149b34141797f1bdf_1176c96fef(state, local_t2p_l1028_479a90378c_0, local_t2p_l1029_2426763fb3_1, local_t2p_l1030_27ce635381_2, local_t2p_l1031_6529ea265b_3, local_t2p_l1032_ef2c76b35d_4, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_1176c96fef"
    if not _by_value:
        local_t2p_l1028_479a90378c_0 = local_t2p_l1028_479a90378c_0._value if not local_t2p_l1028_479a90378c_0._state else local_t2p_l1028_479a90378c_0.get()
        local_t2p_l1032_ef2c76b35d_4 = local_t2p_l1032_ef2c76b35d_4._value if not local_t2p_l1032_ef2c76b35d_4._state else local_t2p_l1032_ef2c76b35d_4.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_1176c96fef, unit_19a025ef17d0, unit_232313f05355, unit_3d0c4d3b503e, unit_51fda80c043a, unit_73e301235121, unit_7b3fe7ddb961, unit_978244ecfe9e, unit_9cf40e83cb9a, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_ac73ed8aef22, unit_bb69ec3ff107, unit_d79bc5f7d0bd, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_1176c96fef:
        from pcc_npm_zod.units.v4.core.checks_200a5b4b9e.functions import part_d as unit_19a025ef17d0
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_npm_zod.units.v4.core.checks_200a5b4b9e.functions import part_e as unit_bb69ec3ff107
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_1176c96fef = True
    try:
        value_6 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "result", False, True)
        local_t2p_l1033_2226c52d3e_6 = value_6
        value_8 = local_t2p_l1033_2226c52d3e_6
        value_9 = local_t2p_l1028_479a90378c_0
        value_10 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_9, "schema", True)
        value_11 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_10, "_zod", True)
        local_t2p_l1034_89709077ed_11 = value_11
        value_13 = local_t2p_l1034_89709077ed_11
        value_14 = "run"
        value_15 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_14,))
        value_16 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_13, value_15, True)
        local_t2p_l1035_96afe2a29e_16 = value_16
        value_18 = local_t2p_l1034_89709077ed_11
        value_19 = local_t2p_l1035_96afe2a29e_16
        value_20 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_18, value_19, True)
        local_t2p_l1036_fc230e2556_20 = value_20
        value_22 = local_t2p_l1036_fc230e2556_20
        value_23 = local_t2p_l1034_89709077ed_11
        value_24 = local_t2p_l1035_96afe2a29e_16
        value_25 = unit_232313f05355.fn_t2p_rt_core_ts_jsObjectNew_21134____b62172c965(state)
        local_t2p_l1037_810c09e7d3_25 = value_25
        value_27 = local_t2p_l1037_810c09e7d3_25
        value_28 = local_t2p_l1032_ef2c76b35d_4
        value_29 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_28, "value", True)
        value_30 = local_t2p_l1028_479a90378c_0
        value_31 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_30, "property", True)
        value_32 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsGetKey_358758____d3e7ff3efc(state, value_29, value_31, True)
        value_33 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_27, "value", value_32, True)
        value_34 = local_t2p_l1037_810c09e7d3_25
        value_35 = _Vector([], 0)
        local_t2p_l1038_e517f62b16_35 = _Cell(value_35)
        value_37 = local_t2p_l1038_e517f62b16_35
        value_38 = value_37
        value_39 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArrayNew_64670____2ea65cc3ef(state, value_38, True)
        value_40 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_34, "issues", value_39, True)
        value_41 = local_t2p_l1037_810c09e7d3_25
        value_42 = value_41
        value_43 = _Cell(value_42)
        value_44 = unit_232313f05355.fn_t2p_rt_core_ts_jsObjectNew_21134____b62172c965(state)
        local_t2p_l1039_1785849b0e_44 = value_44
        value_46 = local_t2p_l1039_1785849b0e_44
        value_47 = value_46
        value_48 = _Cell(value_47)
        value_49 = _Vector([value_43, value_48], 2)
        local_t2p_l1040_4a3a623d6b_49 = _Cell(value_49)
        value_51 = local_t2p_l1040_4a3a623d6b_49
        value_52 = value_51
        value_53 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_22, value_23, value_24, value_52, True)
        value_54 = value_53
        value_55 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_8, value_54, True)
        value_56 = local_t2p_l1033_2226c52d3e_6
        value_57 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_56, True)
        value_58 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "Promise", True, True)
        value_59 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsInstanceOf_100757____430576beaf(state, value_57, value_58, True)
        value_60 = value_59
        value_61 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_60,))
        value_62 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_61, True)
        if value_62:
            value_63 = local_t2p_l1033_2226c52d3e_6
            value_64 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_63, True)
            local_t2p_l1041_ac7d1b4b58_64 = value_64
            value_66 = local_t2p_l1041_ac7d1b4b58_64
            value_67 = "then"
            value_68 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_67,))
            value_69 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_66, value_68, True)
            local_t2p_l1042_a61ab5391d_69 = value_69
            value_71 = local_t2p_l1041_ac7d1b4b58_64
            value_72 = local_t2p_l1042_a61ab5391d_69
            value_73 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_71, value_72, True)
            local_t2p_l1043_5ebca06a31_73 = value_73
            value_75 = local_t2p_l1043_5ebca06a31_73
            value_76 = local_t2p_l1041_ac7d1b4b58_64
            value_77 = local_t2p_l1042_a61ab5391d_69
            value_78 = local_t2p_l1028_479a90378c_0
            value_79 = _Cell(value_78)
            value_80 = local_t2p_l1032_ef2c76b35d_4
            value_81 = _Cell(value_80)
            def value_82(capture0, capture1):
                def invoke(argument2, argument3, argument4, argument5):
                    return unit_bb69ec3ff107.fn____npm_cache_packages_e149b34141797f1bdf_98797dff6c(state, capture0, capture1, _Cell(argument2), _Cell(argument3), _Cell(argument4), _Cell(argument5))
                def clone():
                    value_83 = capture0._value if not capture0._state else capture0.get()
                    value_84 = _storage._copy_e18b50ad06c684(value_83, True)
                    value_85 = _Cell(value_84)
                    value_86 = capture1._value if not capture1._state else capture1.get()
                    value_87 = _storage._copy_e18b50ad06c684(value_86, True)
                    value_88 = _Cell(value_87)
                    return value_82(value_85, value_88)
                return _Function(unit_bb69ec3ff107.fn____npm_cache_packages_e149b34141797f1bdf_98797dff6c, invoke, clone, state._function_code(unit_bb69ec3ff107.fn____npm_cache_packages_e149b34141797f1bdf_98797dff6c), (state, capture0, capture1,))
            value_89 = value_82(value_79, value_81)
            value_90 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, "", 1.0, "(result) => handleCheckPropertyResult(result, payload, def.property)", False, True, value_89, True)
            value_91 = _Cell(value_90)
            value_92 = _Vector([value_91], 1)
            local_t2p_l1044_8a09be45bd_92 = _Cell(value_92)
            value_94 = local_t2p_l1044_8a09be45bd_92
            value_95 = value_94
            value_96 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_75, value_76, value_77, value_95, True)
            value_97 = value_96
            return value_97
        else:
            pass
        def value_98():
            def invoke(argument0, argument1, argument2, argument3):
                return unit_19a025ef17d0.fn____npm_cache_packages_e149b34141797f1bdf_b2ed4a8946(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
            def clone():
                return value_98()
            return _Function(unit_19a025ef17d0.fn____npm_cache_packages_e149b34141797f1bdf_b2ed4a8946, invoke, clone, state._function_code(unit_19a025ef17d0.fn____npm_cache_packages_e149b34141797f1bdf_b2ed4a8946), (state, ))
        value_99 = value_98()
        value_100 = unit_73e301235121.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_4417b5a705(state, "___npm_cache_packages_e149b34141797f1bdf7181e56e30667a353ec3e85b0e7585c78692f24071ee73c11dc3b64aa3dba401bcb276dd83e5ec7b8a5179f47df2182316020c088fd484_package_v4_core_checks_js:16546", "handleCheckPropertyResult", 3.0, "function handleCheckPropertyResult(result, payload, property) {\n    if (result.issues.length) {\n        payload.issues.push(...util.prefixIssues(property, result.issues));\n    }\n}", True, True, value_99, True)
        value_101 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_102 = local_t2p_l1033_2226c52d3e_6
        value_103 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_102, True)
        value_104 = _Cell(value_103)
        value_105 = local_t2p_l1032_ef2c76b35d_4
        value_106 = _Cell(value_105)
        value_107 = local_t2p_l1028_479a90378c_0
        value_108 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_107, "property", True)
        value_109 = _Cell(value_108)
        value_110 = _Vector([value_104, value_106, value_109], 3)
        local_t2p_l1045_ab2d5a769b_110 = _Cell(value_110)
        value_112 = local_t2p_l1045_ab2d5a769b_110
        value_113 = value_112
        value_114 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_100, value_101, value_113, "handleCheckPropertyResult", True, True)
        value_115 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_115
        value_116 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_116
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_3818f79e50 = False
def fn____npm_cache_packages_e149b34141797f1bdf_3818f79e50(state, local_t2p_l1246_5287da8115_0, local_t2p_l1247_0bd84eebd7_1, local_t2p_l1248_b638bb0326_2, local_t2p_l1249_20ebb28f4c_3, local_t2p_l1250_b33f2a40c3_4, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_3818f79e50"
    if not _by_value:
        local_t2p_l1246_5287da8115_0 = local_t2p_l1246_5287da8115_0._value if not local_t2p_l1246_5287da8115_0._state else local_t2p_l1246_5287da8115_0.get()
        local_t2p_l1250_b33f2a40c3_4 = local_t2p_l1250_b33f2a40c3_4._value if not local_t2p_l1250_b33f2a40c3_4._state else local_t2p_l1250_b33f2a40c3_4.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_3818f79e50, unit_4d89f1d7a209, unit_51fda80c043a, unit_7b3fe7ddb961, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_d79bc5f7d0bd
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_3818f79e50:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_3818f79e50 = True
    try:
        value_6 = local_t2p_l1250_b33f2a40c3_4
        local_t2p_l1251_5e5d7c8318_6 = value_6
        value_8 = "value"
        value_9 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_8,))
        local_t2p_l1252_ccf57baf2e_9 = value_9
        value_11 = local_t2p_l1246_5287da8115_0
        local_t2p_l1253_e44fae6421_11 = value_11
        value_13 = local_t2p_l1253_e44fae6421_11
        value_14 = "tx"
        value_15 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_14,))
        value_16 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_13, value_15, True)
        local_t2p_l1254_322aa9bc6c_16 = value_16
        value_18 = local_t2p_l1253_e44fae6421_11
        value_19 = local_t2p_l1254_322aa9bc6c_16
        value_20 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_18, value_19, True)
        local_t2p_l1255_7c2e749da2_20 = value_20
        value_22 = local_t2p_l1255_7c2e749da2_20
        value_23 = local_t2p_l1253_e44fae6421_11
        value_24 = local_t2p_l1254_322aa9bc6c_16
        value_25 = local_t2p_l1250_b33f2a40c3_4
        value_26 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_25, "value", True)
        value_27 = _Cell(value_26)
        value_28 = _Vector([value_27], 1)
        local_t2p_l1256_db7b8302ba_28 = _Cell(value_28)
        value_30 = local_t2p_l1256_db7b8302ba_28
        value_31 = value_30
        value_32 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_22, value_23, value_24, value_31, True)
        value_33 = value_32
        local_t2p_l1257_e4bec27cc2_33 = value_33
        value_35 = local_t2p_l1251_5e5d7c8318_6
        value_36 = local_t2p_l1252_ccf57baf2e_9
        value_37 = local_t2p_l1257_e4bec27cc2_33
        value_38 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSetKeyMode_354490____2404afdcf5(state, value_35, value_36, value_37, True, True)
        value_39 = local_t2p_l1257_e4bec27cc2_33
        value_40 = value_39
        value_41 = value_40
        value_42 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_42
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_3d79986cca = False
def fn____npm_cache_packages_e149b34141797f1bdf_3d79986cca(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_3d79986cca"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_3d79986cca, unit_cf0af30de88f
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_3d79986cca:
        from pcc_npm_zod.units.v4.core import checks_200a5b4b9e as unit_cf0af30de88f
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_3d79986cca = True
    _leaf_result = None
    value_1 = state.global____npm_cache_packages_e149b34141797f1bdf_2632da7b75
    value_1 = value_1._value if not value_1._state else value_1.get()
    _leaf_result = value_1
    return _leaf_result

_linked_fn____npm_cache_packages_e149b34141797f1bdf_50e4ebf053 = False
def fn____npm_cache_packages_e149b34141797f1bdf_50e4ebf053(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_50e4ebf053"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_50e4ebf053, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_50e4ebf053:
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_50e4ebf053 = True
    try:
        value_1 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "_whenHasLength", False, True)
        return value_1
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_37f216f2fa = False
def fn____npm_cache_packages_e149b34141797f1bdf_37f216f2fa(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_37f216f2fa"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_37f216f2fa, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_37f216f2fa:
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_37f216f2fa = True
    try:
        value_1 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "$ZodCheckGreaterThan", False, True)
        return value_1
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_deeffea6e8 = False
def fn____npm_cache_packages_e149b34141797f1bdf_deeffea6e8(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_deeffea6e8"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_deeffea6e8, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_deeffea6e8:
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_deeffea6e8 = True
    try:
        value_1 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "$ZodCheckStartsWith", False, True)
        return value_1
        return None
    except _Return as returned:
        return returned.value
