# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_npm_zod._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _leave, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_npm_zod import _values as _storage
_linked_fn____npm_cache_packages_e149b34141797f1bdf_b61dc2c70d = False
def fn____npm_cache_packages_e149b34141797f1bdf_b61dc2c70d(state, local_t2p_l1_135d58562b_0, local_t2p_l2_2f5406a576_1, local_t2p_l3_4724bf89c3_2, local_t2p_l4_683efe3e44_3, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_b61dc2c70d"
    if not _by_value:
        local_t2p_l4_683efe3e44_3 = local_t2p_l4_683efe3e44_3._value if not local_t2p_l4_683efe3e44_3._state else local_t2p_l4_683efe3e44_3.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_b61dc2c70d, unit_232313f05355, unit_5f1acd6a945c, unit_6611531c404d, unit_7b3fe7ddb961, unit_978244ecfe9e, unit_ac2a4879f67a, unit_d79bc5f7d0bd
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_b61dc2c70d:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from pcc_npm_zod.units.v4.core import visit_8d256cd501 as unit_6611531c404d
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_b61dc2c70d = True
    try:
        value_5 = state.global____npm_cache_packages_e149b34141797f1bdf_64a59593ac
        value_5 = value_5._value if not value_5._state else value_5.get()
        value_6 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleReadImp_0de124bd2a(state, value_5, "visit", "visit", True)
        value_7 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_8 = local_t2p_l4_683efe3e44_3
        value_9 = _Cell(value_8)
        value_10 = unit_232313f05355.fn_t2p_rt_core_ts_jsObjectNew_21134____b62172c965(state)
        local_t2p_l5_b0cb50bf84_10 = value_10
        value_12 = local_t2p_l5_b0cb50bf84_10
        def value_13():
            def invoke(argument0, argument1, argument2, argument3):
                return fn____npm_cache_packages_e149b34141797f1bdf_9087639318(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
            def clone():
                return value_13()
            return _Function(fn____npm_cache_packages_e149b34141797f1bdf_9087639318, invoke, clone, state._function_code(fn____npm_cache_packages_e149b34141797f1bdf_9087639318), (state, ))
        value_14 = value_13()
        value_15 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, "object", 1.0, "(s) => s.partial()", False, True, value_14, True)
        value_16 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_12, "object", value_15, True)
        value_17 = local_t2p_l5_b0cb50bf84_10
        def value_18():
            def invoke(argument0, argument1, argument2, argument3):
                return fn____npm_cache_packages_e149b34141797f1bdf_659b7ca75e(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
            def clone():
                return value_18()
            return _Function(fn____npm_cache_packages_e149b34141797f1bdf_659b7ca75e, invoke, clone, state._function_code(fn____npm_cache_packages_e149b34141797f1bdf_659b7ca75e), (state, ))
        value_19 = value_18()
        value_20 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, "union", 1.0, "(s) => {\n            const def = s._zod.def;\n            return def.discriminator === undefined ? s : schemas.union(def.options);\n        }", False, True, value_19, True)
        value_21 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_17, "union", value_20, True)
        value_22 = local_t2p_l5_b0cb50bf84_10
        value_23 = value_22
        value_24 = _Cell(value_23)
        value_25 = _Vector([value_9, value_24], 2)
        local_t2p_l6_67104717c4_25 = _Cell(value_25)
        value_27 = local_t2p_l6_67104717c4_25
        value_28 = value_27
        value_29 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_6, value_7, value_28, "visit", True, True)
        return value_29
        value_30 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_30
        return None
    except _Return as returned:
        return returned.value

