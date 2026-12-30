# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_npm_zod._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _leave, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_npm_zod import _values as _storage
_linked_fn____npm_cache_packages_e149b34141797f1bdf_a71ff3419f = False
def fn____npm_cache_packages_e149b34141797f1bdf_a71ff3419f(state, local_t2p_l217_b4ca42f6f8_0, local_t2p_l218_d0778f7314_1, local_t2p_l219_02df5149c4_2, _by_value=False) -> None:
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_a71ff3419f"
    if not _by_value:
        local_t2p_l217_b4ca42f6f8_0 = local_t2p_l217_b4ca42f6f8_0._value if not local_t2p_l217_b4ca42f6f8_0._state else local_t2p_l217_b4ca42f6f8_0.get()
        local_t2p_l218_d0778f7314_1 = local_t2p_l218_d0778f7314_1._value if not local_t2p_l218_d0778f7314_1._state else local_t2p_l218_d0778f7314_1.get()
        local_t2p_l219_02df5149c4_2 = local_t2p_l219_02df5149c4_2._value if not local_t2p_l219_02df5149c4_2._state else local_t2p_l219_02df5149c4_2.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_a71ff3419f, unit_232313f05355, unit_2bd129bcdd53, unit_51fda80c043a, unit_7b3fe7ddb961, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_d79bc5f7d0bd
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_a71ff3419f:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_npm_zod.units.v4.core.parse_3bee6becd9.functions import part_e as unit_2bd129bcdd53
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_a71ff3419f = True
    try:
        value_4 = local_t2p_l219_02df5149c4_2
        value_5 = local_t2p_l219_02df5149c4_2
        value_6 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_7238____71252ce387(state, value_5, "schema_1074", True)
        value_7 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_6, "_zod", True)
        local_t2p_l220_e44eb8cb0e_7 = value_7
        value_9 = local_t2p_l220_e44eb8cb0e_7
        value_10 = "run"
        value_11 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_10,))
        value_12 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_9, value_11, True)
        local_t2p_l221_d6c300ab65_12 = value_12
        value_14 = local_t2p_l220_e44eb8cb0e_7
        value_15 = local_t2p_l221_d6c300ab65_12
        value_16 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_14, value_15, True)
        local_t2p_l222_6f0d581dde_16 = value_16
        value_18 = local_t2p_l222_6f0d581dde_16
        value_19 = local_t2p_l220_e44eb8cb0e_7
        value_20 = local_t2p_l221_d6c300ab65_12
        value_21 = unit_232313f05355.fn_t2p_rt_core_ts_jsObjectNew_21134____b62172c965(state)
        local_t2p_l223_5ab93ccfa9_21 = value_21
        value_23 = local_t2p_l223_5ab93ccfa9_21
        value_24 = local_t2p_l219_02df5149c4_2
        value_25 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_7238____71252ce387(state, value_24, "value_1082", True)
        value_26 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_23, "value", value_25, True)
        value_27 = local_t2p_l223_5ab93ccfa9_21
        value_28 = _Vector([], 0)
        local_t2p_l224_cf6aece5de_28 = _Cell(value_28)
        value_30 = local_t2p_l224_cf6aece5de_28
        value_31 = value_30
        value_32 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArrayNew_64670____2ea65cc3ef(state, value_31, True)
        value_33 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_27, "issues", value_32, True)
        value_34 = local_t2p_l223_5ab93ccfa9_21
        value_35 = value_34
        value_36 = _Cell(value_35)
        value_37 = local_t2p_l219_02df5149c4_2
        value_38 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_7238____71252ce387(state, value_37, "ctx_1122", True)
        value_39 = _Cell(value_38)
        value_40 = _Vector([value_36, value_39], 2)
        local_t2p_l225_a8efe57cb0_40 = _Cell(value_40)
        value_42 = local_t2p_l225_a8efe57cb0_40
        value_43 = value_42
        value_44 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_18, value_19, value_20, value_43, True)
        value_45 = value_44
        value_46 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncSetValue_8875____c00cfb70de(state, value_4, value_45, True)
        value_47 = local_t2p_l219_02df5149c4_2
        value_48 = local_t2p_l217_b4ca42f6f8_0
        value_49 = _Cell(value_48)
        value_50 = local_t2p_l218_d0778f7314_1
        value_51 = _Cell(value_50)
        def value_52(capture0, capture1):
            def invoke(argument2):
                return unit_2bd129bcdd53.fn____npm_cache_packages_e149b34141797f1bdf_955d84ae0c(state, capture0, capture1, _Cell(argument2))
            def clone():
                value_53 = capture0._value if not capture0._state else capture0.get()
                value_54 = _storage._copy_e18b50ad06c684(value_53, True)
                value_55 = _Cell(value_54)
                value_56 = capture1._value if not capture1._state else capture1.get()
                value_57 = _Cell(value_56)
                return value_52(value_55, value_57)
            return _Function(unit_2bd129bcdd53.fn____npm_cache_packages_e149b34141797f1bdf_955d84ae0c, invoke, clone, state._function_code(unit_2bd129bcdd53.fn____npm_cache_packages_e149b34141797f1bdf_955d84ae0c), (state, capture0, capture1,))
        value_58 = value_52(value_49, value_51)
        value_59 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_47, value_58, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_4cb55b197e = False
