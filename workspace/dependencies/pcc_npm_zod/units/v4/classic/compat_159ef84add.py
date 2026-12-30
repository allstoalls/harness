# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_npm_zod._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _leave, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_npm_zod import _values as _storage
_linked_fn____npm_cache_packages_e149b34141797f1bdf_a8ec4b88e7 = False
def fn____npm_cache_packages_e149b34141797f1bdf_a8ec4b88e7(state, local_t2p_l1_135d58562b_0, local_t2p_l2_2f5406a576_1, local_t2p_l3_4724bf89c3_2, local_t2p_l4_683efe3e44_3, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_a8ec4b88e7"
    if not _by_value:
        local_t2p_l4_683efe3e44_3 = local_t2p_l4_683efe3e44_3._value if not local_t2p_l4_683efe3e44_3._state else local_t2p_l4_683efe3e44_3.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_a8ec4b88e7, unit_232313f05355, unit_51fda80c043a, unit_5f1acd6a945c, unit_6b5c5ea96b87, unit_7b3fe7ddb961, unit_ac2a4879f67a, unit_d79bc5f7d0bd
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_a8ec4b88e7:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from pcc_npm_zod.units.v4.core import index_0c60495e46 as unit_6b5c5ea96b87
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_a8ec4b88e7 = True
    try:
        value_5 = state.global____npm_cache_packages_e149b34141797f1bdf_add16e8266
        value_5 = value_5._value if not value_5._state else value_5.get()
        value_6 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleGetName_7e1a8f3bbb(state, value_5, True)
        local_t2p_l5_b0cb50bf84_6 = value_6
        value_8 = local_t2p_l5_b0cb50bf84_6
        value_9 = "config"
        value_10 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_9,))
        value_11 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_8, value_10, True)
        local_t2p_l6_67104717c4_11 = value_11
        value_13 = local_t2p_l5_b0cb50bf84_6
        value_14 = local_t2p_l6_67104717c4_11
        value_15 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_13, value_14, True)
        local_t2p_l7_cf2c831fd4_15 = value_15
        value_17 = local_t2p_l7_cf2c831fd4_15
        value_18 = local_t2p_l5_b0cb50bf84_6
        value_19 = local_t2p_l6_67104717c4_11
        value_20 = unit_232313f05355.fn_t2p_rt_core_ts_jsObjectNew_21134____b62172c965(state)
        local_t2p_l8_73d7c64049_20 = value_20
        value_22 = local_t2p_l8_73d7c64049_20
        value_23 = local_t2p_l4_683efe3e44_3
        value_24 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_22, "customError", value_23, True)
        value_25 = local_t2p_l8_73d7c64049_20
        value_26 = value_25
        value_27 = _Cell(value_26)
        value_28 = _Vector([value_27], 1)
        local_t2p_l9_48b1474cb7_28 = _Cell(value_28)
        value_30 = local_t2p_l9_48b1474cb7_28
        value_31 = value_30
        value_32 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_17, value_18, value_19, value_31, True)
        value_33 = value_32
        value_34 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_34
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_adf4a51704 = False
def fn____npm_cache_packages_e149b34141797f1bdf_adf4a51704(state, local_t2p_l10_bfb1783f2d_0, local_t2p_l11_3de17e38ad_1, local_t2p_l12_ce5cecb714_2):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_adf4a51704"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_adf4a51704, unit_51fda80c043a, unit_5f1acd6a945c, unit_6b5c5ea96b87, unit_7b3fe7ddb961, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_d79bc5f7d0bd
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_adf4a51704:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from pcc_npm_zod.units.v4.core import index_0c60495e46 as unit_6b5c5ea96b87
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_adf4a51704 = True
    try:
        value_4 = state.global____npm_cache_packages_e149b34141797f1bdf_add16e8266
        value_4 = value_4._value if not value_4._state else value_4.get()
        value_5 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleGetName_7e1a8f3bbb(state, value_4, True)
        local_t2p_l13_7c5e0b83ce_5 = value_5
        value_7 = local_t2p_l13_7c5e0b83ce_5
        value_8 = "config"
        value_9 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_8,))
        value_10 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_7, value_9, True)
        local_t2p_l14_1e0578a88a_10 = value_10
        value_12 = local_t2p_l13_7c5e0b83ce_5
        value_13 = local_t2p_l14_1e0578a88a_10
        value_14 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_12, value_13, True)
        local_t2p_l15_c11a0aeb31_14 = value_14
        value_16 = local_t2p_l15_c11a0aeb31_14
        value_17 = local_t2p_l13_7c5e0b83ce_5
        value_18 = local_t2p_l14_1e0578a88a_10
        value_19 = _Vector([], 0)
        local_t2p_l16_0ee134e0ea_19 = _Cell(value_19)
        value_21 = local_t2p_l16_0ee134e0ea_19
        value_22 = value_21
        value_23 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_16, value_17, value_18, value_22, True)
        value_24 = value_23
        value_25 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_24, "customError", True)
        return value_25
        value_26 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_26
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_9b43dd9f61 = False
def fn____npm_cache_packages_e149b34141797f1bdf_9b43dd9f61(state) -> None:
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_9b43dd9f61"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_9b43dd9f61, unit_232313f05355, unit_978244ecfe9e, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_d79bc5f7d0bd, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_9b43dd9f61:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_9b43dd9f61 = True
    try:
        def value_1():
            def invoke(argument0, argument1, argument2, argument3):
                return fn____npm_cache_packages_e149b34141797f1bdf_1ab7312cfa(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
            def clone():
                return value_1()
            return _Function(fn____npm_cache_packages_e149b34141797f1bdf_1ab7312cfa, invoke, clone, state._function_code(fn____npm_cache_packages_e149b34141797f1bdf_1ab7312cfa), (state, ))
        value_2 = value_1()
        value_3 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, "", 1.0, "function (ZodFirstPartyTypeKind) {\n}", True, True, value_2, True)
        value_4 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_5 = state.global____npm_cache_packages_e149b34141797f1bdf_fd7140c887
        value_5 = value_5._value if not value_5._state else value_5.get()
        value_6 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_5, "ZodFirstPartyTypeKind", True)
        local_t2p_l17_abcbcd630c_6 = value_6
        value_8 = local_t2p_l17_abcbcd630c_6
        value_9 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_8, True)
        if value_9:
            value_11 = local_t2p_l17_abcbcd630c_6
            value_10 = value_11
        else:
            value_12 = unit_232313f05355.fn_t2p_rt_core_ts_jsObjectNew_21134____b62172c965(state)
            local_t2p_l18_8601e4b9fd_12 = value_12
            value_14 = local_t2p_l18_8601e4b9fd_12
            value_15 = value_14
            local_t2p_l19_4c1a73dcb3_15 = value_15
            value_17 = state.global____npm_cache_packages_e149b34141797f1bdf_fd7140c887
            value_17 = value_17._value if not value_17._state else value_17.get()
            value_18 = local_t2p_l19_4c1a73dcb3_15
            value_19 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleAssign_8091____8a03ad5090(state, value_17, value_18, False, True)
            value_20 = local_t2p_l19_4c1a73dcb3_15
            value_21 = value_20
            value_22 = value_21
            value_10 = value_22
        value_23 = value_10
        value_24 = _Cell(value_23)
        value_25 = _Vector([value_24], 1)
        local_t2p_l20_414de710bd_25 = _Cell(value_25)
        value_27 = local_t2p_l20_414de710bd_25
        value_28 = value_27
        value_29 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_3, value_4, value_28, "", False, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_c26f6883eb = False