def fn____npm_cache_packages_e149b34141797f1bdf_f094c41d8f(state) -> None:
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_f094c41d8f"
    try:
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_bf7316d372 = False
def fn____npm_cache_packages_e149b34141797f1bdf_bf7316d372(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_bf7316d372"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_bf7316d372, unit_00eb3e0eb282, unit_6611531c404d
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_bf7316d372:
        from pcc_npm_zod.units.v4.classic import schemas_9c70400467 as unit_00eb3e0eb282
        from pcc_npm_zod.units.v4.core import visit_8d256cd501 as unit_6611531c404d
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_bf7316d372 = True
    try:
        value_1 = state.global____npm_cache_packages_e149b34141797f1bdf_64a59593ac
        value_1 = value_1._value if not value_1._state else value_1.get()
        value_2 = _Cell(value_1)
        value_3 = state.global____npm_cache_packages_e149b34141797f1bdf_e2436104be
        value_3 = value_3._value if not value_3._state else value_3.get()
        value_4 = _Cell(value_3)
        value_5 = _Vector([value_2, value_4], 2)
        local_t2p_l7_cf2c831fd4_5 = _Cell(value_5)
        value_7 = local_t2p_l7_cf2c831fd4_5
        return value_7
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_b044f42c4c = False
def fn____npm_cache_packages_e149b34141797f1bdf_b044f42c4c(state) -> None:
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_b044f42c4c"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_b044f42c4c, unit_5f1acd6a945c, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_b044f42c4c:
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_b044f42c4c = True
    try:
        value_1 = state.global____npm_cache_packages_e149b34141797f1bdf_588880bf78
        value_1 = value_1._value if not value_1._state else value_1.get()
        value_2 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleSetEntry_2655___ad1e06fb20(state, value_1, True)
        value_3 = state.global____npm_cache_packages_e149b34141797f1bdf_588880bf78
        value_3 = value_3._value if not value_3._state else value_3.get()
        value_4 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleLink_10_6092b55bac(state, value_3, True)
        value_5 = state.global____npm_cache_packages_e149b34141797f1bdf_588880bf78
        value_5 = value_5._value if not value_5._state else value_5.get()
        value_6 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleStart_14678____e20f16cd43(state, value_5, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_10893260ba = False
def fn____npm_cache_packages_e149b34141797f1bdf_10893260ba(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_10893260ba"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_10893260ba, unit_5f1acd6a945c
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_10893260ba:
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_10893260ba = True
    try:
        value_1 = state.global____npm_cache_packages_e149b34141797f1bdf_588880bf78
        value_1 = value_1._value if not value_1._state else value_1.get()
        def value_2():
            def invoke():
                return fn____npm_cache_packages_e149b34141797f1bdf_6fe7cc8387(state)
            def clone():
                return value_2()
            return _Function(fn____npm_cache_packages_e149b34141797f1bdf_6fe7cc8387, invoke, clone, state._function_code(fn____npm_cache_packages_e149b34141797f1bdf_6fe7cc8387), (state, ))
        value_3 = value_2()
        value_4 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleValueEx_3cda2e1f20(state, "deepPartial", value_1, "deepPartial_188", value_3, True)
        value_5 = _Cell(value_4)
        value_6 = _Vector([value_5], 1)
        local_t2p_l8_73d7c64049_6 = _Cell(value_6)
        value_8 = local_t2p_l8_73d7c64049_6
        return value_8
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_8a2b7ec5b9 = False
def fn____npm_cache_packages_e149b34141797f1bdf_8a2b7ec5b9(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_8a2b7ec5b9"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_8a2b7ec5b9, unit_5f1acd6a945c
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_8a2b7ec5b9:
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_8a2b7ec5b9 = True
    try:
        def value_1():
            def invoke():
                return fn____npm_cache_packages_e149b34141797f1bdf_47c2683597(state)
            def clone():
                return value_1()
            return _Function(fn____npm_cache_packages_e149b34141797f1bdf_47c2683597, invoke, clone, state._function_code(fn____npm_cache_packages_e149b34141797f1bdf_47c2683597), (state, ))
        value_2 = value_1()
        value_3 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleImportB_f4146a38f0(state, "visit", "../core/visit.js", value_2, True)
        value_4 = _Cell(value_3)
        value_5 = _Vector([value_4], 1)
        local_t2p_l9_48b1474cb7_5 = _Cell(value_5)
        value_7 = local_t2p_l9_48b1474cb7_5
        return value_7
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_47c2683597 = False
def fn____npm_cache_packages_e149b34141797f1bdf_47c2683597(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_47c2683597"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_47c2683597, unit_6611531c404d
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_47c2683597:
        from pcc_npm_zod.units.v4.core import visit_8d256cd501 as unit_6611531c404d
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_47c2683597 = True
    _leaf_result = None
    value_1 = state.global____npm_cache_packages_e149b34141797f1bdf_64a59593ac
    value_1 = value_1._value if not value_1._state else value_1.get()
    _leaf_result = value_1
    return _leaf_result

_linked_fn____npm_cache_packages_e149b34141797f1bdf_52c2737e0b = False
def fn____npm_cache_packages_e149b34141797f1bdf_52c2737e0b(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_52c2737e0b"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_52c2737e0b, unit_00eb3e0eb282
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_52c2737e0b:
        from pcc_npm_zod.units.v4.classic import schemas_9c70400467 as unit_00eb3e0eb282
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_52c2737e0b = True
    _leaf_result = None
    value_1 = state.global____npm_cache_packages_e149b34141797f1bdf_e2436104be
    value_1 = value_1._value if not value_1._state else value_1.get()
    _leaf_result = value_1
    return _leaf_result

_linked_fn____npm_cache_packages_e149b34141797f1bdf_46903df12b = False
def fn____npm_cache_packages_e149b34141797f1bdf_46903df12b(state, local_t2p_l10_bfb1783f2d_0, local_t2p_l11_3de17e38ad_1, local_t2p_l12_ce5cecb714_2, local_t2p_l13_7c5e0b83ce_3, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_46903df12b"
    if not _by_value:
        local_t2p_l13_7c5e0b83ce_3 = local_t2p_l13_7c5e0b83ce_3._value if not local_t2p_l13_7c5e0b83ce_3._state else local_t2p_l13_7c5e0b83ce_3.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_46903df12b, unit_51fda80c043a, unit_7b3fe7ddb961, unit_ac2a4879f67a, unit_d79bc5f7d0bd
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_46903df12b:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_46903df12b = True
    try:
        value_5 = local_t2p_l13_7c5e0b83ce_3
        local_t2p_l14_1e0578a88a_5 = value_5
        value_7 = local_t2p_l14_1e0578a88a_5
        value_8 = "partial"
        value_9 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_8,))
        value_10 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_7, value_9, True)
        local_t2p_l15_c11a0aeb31_10 = value_10
        value_12 = local_t2p_l14_1e0578a88a_5
        value_13 = local_t2p_l15_c11a0aeb31_10
        value_14 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_12, value_13, True)
        local_t2p_l16_0ee134e0ea_14 = value_14
        value_16 = local_t2p_l16_0ee134e0ea_14
        value_17 = local_t2p_l14_1e0578a88a_5
        value_18 = local_t2p_l15_c11a0aeb31_10
        value_19 = _Vector([], 0)
        local_t2p_l17_abcbcd630c_19 = _Cell(value_19)
        value_21 = local_t2p_l17_abcbcd630c_19
        value_22 = value_21
        value_23 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_16, value_17, value_18, value_22, True)
        value_24 = value_23
        return value_24
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_9087639318 = False
def fn____npm_cache_packages_e149b34141797f1bdf_9087639318(state, local_t2p_l18_8601e4b9fd_0, local_t2p_l19_4c1a73dcb3_1, local_t2p_l20_414de710bd_2, local_t2p_l21_5df930dc86_3, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_9087639318"
    if not _by_value:
        local_t2p_l18_8601e4b9fd_0 = local_t2p_l18_8601e4b9fd_0._value if not local_t2p_l18_8601e4b9fd_0._state else local_t2p_l18_8601e4b9fd_0.get()
        local_t2p_l19_4c1a73dcb3_1 = local_t2p_l19_4c1a73dcb3_1._value if not local_t2p_l19_4c1a73dcb3_1._state else local_t2p_l19_4c1a73dcb3_1.get()
        local_t2p_l21_5df930dc86_3 = local_t2p_l21_5df930dc86_3._value if not local_t2p_l21_5df930dc86_3._state else local_t2p_l21_5df930dc86_3.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_9087639318, unit_51fda80c043a
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_9087639318:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_9087639318 = True
    try:
        value_5 = local_t2p_l21_5df930dc86_3
        value_6 = _Cell(value_5)
        value_7 = local_t2p_l18_8601e4b9fd_0
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l19_4c1a73dcb3_1
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l21_5df930dc86_3
        value_12 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_11, 0.0, True)
        value_13 = fn____npm_cache_packages_e149b34141797f1bdf_46903df12b(state, value_6, value_8, value_10, value_12, True)
        return value_13
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_ebcc65bafd = False
def fn____npm_cache_packages_e149b34141797f1bdf_ebcc65bafd(state, local_t2p_l22_ac72df1520_0, local_t2p_l23_70c7383ef8_1, local_t2p_l24_80c640f929_2, local_t2p_l25_e68f9c066f_3, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_ebcc65bafd"
    if not _by_value:
        local_t2p_l25_e68f9c066f_3 = local_t2p_l25_e68f9c066f_3._value if not local_t2p_l25_e68f9c066f_3._state else local_t2p_l25_e68f9c066f_3.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_ebcc65bafd, unit_00eb3e0eb282, unit_51fda80c043a, unit_5f1acd6a945c, unit_7b3fe7ddb961, unit_9cf40e83cb9a, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_c5fed1039dd5, unit_d79bc5f7d0bd, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_ebcc65bafd:
        from pcc_npm_zod.units.v4.classic import schemas_9c70400467 as unit_00eb3e0eb282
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
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_ebcc65bafd = True
    try:
        value_5 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "def", False, True)
        local_t2p_l26_3953cfda15_5 = value_5
        value_7 = local_t2p_l26_3953cfda15_5
        value_8 = local_t2p_l25_e68f9c066f_3
        value_9 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_8, "_zod", True)
        value_10 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_9, "def", True)
        value_11 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_7, value_10, True)
        value_12 = local_t2p_l26_3953cfda15_5
        value_13 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_12, True)
        value_14 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_13, "discriminator", True)
        value_15 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "undefined", True, True)
        value_16 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_14, value_15, True)
        value_17 = value_16
        value_18 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_17,))
        value_19 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_18, True)
        if value_19:
            value_21 = local_t2p_l25_e68f9c066f_3
            value_20 = value_21
        else:
            value_22 = state.global____npm_cache_packages_e149b34141797f1bdf_e2436104be
            value_22 = value_22._value if not value_22._state else value_22.get()
            value_23 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleGetName_7e1a8f3bbb(state, value_22, True)
            local_t2p_l27_bbe1d21ecf_23 = value_23
            value_25 = local_t2p_l27_bbe1d21ecf_23
            value_26 = "union"
            value_27 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_26,))
            value_28 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_25, value_27, True)
            local_t2p_l28_fa5f01525c_28 = value_28
            value_30 = local_t2p_l27_bbe1d21ecf_23
            value_31 = local_t2p_l28_fa5f01525c_28
            value_32 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_30, value_31, True)
            local_t2p_l29_4c5d1997b2_32 = value_32
            value_34 = local_t2p_l29_4c5d1997b2_32
            value_35 = local_t2p_l27_bbe1d21ecf_23
            value_36 = local_t2p_l28_fa5f01525c_28
            value_37 = local_t2p_l26_3953cfda15_5
            value_38 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_37, True)
            value_39 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_38, "options", True)
            value_40 = _Cell(value_39)
            value_41 = _Vector([value_40], 1)
            local_t2p_l30_f4b3324412_41 = _Cell(value_41)
            value_43 = local_t2p_l30_f4b3324412_41
            value_44 = value_43
            value_45 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_34, value_35, value_36, value_44, True)
            value_46 = value_45
            value_20 = value_46
        return value_20
        value_47 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_47
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_659b7ca75e = False
def fn____npm_cache_packages_e149b34141797f1bdf_659b7ca75e(state, local_t2p_l31_c45a39a612_0, local_t2p_l32_adacdc6612_1, local_t2p_l33_2273933e52_2, local_t2p_l34_ff37ecc8ca_3, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_659b7ca75e"
    if not _by_value:
        local_t2p_l31_c45a39a612_0 = local_t2p_l31_c45a39a612_0._value if not local_t2p_l31_c45a39a612_0._state else local_t2p_l31_c45a39a612_0.get()
        local_t2p_l32_adacdc6612_1 = local_t2p_l32_adacdc6612_1._value if not local_t2p_l32_adacdc6612_1._state else local_t2p_l32_adacdc6612_1.get()
        local_t2p_l34_ff37ecc8ca_3 = local_t2p_l34_ff37ecc8ca_3._value if not local_t2p_l34_ff37ecc8ca_3._state else local_t2p_l34_ff37ecc8ca_3.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_659b7ca75e, unit_51fda80c043a
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_659b7ca75e:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_659b7ca75e = True
    try:
        value_5 = local_t2p_l34_ff37ecc8ca_3
        value_6 = _Cell(value_5)
        value_7 = local_t2p_l31_c45a39a612_0
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l32_adacdc6612_1
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l34_ff37ecc8ca_3
        value_12 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_11, 0.0, True)
        value_13 = fn____npm_cache_packages_e149b34141797f1bdf_ebcc65bafd(state, value_6, value_8, value_10, value_12, True)
        return value_13
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_8e5c9c065f = False
def fn____npm_cache_packages_e149b34141797f1bdf_8e5c9c065f(state, local_t2p_l35_b2aa569bbd_0, local_t2p_l36_817f2a98e4_1, local_t2p_l37_91a9f6584d_2, local_t2p_l38_1ba6fabe56_3, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_8e5c9c065f"
    if not _by_value:
        local_t2p_l35_b2aa569bbd_0 = local_t2p_l35_b2aa569bbd_0._value if not local_t2p_l35_b2aa569bbd_0._state else local_t2p_l35_b2aa569bbd_0.get()
        local_t2p_l36_817f2a98e4_1 = local_t2p_l36_817f2a98e4_1._value if not local_t2p_l36_817f2a98e4_1._state else local_t2p_l36_817f2a98e4_1.get()
        local_t2p_l38_1ba6fabe56_3 = local_t2p_l38_1ba6fabe56_3._value if not local_t2p_l38_1ba6fabe56_3._state else local_t2p_l38_1ba6fabe56_3.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_8e5c9c065f, unit_51fda80c043a
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_8e5c9c065f:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_8e5c9c065f = True
    try:
        value_5 = local_t2p_l36_817f2a98e4_1
        value_6 = _Cell(value_5)
        value_7 = local_t2p_l38_1ba6fabe56_3
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l35_b2aa569bbd_0
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l38_1ba6fabe56_3
        value_12 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_11, 0.0, True)
        value_13 = fn____npm_cache_packages_e149b34141797f1bdf_b61dc2c70d(state, value_6, value_8, value_10, value_12, True)
        return value_13
        return None
    except _Return as returned:
        return returned.value