def fn____npm_cache_packages_e149b34141797f1bdf_4cb55b197e(state, local_t2p_l313_f74b5ddcdd_0, local_t2p_l314_1c638b37ab_1, local_t2p_l315_124c45f2b1_2, local_t2p_l316_152145f1e3_3, local_t2p_l317_421895d534_4, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_4cb55b197e"
    if not _by_value:
        local_t2p_l313_f74b5ddcdd_0 = local_t2p_l313_f74b5ddcdd_0._value if not local_t2p_l313_f74b5ddcdd_0._state else local_t2p_l313_f74b5ddcdd_0.get()
        local_t2p_l317_421895d534_4 = local_t2p_l317_421895d534_4._value if not local_t2p_l317_421895d534_4._state else local_t2p_l317_421895d534_4.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_4cb55b197e, unit_05c5b9600a1d, unit_27fa1200fdb8, unit_51fda80c043a, unit_5f1acd6a945c, unit_7b3fe7ddb961, unit_ac2a4879f67a, unit_d79bc5f7d0bd
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_4cb55b197e:
        from pcc_npm_zod.units.v4.core import core_16267fbb1d as unit_05c5b9600a1d
        from pcc_npm_zod.units.v4.core import util_ddfb7f8cc2 as unit_27fa1200fdb8
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_4cb55b197e = True
    try:
        value_6 = state.global____npm_cache_packages_e149b34141797f1bdf_c2a4b062bd
        value_6 = value_6._value if not value_6._state else value_6.get()
        value_7 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleGetName_7e1a8f3bbb(state, value_6, True)
        local_t2p_l318_9016ab678c_7 = value_7
        value_9 = local_t2p_l318_9016ab678c_7
        value_10 = "finalizeIssue"
        value_11 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_10,))
        value_12 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_9, value_11, True)
        local_t2p_l319_55f9447d0a_12 = value_12
        value_14 = local_t2p_l318_9016ab678c_7
        value_15 = local_t2p_l319_55f9447d0a_12
        value_16 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_14, value_15, True)
        local_t2p_l320_011cf9de93_16 = value_16
        value_18 = local_t2p_l320_011cf9de93_16
        value_19 = local_t2p_l318_9016ab678c_7
        value_20 = local_t2p_l319_55f9447d0a_12
        value_21 = local_t2p_l317_421895d534_4
        value_22 = _Cell(value_21)
        value_23 = local_t2p_l313_f74b5ddcdd_0
        if value_23 is None:
            raise PortableFault(1, None)
        value_24 = value_23._value if not value_23._state else value_23.get()
        value_25 = _Cell(value_24)
        value_26 = state.global____npm_cache_packages_e149b34141797f1bdf_63a5eda812
        value_26 = value_26._value if not value_26._state else value_26.get()
        value_27 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleGetName_7e1a8f3bbb(state, value_26, True)
        local_t2p_l321_fbd27d887b_27 = value_27
        value_29 = local_t2p_l321_fbd27d887b_27
        value_30 = "config"
        value_31 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_30,))
        value_32 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_29, value_31, True)
        local_t2p_l322_de35ee4485_32 = value_32
        value_34 = local_t2p_l321_fbd27d887b_27
        value_35 = local_t2p_l322_de35ee4485_32
        value_36 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_34, value_35, True)
        local_t2p_l323_ed570822ba_36 = value_36
        value_38 = local_t2p_l323_ed570822ba_36
        value_39 = local_t2p_l321_fbd27d887b_27
        value_40 = local_t2p_l322_de35ee4485_32
        value_41 = _Vector([], 0)
        local_t2p_l324_b4cf9a5979_41 = _Cell(value_41)
        value_43 = local_t2p_l324_b4cf9a5979_41
        value_44 = value_43
        value_45 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_38, value_39, value_40, value_44, True)
        value_46 = value_45
        value_47 = _Cell(value_46)
        value_48 = _Vector([value_22, value_25, value_47], 3)
        local_t2p_l325_70cef00322_48 = _Cell(value_48)
        value_50 = local_t2p_l325_70cef00322_48
        value_51 = value_50
        value_52 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_18, value_19, value_20, value_51, True)
        value_53 = value_52
        return value_53
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_b8f6305fcb = False
def fn____npm_cache_packages_e149b34141797f1bdf_b8f6305fcb(state, local_t2p_l355_f589554cb5_0, local_t2p_l356_bd67c8ae33_1, local_t2p_l357_942e417ea2_2, local_t2p_l358_0a0b7adb78_3, local_t2p_l359_4d42653e51_4, local_t2p_l360_0fb3d2e78f_5, local_t2p_l361_5f6d7b4964_6, local_t2p_l362_879b73cb89_7, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_b8f6305fcb"
    if not _by_value:
        local_t2p_l355_f589554cb5_0 = local_t2p_l355_f589554cb5_0._value if not local_t2p_l355_f589554cb5_0._state else local_t2p_l355_f589554cb5_0.get()
        local_t2p_l356_bd67c8ae33_1 = local_t2p_l356_bd67c8ae33_1._value if not local_t2p_l356_bd67c8ae33_1._state else local_t2p_l356_bd67c8ae33_1.get()
        local_t2p_l357_942e417ea2_2 = local_t2p_l357_942e417ea2_2._value if not local_t2p_l357_942e417ea2_2._state else local_t2p_l357_942e417ea2_2.get()
        local_t2p_l362_879b73cb89_7 = local_t2p_l362_879b73cb89_7._value if not local_t2p_l362_879b73cb89_7._state else local_t2p_l362_879b73cb89_7.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_b8f6305fcb, unit_9cf40e83cb9a, unit_a28d0c353178, unit_d79bc5f7d0bd
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_b8f6305fcb:
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_b8f6305fcb = True
    try:
        value_9 = local_t2p_l362_879b73cb89_7
        local_t2p_l363_609a962c3d_9 = value_9
        value_11 = local_t2p_l357_942e417ea2_2
        value_12 = local_t2p_l363_609a962c3d_9
        value_13 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_11, value_12, True)
        value_14 = local_t2p_l363_609a962c3d_9
        value_15 = value_14
        value_16 = value_15
        value_17 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "undefined", True, True)
        local_t2p_l364_986e6144f4_17 = value_17
        value_19 = local_t2p_l355_f589554cb5_0
        value_20 = local_t2p_l364_986e6144f4_17
        if value_19 is None:
            raise PortableFault(1, None)
        value_19._value = value_20
        value_19._state = 0
        value_21 = local_t2p_l364_986e6144f4_17
        value_22 = value_21
        value_23 = value_22
        value_24 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "undefined", True, True)
        local_t2p_l365_dc11485d25_24 = value_24
        value_26 = local_t2p_l356_bd67c8ae33_1
        value_27 = local_t2p_l365_dc11485d25_24
        if value_26 is None:
            raise PortableFault(1, None)
        value_26._value = value_27
        value_26._state = 0
        value_28 = local_t2p_l365_dc11485d25_24
        value_29 = value_28
        value_30 = value_29
        value_31 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_31
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_670d20a8e0 = False
def fn____npm_cache_packages_e149b34141797f1bdf_670d20a8e0(state, local_t2p_l392_0156687b58_0, local_t2p_l393_684f42a4bb_1, _by_value=False) -> None:
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_670d20a8e0"
    if not _by_value:
        local_t2p_l392_0156687b58_0 = local_t2p_l392_0156687b58_0._value if not local_t2p_l392_0156687b58_0._state else local_t2p_l392_0156687b58_0.get()
        local_t2p_l393_684f42a4bb_1 = local_t2p_l393_684f42a4bb_1._value if not local_t2p_l393_684f42a4bb_1._state else local_t2p_l393_684f42a4bb_1.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_670d20a8e0, unit_02428befb117, unit_a28d0c353178
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_670d20a8e0:
        from pcc_npm_zod.units.v4.core.parse_3bee6becd9.functions import part_a as unit_02428befb117
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_670d20a8e0 = True
    try:
        value_3 = local_t2p_l393_684f42a4bb_1
        value_4 = local_t2p_l393_684f42a4bb_1
        value_5 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncValue_8697____add93f7c70(state, value_4, True)
        value_6 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncInitialize_6860___c134219cba(state, value_3, "result_3437", value_5, True)
        value_7 = local_t2p_l393_684f42a4bb_1
        value_8 = local_t2p_l392_0156687b58_0
        value_9 = _Cell(value_8)
        def value_10(capture0):
            def invoke(argument1):
                return unit_02428befb117.fn____npm_cache_packages_e149b34141797f1bdf_dc32bd1495(state, capture0, _Cell(argument1))
            def clone():
                value_11 = capture0._value if not capture0._state else capture0.get()
                value_12 = _storage._copy_e18b50ad06c684(value_11, True)
                value_13 = _Cell(value_12)
                return value_10(value_13)
            return _Function(unit_02428befb117.fn____npm_cache_packages_e149b34141797f1bdf_dc32bd1495, invoke, clone, state._function_code(unit_02428befb117.fn____npm_cache_packages_e149b34141797f1bdf_dc32bd1495), (state, capture0,))
        value_14 = value_10(value_9)
        value_15 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_7, value_14, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_042e2aa9ba = False
