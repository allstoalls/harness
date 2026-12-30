# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_npm_immer._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _leave, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_npm_immer import _values as _storage
_linked_fn____npm_cache_packages_77ff974cddf37ce0f2_8e35c149e5 = False
def fn____npm_cache_packages_77ff974cddf37ce0f2_8e35c149e5(state, local_t2p_l267_652bd99482_0, local_t2p_l268_7121389634_1, local_t2p_l269_2fffba3d24_2, local_t2p_l270_e75ef8568a_3, _by_value=False):
    "Generated function: fn____npm_cache_packages_77ff974cddf37ce0f2_8e35c149e5"
    if not _by_value:
        local_t2p_l270_e75ef8568a_3 = local_t2p_l270_e75ef8568a_3._value if not local_t2p_l270_e75ef8568a_3._state else local_t2p_l270_e75ef8568a_3.get()
    global _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_8e35c149e5, unit_51fda80c043a, unit_7b3fe7ddb961, unit_9cf40e83cb9a, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_c5fed1039dd5, unit_d79bc5f7d0bd, unit_eb829ee37b31
    if not _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_8e35c149e5:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_8e35c149e5 = True
    try:
        value_5 = local_t2p_l270_e75ef8568a_3
        value_6 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_1
        value_7 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_5, value_6, True)
        value_8 = value_7
        value_9 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_8,))
        local_t2p_l271_bf8de92c10_9 = value_9
        value_11 = local_t2p_l271_bf8de92c10_9
        value_12 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_11, True)
        if value_12:
            value_14 = local_t2p_l271_bf8de92c10_9
            value_13 = value_14
        else:
            value_15 = local_t2p_l270_e75ef8568a_3
            value_16 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsTypeof_133334____fcc7812e26(state, value_15, True)
            value_17 = value_16
            value_18 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_17,))
            value_19 = "object"
            value_20 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_19,))
            value_21 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_18, value_20, True)
            value_22 = not (value_21)
            value_23 = value_22
            value_24 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_23,))
            value_13 = value_24
        value_25 = value_13
        value_26 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_25, True)
        if value_26:
            value_27 = True
            value_28 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_27,))
            return value_28
        else:
            pass
        value_29 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "Object", True, True)
        local_t2p_l272_de3e04135b_29 = value_29
        value_31 = local_t2p_l272_de3e04135b_29
        value_32 = "isFrozen"
        value_33 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_32,))
        value_34 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_31, value_33, True)
        local_t2p_l273_599ca134c8_34 = value_34
        value_36 = local_t2p_l272_de3e04135b_29
        value_37 = local_t2p_l273_599ca134c8_34
        value_38 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_36, value_37, True)
        local_t2p_l274_814c01004e_38 = value_38
        value_40 = local_t2p_l274_814c01004e_38
        value_41 = local_t2p_l272_de3e04135b_29
        value_42 = local_t2p_l273_599ca134c8_34
        value_43 = local_t2p_l270_e75ef8568a_3
        value_44 = _Cell(value_43)
        value_45 = _Vector([value_44], 1)
        local_t2p_l275_13f950b6f8_45 = _Cell(value_45)
        value_47 = local_t2p_l275_13f950b6f8_45
        value_48 = value_47
        value_49 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_40, value_41, value_42, value_48, True)
        value_50 = value_49
        return value_50
        value_51 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_51
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_77ff974cddf37ce0f2_280def20b7 = False
def fn____npm_cache_packages_77ff974cddf37ce0f2_280def20b7(state, local_t2p_l857_d26d744a14_0, local_t2p_l858_b94bc366e1_1, local_t2p_l859_766004e18a_2, local_t2p_l860_be2c5d7a16_3, _by_value=False):
    "Generated function: fn____npm_cache_packages_77ff974cddf37ce0f2_280def20b7"
    if not _by_value:
        local_t2p_l857_d26d744a14_0 = local_t2p_l857_d26d744a14_0._value if not local_t2p_l857_d26d744a14_0._state else local_t2p_l857_d26d744a14_0.get()
        local_t2p_l858_b94bc366e1_1 = local_t2p_l858_b94bc366e1_1._value if not local_t2p_l858_b94bc366e1_1._state else local_t2p_l858_b94bc366e1_1.get()
        local_t2p_l860_be2c5d7a16_3 = local_t2p_l860_be2c5d7a16_3._value if not local_t2p_l860_be2c5d7a16_3._state else local_t2p_l860_be2c5d7a16_3.get()
    global _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_280def20b7, unit_51fda80c043a, unit_e2be5241c219
    if not _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_280def20b7:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_npm_immer.units.dist.immer_de4d652390.functions import part_e as unit_e2be5241c219
        _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_280def20b7 = True
    try:
        value_5 = local_t2p_l858_b94bc366e1_1
        value_6 = _Cell(value_5)
        value_7 = local_t2p_l860_be2c5d7a16_3
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l857_d26d744a14_0
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l860_be2c5d7a16_3
        value_12 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_11, 0.0, True)
        value_13 = unit_e2be5241c219.fn____npm_cache_packages_77ff974cddf37ce0f2_8502deaede(state, value_6, value_8, value_10, value_12, True)
        return value_13
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_77ff974cddf37ce0f2_2d2169a39a = False
def fn____npm_cache_packages_77ff974cddf37ce0f2_2d2169a39a(state, local_t2p_l978_83591d0c96_0, local_t2p_l979_34bd622c05_1, local_t2p_l980_a8ab78fe8b_2, local_t2p_l981_fdcc19d9fb_3, _by_value=False):
    "Generated function: fn____npm_cache_packages_77ff974cddf37ce0f2_2d2169a39a"
    if not _by_value:
        local_t2p_l978_83591d0c96_0 = local_t2p_l978_83591d0c96_0._value if not local_t2p_l978_83591d0c96_0._state else local_t2p_l978_83591d0c96_0.get()
        local_t2p_l979_34bd622c05_1 = local_t2p_l979_34bd622c05_1._value if not local_t2p_l979_34bd622c05_1._state else local_t2p_l979_34bd622c05_1.get()
        local_t2p_l980_a8ab78fe8b_2 = local_t2p_l980_a8ab78fe8b_2._value if not local_t2p_l980_a8ab78fe8b_2._state else local_t2p_l980_a8ab78fe8b_2.get()
        local_t2p_l981_fdcc19d9fb_3 = local_t2p_l981_fdcc19d9fb_3._value if not local_t2p_l981_fdcc19d9fb_3._state else local_t2p_l981_fdcc19d9fb_3.get()
    global _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_2d2169a39a, unit_51fda80c043a, unit_c3722fe670d9
    if not _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_2d2169a39a:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_npm_immer.units.dist.immer_de4d652390.functions import part_7 as unit_c3722fe670d9
        _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_2d2169a39a = True
    try:
        value_5 = local_t2p_l981_fdcc19d9fb_3
        value_6 = _Cell(value_5)
        value_7 = local_t2p_l978_83591d0c96_0
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l979_34bd622c05_1
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l980_a8ab78fe8b_2
        value_12 = _Cell(value_11)
        value_13 = local_t2p_l981_fdcc19d9fb_3
        value_14 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_13, 0.0, True)
        value_15 = local_t2p_l981_fdcc19d9fb_3
        value_16 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_15, 1.0, True)
        value_17 = unit_c3722fe670d9.fn____npm_cache_packages_77ff974cddf37ce0f2_dcc1b79d9f(state, value_6, value_8, value_10, value_12, value_14, value_16, True)
        return value_17
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_77ff974cddf37ce0f2_d6ee81650f = False
def fn____npm_cache_packages_77ff974cddf37ce0f2_d6ee81650f(state, local_t2p_l1115_dbd1b89ee8_0, local_t2p_l1116_2736728410_1, local_t2p_l1117_af23be2dfd_2, local_t2p_l1118_aebb9bd0d5_3, _by_value=False):
    "Generated function: fn____npm_cache_packages_77ff974cddf37ce0f2_d6ee81650f"
    if not _by_value:
        local_t2p_l1115_dbd1b89ee8_0 = local_t2p_l1115_dbd1b89ee8_0._value if not local_t2p_l1115_dbd1b89ee8_0._state else local_t2p_l1115_dbd1b89ee8_0.get()
        local_t2p_l1116_2736728410_1 = local_t2p_l1116_2736728410_1._value if not local_t2p_l1116_2736728410_1._state else local_t2p_l1116_2736728410_1.get()
        local_t2p_l1117_af23be2dfd_2 = local_t2p_l1117_af23be2dfd_2._value if not local_t2p_l1117_af23be2dfd_2._state else local_t2p_l1117_af23be2dfd_2.get()
        local_t2p_l1118_aebb9bd0d5_3 = local_t2p_l1118_aebb9bd0d5_3._value if not local_t2p_l1118_aebb9bd0d5_3._state else local_t2p_l1118_aebb9bd0d5_3.get()
    global _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_d6ee81650f, unit_f240a93cc29d
    if not _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_d6ee81650f:
        from pcc_npm_immer.units.dist.immer_de4d652390.functions import part_2 as unit_f240a93cc29d
        _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_d6ee81650f = True
    try:
        value_5 = local_t2p_l1118_aebb9bd0d5_3
        value_6 = _Cell(value_5)
        value_7 = local_t2p_l1115_dbd1b89ee8_0
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l1116_2736728410_1
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l1117_af23be2dfd_2
        value_12 = _Cell(value_11)
        value_13 = unit_f240a93cc29d.fn____npm_cache_packages_77ff974cddf37ce0f2_8329e3e3f0(state, value_6, value_8, value_10, value_12)
        return value_13
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_77ff974cddf37ce0f2_10a8b4b500 = False
def fn____npm_cache_packages_77ff974cddf37ce0f2_10a8b4b500(state, local_t2p_l1553_65593a3de1_0, local_t2p_l1554_cf2f9aaa97_1, local_t2p_l1555_c640b6518d_2, local_t2p_l1556_7a531d00b9_3, local_t2p_l1557_d39b357e03_4, local_t2p_l1558_54aa10e485_5, _by_value=False):
    "Generated function: fn____npm_cache_packages_77ff974cddf37ce0f2_10a8b4b500"
    if not _by_value:
        local_t2p_l1553_65593a3de1_0 = local_t2p_l1553_65593a3de1_0._value if not local_t2p_l1553_65593a3de1_0._state else local_t2p_l1553_65593a3de1_0.get()
        local_t2p_l1557_d39b357e03_4 = local_t2p_l1557_d39b357e03_4._value if not local_t2p_l1557_d39b357e03_4._state else local_t2p_l1557_d39b357e03_4.get()
        local_t2p_l1558_54aa10e485_5 = local_t2p_l1558_54aa10e485_5._value if not local_t2p_l1558_54aa10e485_5._state else local_t2p_l1558_54aa10e485_5.get()
    global _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_10a8b4b500, unit_73e301235121, unit_978244ecfe9e, unit_a28d0c353178, unit_d79bc5f7d0bd, unit_e2be5241c219, unit_e3b8b841a18a
    if not _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_10a8b4b500:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_npm_immer.units.dist.immer_de4d652390.functions import part_e as unit_e2be5241c219
        from pcc_npm_immer.units.dist.immer_de4d652390.functions import part_8 as unit_e3b8b841a18a
        _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_10a8b4b500 = True
    try:
        def value_7():
            def invoke(argument0, argument1, argument2, argument3):
                return unit_e3b8b841a18a.fn____npm_cache_packages_77ff974cddf37ce0f2_80ead54573(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
            def clone():
                return value_7()
            return _Function(unit_e3b8b841a18a.fn____npm_cache_packages_77ff974cddf37ce0f2_80ead54573, invoke, clone, state._function_code(unit_e3b8b841a18a.fn____npm_cache_packages_77ff974cddf37ce0f2_80ead54573), (state, ))
        value_8 = value_7()
        value_9 = unit_73e301235121.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_4417b5a705(state, "___npm_cache_packages_77ff974cddf37ce0f28ebf3d80cde63ead56357d81f2962cbbb78e462b5dc32036b01b9b9d397795a625064e2c5d8e4551ae6a4d91810cf2480956efab38e56f_package_dist_immer_mjs:4165", "set", 3.0, "", True, True, value_8, True)
        value_10 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_11 = local_t2p_l1553_65593a3de1_0
        value_12 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_11, True)
        value_13 = _Cell(value_12)
        value_14 = local_t2p_l1557_d39b357e03_4
        value_15 = _Cell(value_14)
        def value_16():
            def invoke(argument0, argument1, argument2, argument3):
                return unit_e2be5241c219.fn____npm_cache_packages_77ff974cddf37ce0f2_9cd39b2d56(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
            def clone():
                return value_16()
            return _Function(unit_e2be5241c219.fn____npm_cache_packages_77ff974cddf37ce0f2_9cd39b2d56, invoke, clone, state._function_code(unit_e2be5241c219.fn____npm_cache_packages_77ff974cddf37ce0f2_9cd39b2d56), (state, ))
        value_17 = value_16()
        value_18 = unit_73e301235121.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_4417b5a705(state, "___npm_cache_packages_77ff974cddf37ce0f28ebf3d80cde63ead56357d81f2962cbbb78e462b5dc32036b01b9b9d397795a625064e2c5d8e4551ae6a4d91810cf2480956efab38e56f_package_dist_immer_mjs:22891", "currentImpl", 1.0, "", True, True, value_17, True)
        value_19 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_20 = local_t2p_l1558_54aa10e485_5
        value_21 = _Cell(value_20)
        value_22 = _Vector([value_21], 1)
        local_t2p_l1559_4bd30f882e_22 = _Cell(value_22)
        value_24 = local_t2p_l1559_4bd30f882e_22
        value_25 = value_24
        value_26 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_18, value_19, value_25, "currentImpl", True, True)
        value_27 = _Cell(value_26)
        value_28 = _Vector([value_13, value_15, value_27], 3)
        local_t2p_l1560_43509ccb20_28 = _Cell(value_28)
        value_30 = local_t2p_l1560_43509ccb20_28
        value_31 = value_30
        value_32 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_9, value_10, value_31, "set", True, True)
        value_33 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_33
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_77ff974cddf37ce0f2_413759b7be = False
def fn____npm_cache_packages_77ff974cddf37ce0f2_413759b7be(state, local_t2p_l2114_3c49b0c4ba_0, local_t2p_l2115_20f3613a15_1, local_t2p_l2116_a66c5806b9_2, local_t2p_l2117_42f2b061dc_3, local_t2p_l2118_3a811a72ad_4, local_t2p_l2119_d25c22f72e_5, _by_value=False):
    "Generated function: fn____npm_cache_packages_77ff974cddf37ce0f2_413759b7be"
    if not _by_value:
        local_t2p_l2114_3c49b0c4ba_0 = local_t2p_l2114_3c49b0c4ba_0._value if not local_t2p_l2114_3c49b0c4ba_0._state else local_t2p_l2114_3c49b0c4ba_0.get()
        local_t2p_l2119_d25c22f72e_5 = local_t2p_l2119_d25c22f72e_5._value if not local_t2p_l2119_d25c22f72e_5._state else local_t2p_l2119_d25c22f72e_5.get()
    global _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_413759b7be, unit_73e301235121, unit_978244ecfe9e, unit_9efdf695ef3d, unit_a28d0c353178, unit_a3f5c78ce292, unit_d79bc5f7d0bd
    if not _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_413759b7be:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_npm_immer.units.dist.immer_de4d652390.functions import part_3 as unit_9efdf695ef3d
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_413759b7be = True
    try:
        def value_7():
            def invoke(argument0, argument1, argument2, argument3):
                return unit_9efdf695ef3d.fn____npm_cache_packages_77ff974cddf37ce0f2_1b4c740200(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
            def clone():
                return value_7()
            return _Function(unit_9efdf695ef3d.fn____npm_cache_packages_77ff974cddf37ce0f2_1b4c740200, invoke, clone, state._function_code(unit_9efdf695ef3d.fn____npm_cache_packages_77ff974cddf37ce0f2_1b4c740200), (state, ))
        value_8 = value_7()
        value_9 = unit_73e301235121.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_4417b5a705(state, "___npm_cache_packages_77ff974cddf37ce0f28ebf3d80cde63ead56357d81f2962cbbb78e462b5dc32036b01b9b9d397795a625064e2c5d8e4551ae6a4d91810cf2480956efab38e56f_package_dist_immer_mjs:2292", "isDraft", 1.0, "", True, True, value_8, True)
        value_10 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_11 = local_t2p_l2119_d25c22f72e_5
        value_12 = _Cell(value_11)
        value_13 = _Vector([value_12], 1)
        local_t2p_l2120_0c71126b93_13 = _Cell(value_13)
        value_15 = local_t2p_l2120_0c71126b93_13
        value_16 = value_15
        value_17 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_9, value_10, value_16, "isDraft", True, True)
        value_18 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_17, True)
        if value_18:
            value_19 = local_t2p_l2114_3c49b0c4ba_0
            value_20 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_19, True)
            value_21 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
            value_22 = local_t2p_l2119_d25c22f72e_5
            value_23 = _Cell(value_22)
            value_24 = _Vector([value_23], 1)
            local_t2p_l2121_c76f1d3870_24 = _Cell(value_24)
            value_26 = local_t2p_l2121_c76f1d3870_24
            value_27 = value_26
            value_28 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_20, value_21, value_27, "deepClonePatchValue", True, True)
            return value_28
        else:
            value_29 = local_t2p_l2119_d25c22f72e_5
            return value_29
        value_30 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_30
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_77ff974cddf37ce0f2_7be9dd88f3 = False
def fn____npm_cache_packages_77ff974cddf37ce0f2_7be9dd88f3(state, local_t2p_l2389_f3d10a2b0c_0, local_t2p_l2390_aae3da418d_1, local_t2p_l2391_aae9182ef0_2, local_t2p_l2392_573713d5e5_3, local_t2p_l2393_83f2ec8e2a_4, local_t2p_l2394_09b31e8bbe_5, _by_value=False):
    "Generated function: fn____npm_cache_packages_77ff974cddf37ce0f2_7be9dd88f3"
    if not _by_value:
        local_t2p_l2389_f3d10a2b0c_0 = local_t2p_l2389_f3d10a2b0c_0._value if not local_t2p_l2389_f3d10a2b0c_0._state else local_t2p_l2389_f3d10a2b0c_0.get()
        local_t2p_l2390_aae3da418d_1 = local_t2p_l2390_aae3da418d_1._value if not local_t2p_l2390_aae3da418d_1._state else local_t2p_l2390_aae3da418d_1.get()
        local_t2p_l2391_aae9182ef0_2 = local_t2p_l2391_aae9182ef0_2._value if not local_t2p_l2391_aae9182ef0_2._state else local_t2p_l2391_aae9182ef0_2.get()
        local_t2p_l2392_573713d5e5_3 = local_t2p_l2392_573713d5e5_3._value if not local_t2p_l2392_573713d5e5_3._state else local_t2p_l2392_573713d5e5_3.get()
        local_t2p_l2393_83f2ec8e2a_4 = local_t2p_l2393_83f2ec8e2a_4._value if not local_t2p_l2393_83f2ec8e2a_4._state else local_t2p_l2393_83f2ec8e2a_4.get()
    global _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_7be9dd88f3, unit_e3b8b841a18a
    if not _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_7be9dd88f3:
        from pcc_npm_immer.units.dist.immer_de4d652390.functions import part_8 as unit_e3b8b841a18a
        _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_7be9dd88f3 = True
    try:
        value_7 = local_t2p_l2389_f3d10a2b0c_0
        value_8 = local_t2p_l2390_aae3da418d_1
        value_9 = local_t2p_l2391_aae9182ef0_2
        value_10 = local_t2p_l2393_83f2ec8e2a_4
        value_11 = local_t2p_l2392_573713d5e5_3
        value_12 = _Cell(value_11)
        value_13 = unit_e3b8b841a18a.fn____npm_cache_packages_77ff974cddf37ce0f2_1d114974c6(state, value_7, value_8, value_9, value_10, value_12, True)
        return value_13
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_77ff974cddf37ce0f2_984fcd168c = False
def fn____npm_cache_packages_77ff974cddf37ce0f2_984fcd168c(state, local_t2p_l2596_227c040324_0, local_t2p_l2597_9d3a32059e_1, local_t2p_l2598_5110a52ad7_2, local_t2p_l2599_945dfb595f_3, local_t2p_l2600_2d595c7e9d_4, local_t2p_l2601_3d6a60b0eb_5, _by_value=False):
    "Generated function: fn____npm_cache_packages_77ff974cddf37ce0f2_984fcd168c"
    if not _by_value:
        local_t2p_l2596_227c040324_0 = local_t2p_l2596_227c040324_0._value if not local_t2p_l2596_227c040324_0._state else local_t2p_l2596_227c040324_0.get()
        local_t2p_l2597_9d3a32059e_1 = local_t2p_l2597_9d3a32059e_1._value if not local_t2p_l2597_9d3a32059e_1._state else local_t2p_l2597_9d3a32059e_1.get()
        local_t2p_l2598_5110a52ad7_2 = local_t2p_l2598_5110a52ad7_2._value if not local_t2p_l2598_5110a52ad7_2._state else local_t2p_l2598_5110a52ad7_2.get()
        local_t2p_l2599_945dfb595f_3 = local_t2p_l2599_945dfb595f_3._value if not local_t2p_l2599_945dfb595f_3._state else local_t2p_l2599_945dfb595f_3.get()
        local_t2p_l2600_2d595c7e9d_4 = local_t2p_l2600_2d595c7e9d_4._value if not local_t2p_l2600_2d595c7e9d_4._state else local_t2p_l2600_2d595c7e9d_4.get()
    global _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_984fcd168c, unit_76991e6ba1af
    if not _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_984fcd168c:
        from pcc_npm_immer.units.dist.immer_de4d652390.functions import part_4 as unit_76991e6ba1af
        _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_984fcd168c = True
    try:
        value_7 = local_t2p_l2596_227c040324_0
        value_8 = local_t2p_l2597_9d3a32059e_1
        value_9 = _Cell(value_8)
        value_10 = local_t2p_l2598_5110a52ad7_2
        value_11 = _Cell(value_10)
        value_12 = local_t2p_l2600_2d595c7e9d_4
        value_13 = local_t2p_l2599_945dfb595f_3
        value_14 = _Cell(value_13)
        value_15 = unit_76991e6ba1af.fn____npm_cache_packages_77ff974cddf37ce0f2_4a6453ef1d(state, value_7, value_9, value_11, value_12, value_14, True)
        return value_15
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_77ff974cddf37ce0f2_899c592263 = False
def fn____npm_cache_packages_77ff974cddf37ce0f2_899c592263(state, local_t2p_l2685_0a225134e0_0, local_t2p_l2686_8b4b91ee4f_1, local_t2p_l2687_833913b5b0_2, local_t2p_l2688_9dd6769180_3, local_t2p_l2689_4888c41ba6_4, local_t2p_l2690_7126d51fa9_5, _by_value=False):
    "Generated function: fn____npm_cache_packages_77ff974cddf37ce0f2_899c592263"
    if not _by_value:
        local_t2p_l2685_0a225134e0_0 = local_t2p_l2685_0a225134e0_0._value if not local_t2p_l2685_0a225134e0_0._state else local_t2p_l2685_0a225134e0_0.get()
        local_t2p_l2686_8b4b91ee4f_1 = local_t2p_l2686_8b4b91ee4f_1._value if not local_t2p_l2686_8b4b91ee4f_1._state else local_t2p_l2686_8b4b91ee4f_1.get()
        local_t2p_l2687_833913b5b0_2 = local_t2p_l2687_833913b5b0_2._value if not local_t2p_l2687_833913b5b0_2._state else local_t2p_l2687_833913b5b0_2.get()
        local_t2p_l2688_9dd6769180_3 = local_t2p_l2688_9dd6769180_3._value if not local_t2p_l2688_9dd6769180_3._state else local_t2p_l2688_9dd6769180_3.get()
        local_t2p_l2689_4888c41ba6_4 = local_t2p_l2689_4888c41ba6_4._value if not local_t2p_l2689_4888c41ba6_4._state else local_t2p_l2689_4888c41ba6_4.get()
        local_t2p_l2690_7126d51fa9_5 = local_t2p_l2690_7126d51fa9_5._value if not local_t2p_l2690_7126d51fa9_5._state else local_t2p_l2690_7126d51fa9_5.get()
    global _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_899c592263, unit_51fda80c043a, unit_e3b8b841a18a
    if not _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_899c592263:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_npm_immer.units.dist.immer_de4d652390.functions import part_8 as unit_e3b8b841a18a
        _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_899c592263 = True
    try:
        value_7 = local_t2p_l2685_0a225134e0_0
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l2686_8b4b91ee4f_1
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l2687_833913b5b0_2
        value_12 = local_t2p_l2689_4888c41ba6_4
        value_13 = local_t2p_l2688_9dd6769180_3
        value_14 = _Cell(value_13)
        value_15 = local_t2p_l2690_7126d51fa9_5
        value_16 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_15, 0.0, True)
        value_17 = unit_e3b8b841a18a.fn____npm_cache_packages_77ff974cddf37ce0f2_6744de6faa(state, value_8, value_10, value_11, value_12, value_14, value_16, True)
        return value_17
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_77ff974cddf37ce0f2_6507b354ab = False
def fn____npm_cache_packages_77ff974cddf37ce0f2_6507b354ab(state):
    "Generated function: fn____npm_cache_packages_77ff974cddf37ce0f2_6507b354ab"
    global _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_6507b354ab, unit_014911dcc996
    if not _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_6507b354ab:
        from pcc_npm_immer.units.dist import immer_de4d652390 as unit_014911dcc996
        _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_6507b354ab = True
    _leaf_result = None
    value_1 = state.global____npm_cache_packages_77ff974cddf37ce0f2_a9daddf5ea
    value_1 = value_1._value if not value_1._state else value_1.get()
    _leaf_result = value_1
    return _leaf_result