def fn____npm_cache_packages_e149b34141797f1bdf_9b857d5fc2(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_9b857d5fc2"
    _leaf_result = None
    value_1 = state.global____npm_cache_packages_e149b34141797f1bdf_588880bf78
    value_1 = value_1._value if not value_1._state else value_1.get()
    _leaf_result = value_1
    return _leaf_result

_linked_fn____npm_cache_packages_e149b34141797f1bdf_6fe7cc8387 = False
def fn____npm_cache_packages_e149b34141797f1bdf_6fe7cc8387(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_6fe7cc8387"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_6fe7cc8387, unit_73e301235121
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_6fe7cc8387:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_6fe7cc8387 = True
    try:
        def value_1():
            def invoke(argument0, argument1, argument2, argument3):
                return fn____npm_cache_packages_e149b34141797f1bdf_8e5c9c065f(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
            def clone():
                return value_1()
            return _Function(fn____npm_cache_packages_e149b34141797f1bdf_8e5c9c065f, invoke, clone, state._function_code(fn____npm_cache_packages_e149b34141797f1bdf_8e5c9c065f), (state, ))
        value_2 = value_1()
        value_3 = unit_73e301235121.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_4417b5a705(state, "___npm_cache_packages_e149b34141797f1bdf7181e56e30667a353ec3e85b0e7585c78692f24071ee73c11dc3b64aa3dba401bcb276dd83e5ec7b8a5179f47df2182316020c088fd484_package_v4_classic_deep_partial_js:188", "deepPartial", 1.0, "function deepPartial(schema) {\n    return visit(schema, {\n        object: (s) => s.partial(),\n        // Every partialed option now admits `undefined`, which the constructor rejects as a duplicate.\n        union: (s) => {\n            const def = s._zod.def;\n            return def.discriminator === undefined ? s : schemas.union(def.options);\n        },\n    });\n}", True, True, value_2, True)
        return value_3
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_7d04ad453f = False
def fn____npm_cache_packages_e149b34141797f1bdf_7d04ad453f(state) -> None:
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_7d04ad453f"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_7d04ad453f, unit_5f1acd6a945c, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_7d04ad453f:
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_7d04ad453f = True
    try:
        value_1 = state.global____npm_cache_packages_e149b34141797f1bdf_588880bf78
        value_1 = value_1._value if not value_1._state else value_1.get()
        def value_2():
            def invoke():
                return fn____npm_cache_packages_e149b34141797f1bdf_bf7316d372(state)
            def clone():
                return value_2()
            return _Function(fn____npm_cache_packages_e149b34141797f1bdf_bf7316d372, invoke, clone, state._function_code(fn____npm_cache_packages_e149b34141797f1bdf_bf7316d372), (state, ))
        value_3 = value_2()
        def value_4():
            def invoke():
                return fn____npm_cache_packages_e149b34141797f1bdf_f094c41d8f(state)
            def clone():
                return value_4()
            return _Function(fn____npm_cache_packages_e149b34141797f1bdf_f094c41d8f, invoke, clone, state._function_code(fn____npm_cache_packages_e149b34141797f1bdf_f094c41d8f), (state, ))
        value_5 = value_4()
        value_6 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleConfigure_4875__aba4a9a57c(state, value_1, value_3, value_5, True)
        value_7 = state.global____npm_cache_packages_e149b34141797f1bdf_588880bf78
        value_7 = value_7._value if not value_7._state else value_7.get()
        def value_8():
            def invoke():
                return fn____npm_cache_packages_e149b34141797f1bdf_10893260ba(state)
            def clone():
                return value_8()
            return _Function(fn____npm_cache_packages_e149b34141797f1bdf_10893260ba, invoke, clone, state._function_code(fn____npm_cache_packages_e149b34141797f1bdf_10893260ba), (state, ))
        value_9 = value_8()
        def value_10():
            def invoke():
                return fn____npm_cache_packages_e149b34141797f1bdf_8a2b7ec5b9(state)
            def clone():
                return value_10()
            return _Function(fn____npm_cache_packages_e149b34141797f1bdf_8a2b7ec5b9, invoke, clone, state._function_code(fn____npm_cache_packages_e149b34141797f1bdf_8a2b7ec5b9), (state, ))
        value_11 = value_10()
        value_12 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleExports_e8b085077c(state, value_7, value_9, value_11, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_991d848812 = False
def fn____npm_cache_packages_e149b34141797f1bdf_991d848812(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_991d848812"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_991d848812, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_991d848812:
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_991d848812 = True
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

def fn____npm_cache_packages_e149b34141797f1bdf_5a085d1d19(state) -> None:
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_5a085d1d19"
    try:
        value_1 = fn____npm_cache_packages_e149b34141797f1bdf_7d04ad453f(state)
        return value_1
        return None
    except _Return as returned:
        return returned.value