def fn____npm_cache_packages_e149b34141797f1bdf_042e2aa9ba(state, local_t2p_l404_5f22ac6c13_0, local_t2p_l405_1e5446f27f_1, _by_value=False) -> None:
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_042e2aa9ba"
    if not _by_value:
        local_t2p_l404_5f22ac6c13_0 = local_t2p_l404_5f22ac6c13_0._value if not local_t2p_l404_5f22ac6c13_0._state else local_t2p_l404_5f22ac6c13_0.get()
        local_t2p_l405_1e5446f27f_1 = local_t2p_l405_1e5446f27f_1._value if not local_t2p_l405_1e5446f27f_1._state else local_t2p_l405_1e5446f27f_1.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_042e2aa9ba, unit_232313f05355, unit_64e3f6c26f55, unit_7b3fe7ddb961, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_d79bc5f7d0bd
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_042e2aa9ba:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_npm_zod.units.v4.core.parse_3bee6becd9.functions import part_d as unit_64e3f6c26f55
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_042e2aa9ba = True
    try:
        value_3 = local_t2p_l405_1e5446f27f_1
        value_4 = local_t2p_l405_1e5446f27f_1
        value_5 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_7238____71252ce387(state, value_4, "_ctx_3351", True)
        value_6 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_5, True)
        if value_6:
            value_8 = unit_232313f05355.fn_t2p_rt_core_ts_jsObjectNew_21134____b62172c965(state)
            local_t2p_l406_d8306e591d_8 = value_8
            value_10 = local_t2p_l406_d8306e591d_8
            value_11 = local_t2p_l405_1e5446f27f_1
            value_12 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_7238____71252ce387(state, value_11, "_ctx_3351", True)
            value_13 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsCopyDataProperties_3963_61de14c367(state, value_10, value_12, True)
            value_14 = local_t2p_l406_d8306e591d_8
            value_15 = True
            value_16 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_15,))
            value_17 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_14, "async", value_16, True)
            value_18 = local_t2p_l406_d8306e591d_8
            value_19 = value_18
            value_7 = value_19
        else:
            value_20 = unit_232313f05355.fn_t2p_rt_core_ts_jsObjectNew_21134____b62172c965(state)
            local_t2p_l407_abe4c55afc_20 = value_20
            value_22 = local_t2p_l407_abe4c55afc_20
            value_23 = True
            value_24 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_23,))
            value_25 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_22, "async", value_24, True)
            value_26 = local_t2p_l407_abe4c55afc_20
            value_27 = value_26
            value_7 = value_27
        value_28 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncSetValue_8875____c00cfb70de(state, value_3, value_7, True)
        value_29 = local_t2p_l405_1e5446f27f_1
        value_30 = local_t2p_l404_5f22ac6c13_0
        value_31 = _Cell(value_30)
        def value_32(capture0):
            def invoke(argument1):
                return unit_64e3f6c26f55.fn____npm_cache_packages_e149b34141797f1bdf_83749890e3(state, capture0, _Cell(argument1))
            def clone():
                value_33 = capture0._value if not capture0._state else capture0.get()
                value_34 = _storage._copy_e18b50ad06c684(value_33, True)
                value_35 = _Cell(value_34)
                return value_32(value_35)
            return _Function(unit_64e3f6c26f55.fn____npm_cache_packages_e149b34141797f1bdf_83749890e3, invoke, clone, state._function_code(unit_64e3f6c26f55.fn____npm_cache_packages_e149b34141797f1bdf_83749890e3), (state, capture0,))
        value_36 = value_32(value_31)
        value_37 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_29, value_36, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_7bca2fce23 = False