def fn____npm_cache_packages_e149b34141797f1bdf_c26f6883eb(state) -> None:
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_c26f6883eb"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_c26f6883eb, unit_232313f05355, unit_7b3fe7ddb961, unit_d79bc5f7d0bd, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_c26f6883eb:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_c26f6883eb = True
    try:
        value_1 = state.global____npm_cache_packages_e149b34141797f1bdf_4180e16ace
        value_1 = value_1._value if not value_1._state else value_1.get()
        value_2 = unit_232313f05355.fn_t2p_rt_core_ts_jsObjectNew_21134____b62172c965(state)
        local_t2p_l21_5df930dc86_2 = value_2
        value_4 = local_t2p_l21_5df930dc86_2
        value_5 = "invalid_type"
        value_6 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_5,))
        value_7 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_4, "invalid_type", value_6, True)
        value_8 = local_t2p_l21_5df930dc86_2
        value_9 = "too_big"
        value_10 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_9,))
        value_11 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_8, "too_big", value_10, True)
        value_12 = local_t2p_l21_5df930dc86_2
        value_13 = "too_small"
        value_14 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_13,))
        value_15 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_12, "too_small", value_14, True)
        value_16 = local_t2p_l21_5df930dc86_2
        value_17 = "invalid_format"
        value_18 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_17,))
        value_19 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_16, "invalid_format", value_18, True)
        value_20 = local_t2p_l21_5df930dc86_2
        value_21 = "not_multiple_of"
        value_22 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_21,))
        value_23 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_20, "not_multiple_of", value_22, True)
        value_24 = local_t2p_l21_5df930dc86_2
        value_25 = "unrecognized_keys"
        value_26 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_25,))
        value_27 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_24, "unrecognized_keys", value_26, True)
        value_28 = local_t2p_l21_5df930dc86_2
        value_29 = "invalid_union"
        value_30 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_29,))
        value_31 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_28, "invalid_union", value_30, True)
        value_32 = local_t2p_l21_5df930dc86_2
        value_33 = "invalid_key"
        value_34 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_33,))
        value_35 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_32, "invalid_key", value_34, True)
        value_36 = local_t2p_l21_5df930dc86_2
        value_37 = "invalid_element"
        value_38 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_37,))
        value_39 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_36, "invalid_element", value_38, True)
        value_40 = local_t2p_l21_5df930dc86_2
        value_41 = "invalid_value"
        value_42 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_41,))
        value_43 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_40, "invalid_value", value_42, True)
        value_44 = local_t2p_l21_5df930dc86_2
        value_45 = "custom"
        value_46 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_45,))
        value_47 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_44, "custom", value_46, True)
        value_48 = local_t2p_l21_5df930dc86_2
        value_49 = value_48
        value_50 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_1, value_49, True)
        value_51 = fn____npm_cache_packages_e149b34141797f1bdf_9b43dd9f61(state)
        local_t2p_l22_ac72df1520_51 = value_51
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_eebf8b20d7 = False
def fn____npm_cache_packages_e149b34141797f1bdf_eebf8b20d7(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_eebf8b20d7"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_eebf8b20d7, unit_6b5c5ea96b87
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_eebf8b20d7:
        from pcc_npm_zod.units.v4.core import index_0c60495e46 as unit_6b5c5ea96b87
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_eebf8b20d7 = True
    try:
        value_1 = state.global____npm_cache_packages_e149b34141797f1bdf_add16e8266
        value_1 = value_1._value if not value_1._state else value_1.get()
        value_2 = _Cell(value_1)
        value_3 = state.global____npm_cache_packages_e149b34141797f1bdf_add16e8266
        value_3 = value_3._value if not value_3._state else value_3.get()
        value_4 = _Cell(value_3)
        value_5 = _Vector([value_2, value_4], 2)
        local_t2p_l23_70c7383ef8_5 = _Cell(value_5)
        value_7 = local_t2p_l23_70c7383ef8_5
        return value_7
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_4fdc913264 = False
def fn____npm_cache_packages_e149b34141797f1bdf_4fdc913264(state) -> None:
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_4fdc913264"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_4fdc913264, unit_5f1acd6a945c, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_4fdc913264:
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_4fdc913264 = True
    try:
        value_1 = state.global____npm_cache_packages_e149b34141797f1bdf_ed023918ed
        value_1 = value_1._value if not value_1._state else value_1.get()
        value_2 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleSetEntry_2655___ad1e06fb20(state, value_1, True)
        value_3 = state.global____npm_cache_packages_e149b34141797f1bdf_ed023918ed
        value_3 = value_3._value if not value_3._state else value_3.get()
        value_4 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleLink_10_6092b55bac(state, value_3, True)
        value_5 = state.global____npm_cache_packages_e149b34141797f1bdf_ed023918ed
        value_5 = value_5._value if not value_5._state else value_5.get()
        value_6 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleStart_14678____e20f16cd43(state, value_5, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_f7317a5778 = False
def fn____npm_cache_packages_e149b34141797f1bdf_f7317a5778(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_f7317a5778"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_f7317a5778, unit_5f1acd6a945c
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_f7317a5778:
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_f7317a5778 = True
    try:
        value_1 = state.global____npm_cache_packages_e149b34141797f1bdf_ed023918ed
        value_1 = value_1._value if not value_1._state else value_1.get()
        def value_2():
            def invoke():
                return fn____npm_cache_packages_e149b34141797f1bdf_955f93b849(state)
            def clone():
                return value_2()
            return _Function(fn____npm_cache_packages_e149b34141797f1bdf_955f93b849, invoke, clone, state._function_code(fn____npm_cache_packages_e149b34141797f1bdf_955f93b849), (state, ))
        value_3 = value_2()
        value_4 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleCellExp_ec621e7623(state, "ZodIssueCode", value_1, "ZodIssueCode_159", value_3, True)
        value_5 = _Cell(value_4)
        def value_6():
            def invoke():
                return fn____npm_cache_packages_e149b34141797f1bdf_190e125330(state)
            def clone():
                return value_6()
            return _Function(fn____npm_cache_packages_e149b34141797f1bdf_190e125330, invoke, clone, state._function_code(fn____npm_cache_packages_e149b34141797f1bdf_190e125330), (state, ))
        value_7 = value_6()
        value_8 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleIndirec_2dea440c3b(state, "$brand", "$brand", "../core/index.js", value_7, True)
        value_9 = _Cell(value_8)
        def value_10():
            def invoke():
                return fn____npm_cache_packages_e149b34141797f1bdf_190e125330(state)
            def clone():
                return value_10()
            return _Function(fn____npm_cache_packages_e149b34141797f1bdf_190e125330, invoke, clone, state._function_code(fn____npm_cache_packages_e149b34141797f1bdf_190e125330), (state, ))
        value_11 = value_10()
        value_12 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleIndirec_2dea440c3b(state, "config", "config", "../core/index.js", value_11, True)
        value_13 = _Cell(value_12)
        value_14 = state.global____npm_cache_packages_e149b34141797f1bdf_ed023918ed
        value_14 = value_14._value if not value_14._state else value_14.get()
        def value_15():
            def invoke():
                return fn____npm_cache_packages_e149b34141797f1bdf_85939e2380(state)
            def clone():
                return value_15()
            return _Function(fn____npm_cache_packages_e149b34141797f1bdf_85939e2380, invoke, clone, state._function_code(fn____npm_cache_packages_e149b34141797f1bdf_85939e2380), (state, ))
        value_16 = value_15()
        value_17 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleValueEx_3cda2e1f20(state, "setErrorMap", value_14, "setErrorMap_671", value_16, True)
        value_18 = _Cell(value_17)
        value_19 = state.global____npm_cache_packages_e149b34141797f1bdf_ed023918ed
        value_19 = value_19._value if not value_19._state else value_19.get()
        def value_20():
            def invoke():
                return fn____npm_cache_packages_e149b34141797f1bdf_ca5d4c3ca1(state)
            def clone():
                return value_20()
            return _Function(fn____npm_cache_packages_e149b34141797f1bdf_ca5d4c3ca1, invoke, clone, state._function_code(fn____npm_cache_packages_e149b34141797f1bdf_ca5d4c3ca1), (state, ))
        value_21 = value_20()
        value_22 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleValueEx_3cda2e1f20(state, "getErrorMap", value_19, "getErrorMap_805", value_21, True)
        value_23 = _Cell(value_22)
        value_24 = state.global____npm_cache_packages_e149b34141797f1bdf_ed023918ed
        value_24 = value_24._value if not value_24._state else value_24.get()
        def value_25():
            def invoke():
                return fn____npm_cache_packages_e149b34141797f1bdf_2ccdbf8552(state)
            def clone():
                return value_25()
            return _Function(fn____npm_cache_packages_e149b34141797f1bdf_2ccdbf8552, invoke, clone, state._function_code(fn____npm_cache_packages_e149b34141797f1bdf_2ccdbf8552), (state, ))
        value_26 = value_25()
        value_27 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleCellExp_ec621e7623(state, "ZodFirstPartyTypeKind", value_24, "ZodFirstPartyTypeKind_972", value_26, True)
        value_28 = _Cell(value_27)
        value_29 = _Vector([value_5, value_9, value_13, value_18, value_23, value_28], 6)
        local_t2p_l24_80c640f929_29 = _Cell(value_29)
        value_31 = local_t2p_l24_80c640f929_29
        return value_31
        return None
    except _Return as returned:
        return returned.value

def fn____npm_cache_packages_e149b34141797f1bdf_c4fe042653(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_c4fe042653"
    try:
        value_1 = _Vector([], 0)
        local_t2p_l25_e68f9c066f_1 = _Cell(value_1)
        value_3 = local_t2p_l25_e68f9c066f_1
        return value_3
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_190e125330 = False
def fn____npm_cache_packages_e149b34141797f1bdf_190e125330(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_190e125330"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_190e125330, unit_6b5c5ea96b87
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_190e125330:
        from pcc_npm_zod.units.v4.core import index_0c60495e46 as unit_6b5c5ea96b87
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_190e125330 = True
    _leaf_result = None
    value_1 = state.global____npm_cache_packages_e149b34141797f1bdf_add16e8266
    value_1 = value_1._value if not value_1._state else value_1.get()
    _leaf_result = value_1
    return _leaf_result

_linked_fn____npm_cache_packages_e149b34141797f1bdf_5fd5b020e2 = False
def fn____npm_cache_packages_e149b34141797f1bdf_5fd5b020e2(state, local_t2p_l26_3953cfda15_0, local_t2p_l27_bbe1d21ecf_1, local_t2p_l28_fa5f01525c_2, local_t2p_l29_4c5d1997b2_3, local_t2p_l30_f4b3324412_4):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_5fd5b020e2"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_5fd5b020e2, unit_d79bc5f7d0bd
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_5fd5b020e2:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_5fd5b020e2 = True
    _leaf_result = None
    value_6 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
    _leaf_result = value_6
    return _leaf_result

_linked_fn____npm_cache_packages_e149b34141797f1bdf_1ab7312cfa = False
def fn____npm_cache_packages_e149b34141797f1bdf_1ab7312cfa(state, local_t2p_l31_c45a39a612_0, local_t2p_l32_adacdc6612_1, local_t2p_l33_2273933e52_2, local_t2p_l34_ff37ecc8ca_3, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_1ab7312cfa"
    if not _by_value:
        local_t2p_l31_c45a39a612_0 = local_t2p_l31_c45a39a612_0._value if not local_t2p_l31_c45a39a612_0._state else local_t2p_l31_c45a39a612_0.get()
        local_t2p_l32_adacdc6612_1 = local_t2p_l32_adacdc6612_1._value if not local_t2p_l32_adacdc6612_1._state else local_t2p_l32_adacdc6612_1.get()
        local_t2p_l33_2273933e52_2 = local_t2p_l33_2273933e52_2._value if not local_t2p_l33_2273933e52_2._state else local_t2p_l33_2273933e52_2.get()
        local_t2p_l34_ff37ecc8ca_3 = local_t2p_l34_ff37ecc8ca_3._value if not local_t2p_l34_ff37ecc8ca_3._state else local_t2p_l34_ff37ecc8ca_3.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_1ab7312cfa, unit_51fda80c043a
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_1ab7312cfa:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_1ab7312cfa = True
    try:
        value_5 = local_t2p_l34_ff37ecc8ca_3
        value_6 = _Cell(value_5)
        value_7 = local_t2p_l31_c45a39a612_0
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l32_adacdc6612_1
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l33_2273933e52_2
        value_12 = _Cell(value_11)
        value_13 = local_t2p_l34_ff37ecc8ca_3
        value_14 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_13, 0.0, True)
        value_15 = _Cell(value_14)
        value_16 = fn____npm_cache_packages_e149b34141797f1bdf_5fd5b020e2(state, value_6, value_8, value_10, value_12, value_15)
        return value_16
        return None
    except _Return as returned:
        return returned.value

def fn____npm_cache_packages_e149b34141797f1bdf_7e02dea9b3(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_7e02dea9b3"
    _leaf_result = None
    value_1 = state.global____npm_cache_packages_e149b34141797f1bdf_ed023918ed
    value_1 = value_1._value if not value_1._state else value_1.get()
    _leaf_result = value_1
    return _leaf_result

def fn____npm_cache_packages_e149b34141797f1bdf_955f93b849(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_955f93b849"
    _leaf_result = None
    value_1 = state.global____npm_cache_packages_e149b34141797f1bdf_4180e16ace
    value_1 = value_1._value if not value_1._state else value_1.get()
    _leaf_result = value_1
    return _leaf_result

_linked_fn____npm_cache_packages_e149b34141797f1bdf_42d18c7ba2 = False
def fn____npm_cache_packages_e149b34141797f1bdf_42d18c7ba2(state, local_t2p_l35_b2aa569bbd_0, local_t2p_l36_817f2a98e4_1, local_t2p_l37_91a9f6584d_2, local_t2p_l38_1ba6fabe56_3, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_42d18c7ba2"
    if not _by_value:
        local_t2p_l35_b2aa569bbd_0 = local_t2p_l35_b2aa569bbd_0._value if not local_t2p_l35_b2aa569bbd_0._state else local_t2p_l35_b2aa569bbd_0.get()
        local_t2p_l36_817f2a98e4_1 = local_t2p_l36_817f2a98e4_1._value if not local_t2p_l36_817f2a98e4_1._state else local_t2p_l36_817f2a98e4_1.get()
        local_t2p_l38_1ba6fabe56_3 = local_t2p_l38_1ba6fabe56_3._value if not local_t2p_l38_1ba6fabe56_3._state else local_t2p_l38_1ba6fabe56_3.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_42d18c7ba2, unit_51fda80c043a
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_42d18c7ba2:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_42d18c7ba2 = True
    try:
        value_5 = local_t2p_l36_817f2a98e4_1
        value_6 = _Cell(value_5)
        value_7 = local_t2p_l38_1ba6fabe56_3
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l35_b2aa569bbd_0
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l38_1ba6fabe56_3
        value_12 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_11, 0.0, True)
        value_13 = fn____npm_cache_packages_e149b34141797f1bdf_a8ec4b88e7(state, value_6, value_8, value_10, value_12, True)
        return value_13
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_85939e2380 = False
def fn____npm_cache_packages_e149b34141797f1bdf_85939e2380(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_85939e2380"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_85939e2380, unit_73e301235121
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_85939e2380:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_85939e2380 = True
    try:
        def value_1():
            def invoke(argument0, argument1, argument2, argument3):
                return fn____npm_cache_packages_e149b34141797f1bdf_42d18c7ba2(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
            def clone():
                return value_1()
            return _Function(fn____npm_cache_packages_e149b34141797f1bdf_42d18c7ba2, invoke, clone, state._function_code(fn____npm_cache_packages_e149b34141797f1bdf_42d18c7ba2), (state, ))
        value_2 = value_1()
        value_3 = unit_73e301235121.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_4417b5a705(state, "___npm_cache_packages_e149b34141797f1bdf7181e56e30667a353ec3e85b0e7585c78692f24071ee73c11dc3b64aa3dba401bcb276dd83e5ec7b8a5179f47df2182316020c088fd484_package_v4_classic_compat_js:671", "setErrorMap", 1.0, "function setErrorMap(map) {\n    core.config({\n        customError: map,\n    });\n}", True, True, value_2, True)
        return value_3
        return None
    except _Return as returned:
        return returned.value

def fn____npm_cache_packages_e149b34141797f1bdf_b68cf23dc8(state, local_t2p_l39_f5e4bdac94_0, local_t2p_l40_8779ef86a9_1, local_t2p_l41_2e65edf862_2, local_t2p_l42_cf6373f4d7_3, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_b68cf23dc8"
    if not _by_value:
        local_t2p_l39_f5e4bdac94_0 = local_t2p_l39_f5e4bdac94_0._value if not local_t2p_l39_f5e4bdac94_0._state else local_t2p_l39_f5e4bdac94_0.get()
        local_t2p_l40_8779ef86a9_1 = local_t2p_l40_8779ef86a9_1._value if not local_t2p_l40_8779ef86a9_1._state else local_t2p_l40_8779ef86a9_1.get()
        local_t2p_l42_cf6373f4d7_3 = local_t2p_l42_cf6373f4d7_3._value if not local_t2p_l42_cf6373f4d7_3._state else local_t2p_l42_cf6373f4d7_3.get()
    try:
        value_5 = local_t2p_l40_8779ef86a9_1
        value_6 = _Cell(value_5)
        value_7 = local_t2p_l42_cf6373f4d7_3
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l39_f5e4bdac94_0
        value_10 = _Cell(value_9)
        value_11 = fn____npm_cache_packages_e149b34141797f1bdf_adf4a51704(state, value_6, value_8, value_10)
        return value_11
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_ca5d4c3ca1 = False
def fn____npm_cache_packages_e149b34141797f1bdf_ca5d4c3ca1(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_ca5d4c3ca1"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_ca5d4c3ca1, unit_73e301235121
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_ca5d4c3ca1:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_ca5d4c3ca1 = True
    try:
        def value_1():
            def invoke(argument0, argument1, argument2, argument3):
                return fn____npm_cache_packages_e149b34141797f1bdf_b68cf23dc8(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
            def clone():
                return value_1()
            return _Function(fn____npm_cache_packages_e149b34141797f1bdf_b68cf23dc8, invoke, clone, state._function_code(fn____npm_cache_packages_e149b34141797f1bdf_b68cf23dc8), (state, ))
        value_2 = value_1()
        value_3 = unit_73e301235121.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_4417b5a705(state, "___npm_cache_packages_e149b34141797f1bdf7181e56e30667a353ec3e85b0e7585c78692f24071ee73c11dc3b64aa3dba401bcb276dd83e5ec7b8a5179f47df2182316020c088fd484_package_v4_classic_compat_js:805", "getErrorMap", 0.0, "function getErrorMap() {\n    return core.config().customError;\n}", True, True, value_2, True)
        return value_3
        return None
    except _Return as returned:
        return returned.value

def fn____npm_cache_packages_e149b34141797f1bdf_2ccdbf8552(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_2ccdbf8552"
    _leaf_result = None
    value_1 = state.global____npm_cache_packages_e149b34141797f1bdf_fd7140c887
    value_1 = value_1._value if not value_1._state else value_1.get()
    _leaf_result = value_1
    return _leaf_result

_linked_fn____npm_cache_packages_e149b34141797f1bdf_a3f9731062 = False
def fn____npm_cache_packages_e149b34141797f1bdf_a3f9731062(state) -> None:
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_a3f9731062"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_a3f9731062, unit_5f1acd6a945c, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_a3f9731062:
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_a3f9731062 = True
    try:
        value_1 = state.global____npm_cache_packages_e149b34141797f1bdf_ed023918ed
        value_1 = value_1._value if not value_1._state else value_1.get()
        def value_2():
            def invoke():
                return fn____npm_cache_packages_e149b34141797f1bdf_eebf8b20d7(state)
            def clone():
                return value_2()
            return _Function(fn____npm_cache_packages_e149b34141797f1bdf_eebf8b20d7, invoke, clone, state._function_code(fn____npm_cache_packages_e149b34141797f1bdf_eebf8b20d7), (state, ))
        value_3 = value_2()
        def value_4():
            def invoke():
                return fn____npm_cache_packages_e149b34141797f1bdf_c26f6883eb(state)
            def clone():
                return value_4()
            return _Function(fn____npm_cache_packages_e149b34141797f1bdf_c26f6883eb, invoke, clone, state._function_code(fn____npm_cache_packages_e149b34141797f1bdf_c26f6883eb), (state, ))
        value_5 = value_4()
        value_6 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleConfigure_4875__aba4a9a57c(state, value_1, value_3, value_5, True)
        value_7 = state.global____npm_cache_packages_e149b34141797f1bdf_ed023918ed
        value_7 = value_7._value if not value_7._state else value_7.get()
        def value_8():
            def invoke():
                return fn____npm_cache_packages_e149b34141797f1bdf_f7317a5778(state)
            def clone():
                return value_8()
            return _Function(fn____npm_cache_packages_e149b34141797f1bdf_f7317a5778, invoke, clone, state._function_code(fn____npm_cache_packages_e149b34141797f1bdf_f7317a5778), (state, ))
        value_9 = value_8()
        def value_10():
            def invoke():
                return fn____npm_cache_packages_e149b34141797f1bdf_c4fe042653(state)
            def clone():
                return value_10()
            return _Function(fn____npm_cache_packages_e149b34141797f1bdf_c4fe042653, invoke, clone, state._function_code(fn____npm_cache_packages_e149b34141797f1bdf_c4fe042653), (state, ))
        value_11 = value_10()
        value_12 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleExports_e8b085077c(state, value_7, value_9, value_11, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_e25cf5928d = False
def fn____npm_cache_packages_e149b34141797f1bdf_e25cf5928d(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_e25cf5928d"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_e25cf5928d, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_e25cf5928d:
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_e25cf5928d = True
    try:
        value_1 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "ZodIssueCode", False, True)
        return value_1
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_422513590e = False
def fn____npm_cache_packages_e149b34141797f1bdf_422513590e(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_422513590e"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_422513590e, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_422513590e:
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_422513590e = True
    try:
        value_1 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleVarCell_5723____00f4678e59(state, "ZodFirstPartyTypeKind", True)
        return value_1
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_9c21b9213c = False
def fn____npm_cache_packages_e149b34141797f1bdf_9c21b9213c(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_9c21b9213c"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_9c21b9213c, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_9c21b9213c:
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_9c21b9213c = True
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

def fn____npm_cache_packages_e149b34141797f1bdf_e3a3c89aba(state) -> None:
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_e3a3c89aba"
    try:
        value_1 = fn____npm_cache_packages_e149b34141797f1bdf_a3f9731062(state)
        return value_1
        return None
    except _Return as returned:
        return returned.value