def fn____npm_cache_packages_e149b34141797f1bdf_7bca2fce23(state, local_t2p_l408_0278637f05_0, local_t2p_l409_9f61996219_1, _by_value=False) -> None:
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_7bca2fce23"
    if not _by_value:
        local_t2p_l408_0278637f05_0 = local_t2p_l408_0278637f05_0._value if not local_t2p_l408_0278637f05_0._state else local_t2p_l408_0278637f05_0.get()
        local_t2p_l409_9f61996219_1 = local_t2p_l409_9f61996219_1._value if not local_t2p_l409_9f61996219_1._state else local_t2p_l409_9f61996219_1.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_7bca2fce23, unit_a28d0c353178
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_7bca2fce23:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_7bca2fce23 = True
    try:
        value_3 = local_t2p_l409_9f61996219_1
        value_4 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncFresh_5308____4cc5b81616(state, value_3, "ctx_3372", "ctx", False, True)
        value_5 = local_t2p_l409_9f61996219_1
        value_6 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncFresh_5308____4cc5b81616(state, value_5, "result_3437", "result", True, True)
        value_7 = local_t2p_l409_9f61996219_1
        value_8 = local_t2p_l408_0278637f05_0
        value_9 = _Cell(value_8)
        def value_10(capture0):
            def invoke(argument1):
                return fn____npm_cache_packages_e149b34141797f1bdf_042e2aa9ba(state, capture0, _Cell(argument1))
            def clone():
                value_11 = capture0._value if not capture0._state else capture0.get()
                value_12 = _storage._copy_e18b50ad06c684(value_11, True)
                value_13 = _Cell(value_12)
                return value_10(value_13)
            return _Function(fn____npm_cache_packages_e149b34141797f1bdf_042e2aa9ba, invoke, clone, state._function_code(fn____npm_cache_packages_e149b34141797f1bdf_042e2aa9ba), (state, capture0,))
        value_14 = value_10(value_9)
        value_15 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_7, value_14, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_63976487d0 = False
def fn____npm_cache_packages_e149b34141797f1bdf_63976487d0(state, local_t2p_l459_f025a8fe43_0, _by_value=False) -> None:
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_63976487d0"
    if not _by_value:
        local_t2p_l459_f025a8fe43_0 = local_t2p_l459_f025a8fe43_0._value if not local_t2p_l459_f025a8fe43_0._state else local_t2p_l459_f025a8fe43_0.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_63976487d0, unit_02428befb117, unit_a28d0c353178
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_63976487d0:
        from pcc_npm_zod.units.v4.core.parse_3bee6becd9.functions import part_a as unit_02428befb117
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_63976487d0 = True
    try:
        value_2 = local_t2p_l459_f025a8fe43_0
        value_3 = local_t2p_l459_f025a8fe43_0
        value_4 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_7238____71252ce387(state, value_3, "result_5711", True)
        value_5 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncSetValue_8875____c00cfb70de(state, value_2, value_4, True)
        value_6 = local_t2p_l459_f025a8fe43_0
        def value_7():
            def invoke(argument0):
                return unit_02428befb117.fn____npm_cache_packages_e149b34141797f1bdf_e81296a14f(state, _Cell(argument0))
            def clone():
                return value_7()
            return _Function(unit_02428befb117.fn____npm_cache_packages_e149b34141797f1bdf_e81296a14f, invoke, clone, state._function_code(unit_02428befb117.fn____npm_cache_packages_e149b34141797f1bdf_e81296a14f), (state, ))
        value_8 = value_7()
        value_9 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_6, value_8, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_3e46219734 = False
def fn____npm_cache_packages_e149b34141797f1bdf_3e46219734(state, local_t2p_l471_c83676c4ec_0, _by_value=False) -> None:
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_3e46219734"
    if not _by_value:
        local_t2p_l471_c83676c4ec_0 = local_t2p_l471_c83676c4ec_0._value if not local_t2p_l471_c83676c4ec_0._state else local_t2p_l471_c83676c4ec_0.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_3e46219734, unit_232313f05355, unit_7b3fe7ddb961, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_ca6ee9c8fcbb, unit_d79bc5f7d0bd
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_3e46219734:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_npm_zod.units.v4.core.parse_3bee6becd9.functions import part_c as unit_ca6ee9c8fcbb
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_3e46219734 = True
    try:
        value_2 = local_t2p_l471_c83676c4ec_0
        value_3 = local_t2p_l471_c83676c4ec_0
        value_4 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_7238____71252ce387(state, value_3, "_ctx_5573", True)
        value_5 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_4, True)
        if value_5:
            value_7 = unit_232313f05355.fn_t2p_rt_core_ts_jsObjectNew_21134____b62172c965(state)
            local_t2p_l472_0e053d156a_7 = value_7
            value_9 = local_t2p_l472_0e053d156a_7
            value_10 = local_t2p_l471_c83676c4ec_0
            value_11 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_7238____71252ce387(state, value_10, "_ctx_5573", True)
            value_12 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsCopyDataProperties_3963_61de14c367(state, value_9, value_11, True)
            value_13 = local_t2p_l472_0e053d156a_7
            value_14 = True
            value_15 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_14,))
            value_16 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_13, "async", value_15, True)
            value_17 = local_t2p_l472_0e053d156a_7
            value_18 = True
            value_19 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_18,))
            value_20 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_17, "abortEarly", value_19, True)
            value_21 = local_t2p_l472_0e053d156a_7
            value_22 = value_21
            value_6 = value_22
        else:
            value_23 = unit_232313f05355.fn_t2p_rt_core_ts_jsObjectNew_21134____b62172c965(state)
            local_t2p_l473_c953517ffb_23 = value_23
            value_25 = local_t2p_l473_c953517ffb_23
            value_26 = True
            value_27 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_26,))
            value_28 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_25, "async", value_27, True)
            value_29 = local_t2p_l473_c953517ffb_23
            value_30 = True
            value_31 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_30,))
            value_32 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_29, "abortEarly", value_31, True)
            value_33 = local_t2p_l473_c953517ffb_23
            value_34 = value_33
            value_6 = value_34
        value_35 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncSetValue_8875____c00cfb70de(state, value_2, value_6, True)
        value_36 = local_t2p_l471_c83676c4ec_0
        def value_37():
            def invoke(argument0):
                return unit_ca6ee9c8fcbb.fn____npm_cache_packages_e149b34141797f1bdf_7b2e665033(state, _Cell(argument0))
            def clone():
                return value_37()
            return _Function(unit_ca6ee9c8fcbb.fn____npm_cache_packages_e149b34141797f1bdf_7b2e665033, invoke, clone, state._function_code(unit_ca6ee9c8fcbb.fn____npm_cache_packages_e149b34141797f1bdf_7b2e665033), (state, ))
        value_38 = value_37()
        value_39 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_36, value_38, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_fd23965f65 = False
def fn____npm_cache_packages_e149b34141797f1bdf_fd23965f65(state, local_t2p_l476_ffeb3cef7b_0, _by_value=False) -> None:
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_fd23965f65"
    if not _by_value:
        local_t2p_l476_ffeb3cef7b_0 = local_t2p_l476_ffeb3cef7b_0._value if not local_t2p_l476_ffeb3cef7b_0._state else local_t2p_l476_ffeb3cef7b_0.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_fd23965f65, unit_5c9e608c7107, unit_a28d0c353178
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_fd23965f65:
        from pcc_npm_zod.units.v4.core.parse_3bee6becd9.functions import part_5 as unit_5c9e608c7107
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_fd23965f65 = True
    try:
        value_2 = local_t2p_l476_ffeb3cef7b_0
        value_3 = local_t2p_l476_ffeb3cef7b_0
        value_4 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_7238____71252ce387(state, value_3, "@t2:async:5573:5577:parameterInput", True)
        value_5 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncSetValue_8875____c00cfb70de(state, value_2, value_4, True)
        value_6 = local_t2p_l476_ffeb3cef7b_0
        def value_7():
            def invoke(argument0):
                return unit_5c9e608c7107.fn____npm_cache_packages_e149b34141797f1bdf_149d271fa3(state, _Cell(argument0))
            def clone():
                return value_7()
            return _Function(unit_5c9e608c7107.fn____npm_cache_packages_e149b34141797f1bdf_149d271fa3, invoke, clone, state._function_code(unit_5c9e608c7107.fn____npm_cache_packages_e149b34141797f1bdf_149d271fa3), (state, ))
        value_8 = value_7()
        value_9 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_6, value_8, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_75ad509b0e = False
def fn____npm_cache_packages_e149b34141797f1bdf_75ad509b0e(state, local_t2p_l480_3616a0eccc_0, _by_value=False) -> None:
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_75ad509b0e"
    if not _by_value:
        local_t2p_l480_3616a0eccc_0 = local_t2p_l480_3616a0eccc_0._value if not local_t2p_l480_3616a0eccc_0._state else local_t2p_l480_3616a0eccc_0.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_75ad509b0e, unit_0260a531f05d, unit_a28d0c353178
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_75ad509b0e:
        from pcc_npm_zod.units.v4.core.parse_3bee6becd9.functions import part_9 as unit_0260a531f05d
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_75ad509b0e = True
    try:
        value_2 = local_t2p_l480_3616a0eccc_0
        value_3 = local_t2p_l480_3616a0eccc_0
        value_4 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_7238____71252ce387(state, value_3, "@t2:async:5558:5564:parameterInput", True)
        value_5 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncSetValue_8875____c00cfb70de(state, value_2, value_4, True)
        value_6 = local_t2p_l480_3616a0eccc_0
        def value_7():
            def invoke(argument0):
                return unit_0260a531f05d.fn____npm_cache_packages_e149b34141797f1bdf_20bfe3efad(state, _Cell(argument0))
            def clone():
                return value_7()
            return _Function(unit_0260a531f05d.fn____npm_cache_packages_e149b34141797f1bdf_20bfe3efad, invoke, clone, state._function_code(unit_0260a531f05d.fn____npm_cache_packages_e149b34141797f1bdf_20bfe3efad), (state, ))
        value_8 = value_7()
        value_9 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_6, value_8, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_d4d0cac0be = False
def fn____npm_cache_packages_e149b34141797f1bdf_d4d0cac0be(state, local_t2p_l562_5ff29ab6b7_0, local_t2p_l563_4270d02cdb_1, local_t2p_l564_efa1141083_2, _by_value=False) -> None:
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_d4d0cac0be"
    if not _by_value:
        local_t2p_l562_5ff29ab6b7_0 = local_t2p_l562_5ff29ab6b7_0._value if not local_t2p_l562_5ff29ab6b7_0._state else local_t2p_l562_5ff29ab6b7_0.get()
        local_t2p_l563_4270d02cdb_1 = local_t2p_l563_4270d02cdb_1._value if not local_t2p_l563_4270d02cdb_1._state else local_t2p_l563_4270d02cdb_1.get()
        local_t2p_l564_efa1141083_2 = local_t2p_l564_efa1141083_2._value if not local_t2p_l564_efa1141083_2._state else local_t2p_l564_efa1141083_2.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_d4d0cac0be, unit_2bd129bcdd53, unit_a28d0c353178
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_d4d0cac0be:
        from pcc_npm_zod.units.v4.core.parse_3bee6becd9.functions import part_e as unit_2bd129bcdd53
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_d4d0cac0be = True
    try:
        value_4 = local_t2p_l564_efa1141083_2
        value_5 = local_t2p_l564_efa1141083_2
        value_6 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncValue_8697____add93f7c70(state, value_5, True)
        value_7 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncInitialize_6860___c134219cba(state, value_4, "ctx_6682", value_6, True)
        value_8 = local_t2p_l564_efa1141083_2
        value_9 = local_t2p_l562_5ff29ab6b7_0
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l563_4270d02cdb_1
        value_12 = _Cell(value_11)
        def value_13(capture0, capture1):
            def invoke(argument2):
                return unit_2bd129bcdd53.fn____npm_cache_packages_e149b34141797f1bdf_1682b1b18b(state, capture0, capture1, _Cell(argument2))
            def clone():
                value_14 = capture0._value if not capture0._state else capture0.get()
                value_15 = _Cell(value_14)
                value_16 = capture1._value if not capture1._state else capture1.get()
                value_17 = _Cell(value_16)
                return value_13(value_15, value_17)
            return _Function(unit_2bd129bcdd53.fn____npm_cache_packages_e149b34141797f1bdf_1682b1b18b, invoke, clone, state._function_code(unit_2bd129bcdd53.fn____npm_cache_packages_e149b34141797f1bdf_1682b1b18b), (state, capture0, capture1,))
        value_18 = value_13(value_10, value_12)
        value_19 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_8, value_18, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_80badf243f = False
def fn____npm_cache_packages_e149b34141797f1bdf_80badf243f(state, local_t2p_l637_47b830c661_0, local_t2p_l638_6444e06f1d_1, local_t2p_l639_d53044111a_2, _by_value=False) -> None:
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_80badf243f"
    if not _by_value:
        local_t2p_l637_47b830c661_0 = local_t2p_l637_47b830c661_0._value if not local_t2p_l637_47b830c661_0._state else local_t2p_l637_47b830c661_0.get()
        local_t2p_l638_6444e06f1d_1 = local_t2p_l638_6444e06f1d_1._value if not local_t2p_l638_6444e06f1d_1._state else local_t2p_l638_6444e06f1d_1.get()
        local_t2p_l639_d53044111a_2 = local_t2p_l639_d53044111a_2._value if not local_t2p_l639_d53044111a_2._state else local_t2p_l639_d53044111a_2.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_80badf243f, unit_16dadfa55a66, unit_a28d0c353178
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_80badf243f:
        from pcc_npm_zod.units.v4.core.parse_3bee6becd9.functions import part_f as unit_16dadfa55a66
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_80badf243f = True
    try:
        value_4 = local_t2p_l639_d53044111a_2
        value_5 = local_t2p_l639_d53044111a_2
        value_6 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncValue_8697____add93f7c70(state, value_5, True)
        value_7 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncInitialize_6860___c134219cba(state, value_4, "_ctx_7065", value_6, True)
        value_8 = local_t2p_l639_d53044111a_2
        value_9 = local_t2p_l637_47b830c661_0
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l638_6444e06f1d_1
        value_12 = _Cell(value_11)
        def value_13(capture0, capture1):
            def invoke(argument2):
                return unit_16dadfa55a66.fn____npm_cache_packages_e149b34141797f1bdf_ba15841e72(state, capture0, capture1, _Cell(argument2))
            def clone():
                value_14 = capture0._value if not capture0._state else capture0.get()
                value_15 = _Cell(value_14)
                value_16 = capture1._value if not capture1._state else capture1.get()
                value_17 = _Cell(value_16)
                return value_13(value_15, value_17)
            return _Function(unit_16dadfa55a66.fn____npm_cache_packages_e149b34141797f1bdf_ba15841e72, invoke, clone, state._function_code(unit_16dadfa55a66.fn____npm_cache_packages_e149b34141797f1bdf_ba15841e72), (state, capture0, capture1,))
        value_18 = value_13(value_10, value_12)
        value_19 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_8, value_18, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_84d1eb2f99 = False
def fn____npm_cache_packages_e149b34141797f1bdf_84d1eb2f99(state, local_t2p_l776_8a3d472d54_0, local_t2p_l777_73013fae5a_1, _by_value=False) -> None:
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_84d1eb2f99"
    if not _by_value:
        local_t2p_l776_8a3d472d54_0 = local_t2p_l776_8a3d472d54_0._value if not local_t2p_l776_8a3d472d54_0._state else local_t2p_l776_8a3d472d54_0.get()
        local_t2p_l777_73013fae5a_1 = local_t2p_l777_73013fae5a_1._value if not local_t2p_l777_73013fae5a_1._state else local_t2p_l777_73013fae5a_1.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_84d1eb2f99, unit_16dadfa55a66, unit_a28d0c353178
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_84d1eb2f99:
        from pcc_npm_zod.units.v4.core.parse_3bee6becd9.functions import part_f as unit_16dadfa55a66
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_84d1eb2f99 = True
    try:
        value_3 = local_t2p_l777_73013fae5a_1
        value_4 = local_t2p_l777_73013fae5a_1
        value_5 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_7238____71252ce387(state, value_4, "@t2:async:8105:8110:parameterInput", True)
        value_6 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncSetValue_8875____c00cfb70de(state, value_3, value_5, True)
        value_7 = local_t2p_l777_73013fae5a_1
        value_8 = local_t2p_l776_8a3d472d54_0
        value_9 = _Cell(value_8)
        def value_10(capture0):
            def invoke(argument1):
                return unit_16dadfa55a66.fn____npm_cache_packages_e149b34141797f1bdf_217f9a0ca2(state, capture0, _Cell(argument1))
            def clone():
                value_11 = capture0._value if not capture0._state else capture0.get()
                value_12 = _storage._copy_e18b50ad06c684(value_11, True)
                value_13 = _Cell(value_12)
                return value_10(value_13)
            return _Function(unit_16dadfa55a66.fn____npm_cache_packages_e149b34141797f1bdf_217f9a0ca2, invoke, clone, state._function_code(unit_16dadfa55a66.fn____npm_cache_packages_e149b34141797f1bdf_217f9a0ca2), (state, capture0,))
        value_14 = value_10(value_9)
        value_15 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_7, value_14, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_0ee9d2c91d = False
def fn____npm_cache_packages_e149b34141797f1bdf_0ee9d2c91d(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_0ee9d2c91d"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_0ee9d2c91d, unit_b46ff0af19d6
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_0ee9d2c91d:
        from pcc_npm_zod.units.v4.core import parse_3bee6becd9 as unit_b46ff0af19d6
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_0ee9d2c91d = True
    _leaf_result = None
    value_1 = state.global____npm_cache_packages_e149b34141797f1bdf_4337d6a327
    value_1 = value_1._value if not value_1._state else value_1.get()
    _leaf_result = value_1
    return _leaf_result

_linked_fn____npm_cache_packages_e149b34141797f1bdf_db15d6042b = False
def fn____npm_cache_packages_e149b34141797f1bdf_db15d6042b(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_db15d6042b"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_db15d6042b, unit_b46ff0af19d6
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_db15d6042b:
        from pcc_npm_zod.units.v4.core import parse_3bee6becd9 as unit_b46ff0af19d6
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_db15d6042b = True
    _leaf_result = None
    value_1 = state.global____npm_cache_packages_e149b34141797f1bdf_d42da45d8f
    value_1 = value_1._value if not value_1._state else value_1.get()
    _leaf_result = value_1
    return _leaf_result

_linked_fn____npm_cache_packages_e149b34141797f1bdf_e12b1d7754 = False
def fn____npm_cache_packages_e149b34141797f1bdf_e12b1d7754(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_e12b1d7754"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_e12b1d7754, unit_b46ff0af19d6
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_e12b1d7754:
        from pcc_npm_zod.units.v4.core import parse_3bee6becd9 as unit_b46ff0af19d6
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_e12b1d7754 = True
    _leaf_result = None
    value_1 = state.global____npm_cache_packages_e149b34141797f1bdf_aa78d7cd1d
    value_1 = value_1._value if not value_1._state else value_1.get()
    _leaf_result = value_1
    return _leaf_result

_linked_fn____npm_cache_packages_e149b34141797f1bdf_787170378f = False
def fn____npm_cache_packages_e149b34141797f1bdf_787170378f(state) -> None:
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_787170378f"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_787170378f, unit_16dadfa55a66, unit_2bd129bcdd53, unit_5f1acd6a945c, unit_89ba89eaf5d5, unit_b46ff0af19d6, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_787170378f:
        from pcc_npm_zod.units.v4.core.parse_3bee6becd9.functions import part_f as unit_16dadfa55a66
        from pcc_npm_zod.units.v4.core.parse_3bee6becd9.functions import part_e as unit_2bd129bcdd53
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from pcc_npm_zod.units.v4.core.parse_3bee6becd9.functions import part_7 as unit_89ba89eaf5d5
        from pcc_npm_zod.units.v4.core import parse_3bee6becd9 as unit_b46ff0af19d6
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_787170378f = True
    try:
        value_1 = state.global____npm_cache_packages_e149b34141797f1bdf_06a3969473
        value_1 = value_1._value if not value_1._state else value_1.get()
        def value_2():
            def invoke():
                return unit_89ba89eaf5d5.fn____npm_cache_packages_e149b34141797f1bdf_a58423444e(state)
            def clone():
                return value_2()
            return _Function(unit_89ba89eaf5d5.fn____npm_cache_packages_e149b34141797f1bdf_a58423444e, invoke, clone, state._function_code(unit_89ba89eaf5d5.fn____npm_cache_packages_e149b34141797f1bdf_a58423444e), (state, ))
        value_3 = value_2()
        def value_4():
            def invoke():
                return unit_16dadfa55a66.fn____npm_cache_packages_e149b34141797f1bdf_b93b3d9c1a(state)
            def clone():
                return value_4()
            return _Function(unit_16dadfa55a66.fn____npm_cache_packages_e149b34141797f1bdf_b93b3d9c1a, invoke, clone, state._function_code(unit_16dadfa55a66.fn____npm_cache_packages_e149b34141797f1bdf_b93b3d9c1a), (state, ))
        value_5 = value_4()
        value_6 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleConfigure_4875__aba4a9a57c(state, value_1, value_3, value_5, True)
        value_7 = state.global____npm_cache_packages_e149b34141797f1bdf_06a3969473
        value_7 = value_7._value if not value_7._state else value_7.get()
        def value_8():
            def invoke():
                return unit_2bd129bcdd53.fn____npm_cache_packages_e149b34141797f1bdf_fe12d1f842(state)
            def clone():
                return value_8()
            return _Function(unit_2bd129bcdd53.fn____npm_cache_packages_e149b34141797f1bdf_fe12d1f842, invoke, clone, state._function_code(unit_2bd129bcdd53.fn____npm_cache_packages_e149b34141797f1bdf_fe12d1f842), (state, ))
        value_9 = value_8()
        def value_10():
            def invoke():
                return unit_89ba89eaf5d5.fn____npm_cache_packages_e149b34141797f1bdf_c968f165a7(state)
            def clone():
                return value_10()
            return _Function(unit_89ba89eaf5d5.fn____npm_cache_packages_e149b34141797f1bdf_c968f165a7, invoke, clone, state._function_code(unit_89ba89eaf5d5.fn____npm_cache_packages_e149b34141797f1bdf_c968f165a7), (state, ))
        value_11 = value_10()
        value_12 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleExports_e8b085077c(state, value_7, value_9, value_11, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_7897ed3e9d = False
def fn____npm_cache_packages_e149b34141797f1bdf_7897ed3e9d(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_7897ed3e9d"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_7897ed3e9d, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_7897ed3e9d:
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_7897ed3e9d = True
    try:
        value_1 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "parseAsync", False, True)
        return value_1
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_dff630414b = False
def fn____npm_cache_packages_e149b34141797f1bdf_dff630414b(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_dff630414b"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_dff630414b, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_dff630414b:
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_dff630414b = True
    try:
        value_1 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "encode", False, True)
        return value_1
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_ea96616242 = False
def fn____npm_cache_packages_e149b34141797f1bdf_ea96616242(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_ea96616242"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_ea96616242, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_ea96616242:
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_ea96616242 = True
    try:
        value_1 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "safeEncode", False, True)
        return value_1
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_9b18cc009e = False
def fn____npm_cache_packages_e149b34141797f1bdf_9b18cc009e(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_9b18cc009e"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_9b18cc009e, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_9b18cc009e:
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_9b18cc009e = True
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
