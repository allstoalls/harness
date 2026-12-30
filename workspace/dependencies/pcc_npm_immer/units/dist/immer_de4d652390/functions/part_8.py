# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_npm_immer._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _leave, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_npm_immer import _values as _storage
_linked_fn____npm_cache_packages_77ff974cddf37ce0f2_2bede8a15a = False
def fn____npm_cache_packages_77ff974cddf37ce0f2_2bede8a15a(state, local_t2p_l559_2c535902bc_0, local_t2p_l560_5d6fc149fa_1, local_t2p_l561_b018810c9d_2, local_t2p_l562_5ff29ab6b7_3, _by_value=False):
    "Generated function: fn____npm_cache_packages_77ff974cddf37ce0f2_2bede8a15a"
    if not _by_value:
        local_t2p_l562_5ff29ab6b7_3 = local_t2p_l562_5ff29ab6b7_3._value if not local_t2p_l562_5ff29ab6b7_3._state else local_t2p_l562_5ff29ab6b7_3.get()
    global _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_2bede8a15a, unit_4d89f1d7a209, unit_73e301235121, unit_76991e6ba1af, unit_978244ecfe9e, unit_a3f5c78ce292, unit_d79bc5f7d0bd
    if not _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_2bede8a15a:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_npm_immer.units.dist.immer_de4d652390.functions import part_4 as unit_76991e6ba1af
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_2bede8a15a = True
    try:
        value_5 = local_t2p_l562_5ff29ab6b7_3
        value_6 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_5, "modified_", True)
        value_7 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_6, True)
        value_8 = not (value_7)
        value_9 = value_8
        value_10 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_9,))
        value_11 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_10, True)
        if value_11:
            value_12 = local_t2p_l562_5ff29ab6b7_3
            local_t2p_l563_4270d02cdb_12 = value_12
            value_14 = "modified_"
            value_15 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_14,))
            local_t2p_l564_efa1141083_15 = value_15
            value_17 = True
            value_18 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_17,))
            local_t2p_l565_579a05e406_18 = value_18
            value_20 = local_t2p_l563_4270d02cdb_12
            value_21 = local_t2p_l564_efa1141083_15
            value_22 = local_t2p_l565_579a05e406_18
            value_23 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSetKeyMode_354490____2404afdcf5(state, value_20, value_21, value_22, True, True)
            value_24 = local_t2p_l565_579a05e406_18
            value_25 = value_24
            value_26 = value_25
            value_27 = local_t2p_l562_5ff29ab6b7_3
            value_28 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_27, "parent_", True)
            value_29 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_28, True)
            if value_29:
                def value_30():
                    def invoke(argument0, argument1, argument2, argument3):
                        return unit_76991e6ba1af.fn____npm_cache_packages_77ff974cddf37ce0f2_389450766d(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                    def clone():
                        return value_30()
                    return _Function(unit_76991e6ba1af.fn____npm_cache_packages_77ff974cddf37ce0f2_389450766d, invoke, clone, state._function_code(unit_76991e6ba1af.fn____npm_cache_packages_77ff974cddf37ce0f2_389450766d), (state, ))
                value_31 = value_30()
                value_32 = unit_73e301235121.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_4417b5a705(state, "___npm_cache_packages_77ff974cddf37ce0f28ebf3d80cde63ead56357d81f2962cbbb78e462b5dc32036b01b9b9d397795a625064e2c5d8e4551ae6a4d91810cf2480956efab38e56f_package_dist_immer_mjs:16767", "markChanged", 1.0, "", True, True, value_31, True)
                value_33 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                value_34 = local_t2p_l562_5ff29ab6b7_3
                value_35 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_34, "parent_", True)
                value_36 = _Cell(value_35)
                value_37 = _Vector([value_36], 1)
                local_t2p_l566_9f1d9cc683_37 = _Cell(value_37)
                value_39 = local_t2p_l566_9f1d9cc683_37
                value_40 = value_39
                value_41 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_32, value_33, value_40, "markChanged", True, True)
            else:
                pass
        else:
            pass
        value_42 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_42
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_77ff974cddf37ce0f2_80ead54573 = False
def fn____npm_cache_packages_77ff974cddf37ce0f2_80ead54573(state, local_t2p_l931_ee078de018_0, local_t2p_l932_91bedf4b7a_1, local_t2p_l933_33669da8e1_2, local_t2p_l934_aad8be63d6_3, _by_value=False):
    "Generated function: fn____npm_cache_packages_77ff974cddf37ce0f2_80ead54573"
    if not _by_value:
        local_t2p_l931_ee078de018_0 = local_t2p_l931_ee078de018_0._value if not local_t2p_l931_ee078de018_0._state else local_t2p_l931_ee078de018_0.get()
        local_t2p_l932_91bedf4b7a_1 = local_t2p_l932_91bedf4b7a_1._value if not local_t2p_l932_91bedf4b7a_1._state else local_t2p_l932_91bedf4b7a_1.get()
        local_t2p_l934_aad8be63d6_3 = local_t2p_l934_aad8be63d6_3._value if not local_t2p_l934_aad8be63d6_3._state else local_t2p_l934_aad8be63d6_3.get()
    global _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_80ead54573, unit_27d69b177c91, unit_51fda80c043a
    if not _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_80ead54573:
        from pcc_npm_immer.units.dist.immer_de4d652390.functions import part_d as unit_27d69b177c91
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_80ead54573 = True
    try:
        value_5 = local_t2p_l932_91bedf4b7a_1
        value_6 = _Cell(value_5)
        value_7 = local_t2p_l934_aad8be63d6_3
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l931_ee078de018_0
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l934_aad8be63d6_3
        value_12 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_11, 0.0, True)
        value_13 = local_t2p_l934_aad8be63d6_3
        value_14 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_13, 1.0, True)
        value_15 = local_t2p_l934_aad8be63d6_3
        value_16 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_15, 2.0, True)
        value_17 = unit_27d69b177c91.fn____npm_cache_packages_77ff974cddf37ce0f2_d6675240cb(state, value_6, value_8, value_10, value_12, value_14, value_16, True)
        return value_17
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_77ff974cddf37ce0f2_e823d7d62f = False
def fn____npm_cache_packages_77ff974cddf37ce0f2_e823d7d62f(state, local_t2p_l1070_222e61ecf2_0, local_t2p_l1071_f0f9021633_1, local_t2p_l1072_381d99d455_2, local_t2p_l1073_d3f4cd62d8_3, _by_value=False):
    "Generated function: fn____npm_cache_packages_77ff974cddf37ce0f2_e823d7d62f"
    if not _by_value:
        local_t2p_l1070_222e61ecf2_0 = local_t2p_l1070_222e61ecf2_0._value if not local_t2p_l1070_222e61ecf2_0._state else local_t2p_l1070_222e61ecf2_0.get()
        local_t2p_l1071_f0f9021633_1 = local_t2p_l1071_f0f9021633_1._value if not local_t2p_l1071_f0f9021633_1._state else local_t2p_l1071_f0f9021633_1.get()
        local_t2p_l1072_381d99d455_2 = local_t2p_l1072_381d99d455_2._value if not local_t2p_l1072_381d99d455_2._state else local_t2p_l1072_381d99d455_2.get()
        local_t2p_l1073_d3f4cd62d8_3 = local_t2p_l1073_d3f4cd62d8_3._value if not local_t2p_l1073_d3f4cd62d8_3._state else local_t2p_l1073_d3f4cd62d8_3.get()
    global _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_e823d7d62f, unit_51fda80c043a, unit_c3722fe670d9
    if not _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_e823d7d62f:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_npm_immer.units.dist.immer_de4d652390.functions import part_7 as unit_c3722fe670d9
        _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_e823d7d62f = True
    try:
        value_5 = local_t2p_l1073_d3f4cd62d8_3
        value_6 = _Cell(value_5)
        value_7 = local_t2p_l1070_222e61ecf2_0
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l1071_f0f9021633_1
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l1072_381d99d455_2
        value_12 = _Cell(value_11)
        value_13 = local_t2p_l1073_d3f4cd62d8_3
        value_14 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_13, 0.0, True)
        value_15 = local_t2p_l1073_d3f4cd62d8_3
        value_16 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_15, 1.0, True)
        value_17 = local_t2p_l1073_d3f4cd62d8_3
        value_18 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_17, 2.0, True)
        value_19 = unit_c3722fe670d9.fn____npm_cache_packages_77ff974cddf37ce0f2_c3068ade52(state, value_6, value_8, value_10, value_12, value_14, value_16, value_18, True)
        return value_19
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_77ff974cddf37ce0f2_5ed3bb8076 = False
def fn____npm_cache_packages_77ff974cddf37ce0f2_5ed3bb8076(state, local_t2p_l1234_31d2410eb2_0, local_t2p_l1235_32a929953e_1, local_t2p_l1236_b2972e2f1a_2, _by_value=False):
    "Generated function: fn____npm_cache_packages_77ff974cddf37ce0f2_5ed3bb8076"
    if not _by_value:
        local_t2p_l1234_31d2410eb2_0 = local_t2p_l1234_31d2410eb2_0._value if not local_t2p_l1234_31d2410eb2_0._state else local_t2p_l1234_31d2410eb2_0.get()
        local_t2p_l1235_32a929953e_1 = local_t2p_l1235_32a929953e_1._value if not local_t2p_l1235_32a929953e_1._state else local_t2p_l1235_32a929953e_1.get()
        local_t2p_l1236_b2972e2f1a_2 = local_t2p_l1236_b2972e2f1a_2._value if not local_t2p_l1236_b2972e2f1a_2._state else local_t2p_l1236_b2972e2f1a_2.get()
    global _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_5ed3bb8076, unit_51fda80c043a, unit_96befe66df6e
    if not _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_5ed3bb8076:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_npm_immer.units.dist.immer_de4d652390.functions import part_9 as unit_96befe66df6e
        _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_5ed3bb8076 = True
    try:
        value_4 = local_t2p_l1234_31d2410eb2_0
        value_5 = _Cell(value_4)
        value_6 = local_t2p_l1235_32a929953e_1
        value_7 = local_t2p_l1236_b2972e2f1a_2
        value_8 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_7, 0.0, True)
        value_9 = _Cell(value_8)
        value_10 = unit_96befe66df6e.fn____npm_cache_packages_77ff974cddf37ce0f2_0968872292(state, value_5, value_6, value_9, True)
        return value_10
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_77ff974cddf37ce0f2_a149ced527 = False
def fn____npm_cache_packages_77ff974cddf37ce0f2_a149ced527(state, local_t2p_l1241_07ee27cf61_0, local_t2p_l1242_d079ed5c2a_1, local_t2p_l1243_5b54c06045_2, local_t2p_l1244_e0127f2446_3, _by_value=False):
    "Generated function: fn____npm_cache_packages_77ff974cddf37ce0f2_a149ced527"
    if not _by_value:
        local_t2p_l1241_07ee27cf61_0 = local_t2p_l1241_07ee27cf61_0._value if not local_t2p_l1241_07ee27cf61_0._state else local_t2p_l1241_07ee27cf61_0.get()
        local_t2p_l1242_d079ed5c2a_1 = local_t2p_l1242_d079ed5c2a_1._value if not local_t2p_l1242_d079ed5c2a_1._state else local_t2p_l1242_d079ed5c2a_1.get()
        local_t2p_l1244_e0127f2446_3 = local_t2p_l1244_e0127f2446_3._value if not local_t2p_l1244_e0127f2446_3._state else local_t2p_l1244_e0127f2446_3.get()
    global _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_a149ced527, unit_51fda80c043a, unit_d3902b21be09
    if not _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_a149ced527:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_npm_immer.units.dist.immer_de4d652390.functions import part_0 as unit_d3902b21be09
        _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_a149ced527 = True
    try:
        value_5 = local_t2p_l1242_d079ed5c2a_1
        value_6 = _Cell(value_5)
        value_7 = local_t2p_l1244_e0127f2446_3
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l1241_07ee27cf61_0
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l1244_e0127f2446_3
        value_12 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_11, 0.0, True)
        value_13 = _Cell(value_12)
        value_14 = local_t2p_l1244_e0127f2446_3
        value_15 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_14, 1.0, True)
        value_16 = unit_d3902b21be09.fn____npm_cache_packages_77ff974cddf37ce0f2_1f96f9006d(state, value_6, value_8, value_10, value_13, value_15, True)
        return value_16
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_77ff974cddf37ce0f2_73a63242dd = False
def fn____npm_cache_packages_77ff974cddf37ce0f2_73a63242dd(state, local_t2p_l1331_4485f46601_0, local_t2p_l1332_d3a753b02b_1, local_t2p_l1333_9295fcca58_2, _by_value=False):
    "Generated function: fn____npm_cache_packages_77ff974cddf37ce0f2_73a63242dd"
    if not _by_value:
        local_t2p_l1331_4485f46601_0 = local_t2p_l1331_4485f46601_0._value if not local_t2p_l1331_4485f46601_0._state else local_t2p_l1331_4485f46601_0.get()
        local_t2p_l1332_d3a753b02b_1 = local_t2p_l1332_d3a753b02b_1._value if not local_t2p_l1332_d3a753b02b_1._state else local_t2p_l1332_d3a753b02b_1.get()
        local_t2p_l1333_9295fcca58_2 = local_t2p_l1333_9295fcca58_2._value if not local_t2p_l1333_9295fcca58_2._state else local_t2p_l1333_9295fcca58_2.get()
    global _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_73a63242dd, unit_51fda80c043a, unit_76991e6ba1af
    if not _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_73a63242dd:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_npm_immer.units.dist.immer_de4d652390.functions import part_4 as unit_76991e6ba1af
        _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_73a63242dd = True
    try:
        value_4 = local_t2p_l1331_4485f46601_0
        value_5 = local_t2p_l1332_d3a753b02b_1
        value_6 = local_t2p_l1333_9295fcca58_2
        value_7 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_6, 0.0, True)
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l1333_9295fcca58_2
        value_10 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_9, 1.0, True)
        value_11 = _Cell(value_10)
        value_12 = unit_76991e6ba1af.fn____npm_cache_packages_77ff974cddf37ce0f2_0744cd73a7(state, value_4, value_5, value_8, value_11, True)
        return value_12
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_77ff974cddf37ce0f2_9d1aacd80f = False
def fn____npm_cache_packages_77ff974cddf37ce0f2_9d1aacd80f(state, local_t2p_l2157_93a8b1c3f5_0, local_t2p_l2158_8e8c6bef3e_1, local_t2p_l2159_dafe2c5c42_2, local_t2p_l2160_492c193f66_3, local_t2p_l2161_f4c16a19cc_4, _by_value=False):
    "Generated function: fn____npm_cache_packages_77ff974cddf37ce0f2_9d1aacd80f"
    if not _by_value:
        local_t2p_l2157_93a8b1c3f5_0 = local_t2p_l2157_93a8b1c3f5_0._value if not local_t2p_l2157_93a8b1c3f5_0._state else local_t2p_l2157_93a8b1c3f5_0.get()
        local_t2p_l2158_8e8c6bef3e_1 = local_t2p_l2158_8e8c6bef3e_1._value if not local_t2p_l2158_8e8c6bef3e_1._state else local_t2p_l2158_8e8c6bef3e_1.get()
        local_t2p_l2159_dafe2c5c42_2 = local_t2p_l2159_dafe2c5c42_2._value if not local_t2p_l2159_dafe2c5c42_2._state else local_t2p_l2159_dafe2c5c42_2.get()
        local_t2p_l2160_492c193f66_3 = local_t2p_l2160_492c193f66_3._value if not local_t2p_l2160_492c193f66_3._state else local_t2p_l2160_492c193f66_3.get()
        local_t2p_l2161_f4c16a19cc_4 = local_t2p_l2161_f4c16a19cc_4._value if not local_t2p_l2161_f4c16a19cc_4._state else local_t2p_l2161_f4c16a19cc_4.get()
    global _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_9d1aacd80f, unit_51fda80c043a, unit_96befe66df6e
    if not _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_9d1aacd80f:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_npm_immer.units.dist.immer_de4d652390.functions import part_9 as unit_96befe66df6e
        _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_9d1aacd80f = True
    try:
        value_6 = local_t2p_l2157_93a8b1c3f5_0
        value_7 = local_t2p_l2161_f4c16a19cc_4
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l2158_8e8c6bef3e_1
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l2159_dafe2c5c42_2
        value_12 = _Cell(value_11)
        value_13 = local_t2p_l2160_492c193f66_3
        value_14 = _Cell(value_13)
        value_15 = local_t2p_l2161_f4c16a19cc_4
        value_16 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_15, 0.0, True)
        value_17 = local_t2p_l2161_f4c16a19cc_4
        value_18 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_17, 1.0, True)
        value_19 = unit_96befe66df6e.fn____npm_cache_packages_77ff974cddf37ce0f2_50b10a57af(state, value_6, value_8, value_10, value_12, value_14, value_16, value_18, True)
        return value_19
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_77ff974cddf37ce0f2_8f4aae42b5 = False
def fn____npm_cache_packages_77ff974cddf37ce0f2_8f4aae42b5(state, local_t2p_l2212_cbd54913f3_0, local_t2p_l2213_3f617efb4d_1, local_t2p_l2214_f5d40c78d1_2, local_t2p_l2215_cc92003ec6_3, local_t2p_l2216_a79b808d12_4, _by_value=False):
    "Generated function: fn____npm_cache_packages_77ff974cddf37ce0f2_8f4aae42b5"
    if not _by_value:
        local_t2p_l2212_cbd54913f3_0 = local_t2p_l2212_cbd54913f3_0._value if not local_t2p_l2212_cbd54913f3_0._state else local_t2p_l2212_cbd54913f3_0.get()
        local_t2p_l2213_3f617efb4d_1 = local_t2p_l2213_3f617efb4d_1._value if not local_t2p_l2213_3f617efb4d_1._state else local_t2p_l2213_3f617efb4d_1.get()
        local_t2p_l2214_f5d40c78d1_2 = local_t2p_l2214_f5d40c78d1_2._value if not local_t2p_l2214_f5d40c78d1_2._state else local_t2p_l2214_f5d40c78d1_2.get()
        local_t2p_l2216_a79b808d12_4 = local_t2p_l2216_a79b808d12_4._value if not local_t2p_l2216_a79b808d12_4._state else local_t2p_l2216_a79b808d12_4.get()
    global _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_8f4aae42b5, unit_51fda80c043a, unit_d3902b21be09
    if not _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_8f4aae42b5:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_npm_immer.units.dist.immer_de4d652390.functions import part_0 as unit_d3902b21be09
        _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_8f4aae42b5 = True
    try:
        value_6 = local_t2p_l2212_cbd54913f3_0
        value_7 = local_t2p_l2216_a79b808d12_4
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l2213_3f617efb4d_1
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l2214_f5d40c78d1_2
        value_12 = _Cell(value_11)
        value_13 = local_t2p_l2216_a79b808d12_4
        value_14 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_13, 0.0, True)
        value_15 = unit_d3902b21be09.fn____npm_cache_packages_77ff974cddf37ce0f2_45e42db044(state, value_6, value_8, value_10, value_12, value_14, True)
        return value_15
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_77ff974cddf37ce0f2_b90db02c23 = False
def fn____npm_cache_packages_77ff974cddf37ce0f2_b90db02c23(state, local_t2p_l2217_917c6f84b1_0, local_t2p_l2218_286f39190c_1, local_t2p_l2219_71a3c29293_2, local_t2p_l2220_a1cb645d3d_3, local_t2p_l2221_8df52da5c4_4, _by_value=False):
    "Generated function: fn____npm_cache_packages_77ff974cddf37ce0f2_b90db02c23"
    if not _by_value:
        local_t2p_l2221_8df52da5c4_4 = local_t2p_l2221_8df52da5c4_4._value if not local_t2p_l2221_8df52da5c4_4._state else local_t2p_l2221_8df52da5c4_4.get()
    global _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_b90db02c23, unit_4d89f1d7a209, unit_51fda80c043a, unit_73e301235121, unit_7b3fe7ddb961, unit_9cf40e83cb9a, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_d79bc5f7d0bd
    if not _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_b90db02c23:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_b90db02c23 = True
    try:
        value_6 = local_t2p_l2221_8df52da5c4_4
        value_7 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_6, "copy_", True)
        value_8 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_7, True)
        value_9 = not (value_8)
        value_10 = value_9
        value_11 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_10,))
        value_12 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_11, True)
        if value_12:
            value_13 = local_t2p_l2221_8df52da5c4_4
            local_t2p_l2222_483c1c1ad0_13 = value_13
            value_15 = "copy_"
            value_16 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_15,))
            local_t2p_l2223_9cfcc964e7_16 = value_16
            value_18 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "Set", True, True)
            value_19 = _Vector([], 0)
            local_t2p_l2224_9f4ab76236_19 = _Cell(value_19)
            value_21 = local_t2p_l2224_9f4ab76236_19
            value_22 = value_21
            value_23 = unit_73e301235121.fn_t2p_rt_core_ts_jsConstruct_93262____3fd04064d5(state, value_18, value_22, True)
            local_t2p_l2225_53e40170c7_23 = value_23
            value_25 = local_t2p_l2222_483c1c1ad0_13
            value_26 = local_t2p_l2223_9cfcc964e7_16
            value_27 = local_t2p_l2225_53e40170c7_23
            value_28 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSetKeyMode_354490____2404afdcf5(state, value_25, value_26, value_27, True, True)
            value_29 = local_t2p_l2225_53e40170c7_23
            value_30 = value_29
            value_31 = value_30
            value_32 = local_t2p_l2221_8df52da5c4_4
            value_33 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_32, "base_", True)
            local_t2p_l2226_f180f521b0_33 = value_33
            value_35 = local_t2p_l2226_f180f521b0_33
            value_36 = "forEach"
            value_37 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_36,))
            value_38 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_35, value_37, True)
            local_t2p_l2227_2bd3d90331_38 = value_38
            value_40 = local_t2p_l2226_f180f521b0_33
            value_41 = local_t2p_l2227_2bd3d90331_38
            value_42 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_40, value_41, True)
            local_t2p_l2228_f8682416b5_42 = value_42
            value_44 = local_t2p_l2228_f8682416b5_42
            value_45 = local_t2p_l2226_f180f521b0_33
            value_46 = local_t2p_l2227_2bd3d90331_38
            value_47 = local_t2p_l2221_8df52da5c4_4
            value_48 = _Cell(value_47)
            def value_49(capture0):
                def invoke(argument1, argument2, argument3, argument4):
                    return fn____npm_cache_packages_77ff974cddf37ce0f2_8f4aae42b5(state, capture0, _Cell(argument1), _Cell(argument2), _Cell(argument3), _Cell(argument4))
                def clone():
                    value_50 = capture0._value if not capture0._state else capture0.get()
                    value_51 = _storage._copy_e18b50ad06c684(value_50, True)
                    value_52 = _Cell(value_51)
                    return value_49(value_52)
                return _Function(fn____npm_cache_packages_77ff974cddf37ce0f2_8f4aae42b5, invoke, clone, state._function_code(fn____npm_cache_packages_77ff974cddf37ce0f2_8f4aae42b5), (state, capture0,))
            value_53 = value_49(value_48)
            value_54 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, "", 1.0, "", False, True, value_53, True)
            value_55 = _Cell(value_54)
            value_56 = _Vector([value_55], 1)
            local_t2p_l2229_0b4e5c2943_56 = _Cell(value_56)
            value_58 = local_t2p_l2229_0b4e5c2943_56
            value_59 = value_58
            value_60 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_44, value_45, value_46, value_59, True)
            value_61 = value_60
        else:
            pass
        value_62 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_62
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_77ff974cddf37ce0f2_1d114974c6 = False
def fn____npm_cache_packages_77ff974cddf37ce0f2_1d114974c6(state, local_t2p_l2370_461196f39a_0, local_t2p_l2371_133c64f571_1, local_t2p_l2372_3a7d05a3f5_2, local_t2p_l2373_178bcb7a1e_3, local_t2p_l2374_81b193bfd9_4, _by_value=False):
    "Generated function: fn____npm_cache_packages_77ff974cddf37ce0f2_1d114974c6"
    if not _by_value:
        local_t2p_l2370_461196f39a_0 = local_t2p_l2370_461196f39a_0._value if not local_t2p_l2370_461196f39a_0._state else local_t2p_l2370_461196f39a_0.get()
        local_t2p_l2371_133c64f571_1 = local_t2p_l2371_133c64f571_1._value if not local_t2p_l2371_133c64f571_1._state else local_t2p_l2371_133c64f571_1.get()
        local_t2p_l2372_3a7d05a3f5_2 = local_t2p_l2372_3a7d05a3f5_2._value if not local_t2p_l2372_3a7d05a3f5_2._state else local_t2p_l2372_3a7d05a3f5_2.get()
        local_t2p_l2373_178bcb7a1e_3 = local_t2p_l2373_178bcb7a1e_3._value if not local_t2p_l2373_178bcb7a1e_3._state else local_t2p_l2373_178bcb7a1e_3.get()
    global _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_1d114974c6, unit_014911dcc996, unit_3d0c4d3b503e, unit_4d89f1d7a209, unit_51fda80c043a, unit_73e301235121, unit_76991e6ba1af, unit_7b3fe7ddb961, unit_978244ecfe9e, unit_9cf40e83cb9a, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_c3722fe670d9, unit_d79bc5f7d0bd, unit_de913ad79b15, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_1d114974c6:
        from pcc_npm_immer.units.dist import immer_de4d652390 as unit_014911dcc996
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_npm_immer.units.dist.immer_de4d652390.functions import part_4 as unit_76991e6ba1af
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_npm_immer.units.dist.immer_de4d652390.functions import part_7 as unit_c3722fe670d9
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_npm_immer.units.dist.immer_de4d652390.functions import part_1 as unit_de913ad79b15
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_1d114974c6 = True
    try:
        value_6 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "state", False, True)
        local_t2p_l2375_4d6e20cb2e_6 = value_6
        value_8 = local_t2p_l2375_4d6e20cb2e_6
        value_9 = local_t2p_l2373_178bcb7a1e_3
        value_10 = state.global____npm_cache_packages_77ff974cddf37ce0f2_978b8cd868
        value_10 = value_10._value if not value_10._state else value_10.get()
        value_11 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_10, "DRAFT_STATE", True)
        value_12 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsGetKey_358758____d3e7ff3efc(state, value_9, value_11, True)
        value_13 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_8, value_12, True)
        value_14 = local_t2p_l2372_3a7d05a3f5_2
        value_15 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_14, True)
        value_16 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_17 = local_t2p_l2375_4d6e20cb2e_6
        value_18 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_17, True)
        value_19 = _Cell(value_18)
        value_20 = _Vector([value_19], 1)
        local_t2p_l2376_82adad8ebe_20 = _Cell(value_20)
        value_22 = local_t2p_l2376_82adad8ebe_20
        value_23 = value_22
        value_24 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_15, value_16, value_23, "assertUnrevoked", True, True)
        def value_25():
            def invoke(argument0, argument1, argument2, argument3):
                return unit_76991e6ba1af.fn____npm_cache_packages_77ff974cddf37ce0f2_188bc59231(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
            def clone():
                return value_25()
            return _Function(unit_76991e6ba1af.fn____npm_cache_packages_77ff974cddf37ce0f2_188bc59231, invoke, clone, state._function_code(unit_76991e6ba1af.fn____npm_cache_packages_77ff974cddf37ce0f2_188bc59231), (state, ))
        value_26 = value_25()
        value_27 = unit_73e301235121.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_4417b5a705(state, "___npm_cache_packages_77ff974cddf37ce0f28ebf3d80cde63ead56357d81f2962cbbb78e462b5dc32036b01b9b9d397795a625064e2c5d8e4551ae6a4d91810cf2480956efab38e56f_package_dist_immer_mjs:4647", "latest", 1.0, "", True, True, value_26, True)
        value_28 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_29 = local_t2p_l2375_4d6e20cb2e_6
        value_30 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_29, True)
        value_31 = _Cell(value_30)
        value_32 = _Vector([value_31], 1)
        local_t2p_l2377_fdca215500_32 = _Cell(value_32)
        value_34 = local_t2p_l2377_fdca215500_32
        value_35 = value_34
        value_36 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_27, value_28, value_35, "latest", True, True)
        value_37 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_36, "size", True)
        value_38 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_37, True)
        if value_38:
            value_39 = local_t2p_l2371_133c64f571_1
            value_40 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_39, True)
            value_41 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
            value_42 = local_t2p_l2375_4d6e20cb2e_6
            value_43 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_42, True)
            value_44 = _Cell(value_43)
            value_45 = _Vector([value_44], 1)
            local_t2p_l2378_e598130898_45 = _Cell(value_45)
            value_47 = local_t2p_l2378_e598130898_45
            value_48 = value_47
            value_49 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_40, value_41, value_48, "prepareMapCopy", True, True)
            def value_50():
                def invoke(argument0, argument1, argument2, argument3):
                    return unit_76991e6ba1af.fn____npm_cache_packages_77ff974cddf37ce0f2_389450766d(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                def clone():
                    return value_50()
                return _Function(unit_76991e6ba1af.fn____npm_cache_packages_77ff974cddf37ce0f2_389450766d, invoke, clone, state._function_code(unit_76991e6ba1af.fn____npm_cache_packages_77ff974cddf37ce0f2_389450766d), (state, ))
            value_51 = value_50()
            value_52 = unit_73e301235121.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_4417b5a705(state, "___npm_cache_packages_77ff974cddf37ce0f28ebf3d80cde63ead56357d81f2962cbbb78e462b5dc32036b01b9b9d397795a625064e2c5d8e4551ae6a4d91810cf2480956efab38e56f_package_dist_immer_mjs:16767", "markChanged", 1.0, "", True, True, value_51, True)
            value_53 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
            value_54 = local_t2p_l2375_4d6e20cb2e_6
            value_55 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_54, True)
            value_56 = _Cell(value_55)
            value_57 = _Vector([value_56], 1)
            local_t2p_l2379_235b47e7fe_57 = _Cell(value_57)
            value_59 = local_t2p_l2379_235b47e7fe_57
            value_60 = value_59
            value_61 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_52, value_53, value_60, "markChanged", True, True)
            value_62 = local_t2p_l2375_4d6e20cb2e_6
            value_63 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_62, True)
            local_t2p_l2380_79e4731f5d_63 = value_63
            value_65 = "assigned_"
            value_66 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_65,))
            local_t2p_l2381_bec785af05_66 = value_66
            value_68 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "Map", True, True)
            value_69 = _Vector([], 0)
            local_t2p_l2382_e4f1ef2514_69 = _Cell(value_69)
            value_71 = local_t2p_l2382_e4f1ef2514_69
            value_72 = value_71
            value_73 = unit_73e301235121.fn_t2p_rt_core_ts_jsConstruct_93262____3fd04064d5(state, value_68, value_72, True)
            local_t2p_l2383_20d39dd500_73 = value_73
            value_75 = local_t2p_l2380_79e4731f5d_63
            value_76 = local_t2p_l2381_bec785af05_66
            value_77 = local_t2p_l2383_20d39dd500_73
            value_78 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSetKeyMode_354490____2404afdcf5(state, value_75, value_76, value_77, True, True)
            value_79 = local_t2p_l2383_20d39dd500_73
            value_80 = value_79
            value_81 = value_80
            def value_82():
                def invoke(argument0, argument1, argument2, argument3):
                    return unit_c3722fe670d9.fn____npm_cache_packages_77ff974cddf37ce0f2_e925f87c94(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                def clone():
                    return value_82()
                return _Function(unit_c3722fe670d9.fn____npm_cache_packages_77ff974cddf37ce0f2_e925f87c94, invoke, clone, state._function_code(unit_c3722fe670d9.fn____npm_cache_packages_77ff974cddf37ce0f2_e925f87c94), (state, ))
            value_83 = value_82()
            value_84 = unit_73e301235121.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_4417b5a705(state, "___npm_cache_packages_77ff974cddf37ce0f28ebf3d80cde63ead56357d81f2962cbbb78e462b5dc32036b01b9b9d397795a625064e2c5d8e4551ae6a4d91810cf2480956efab38e56f_package_dist_immer_mjs:3402", "each", 2.0, "", True, True, value_83, True)
            value_85 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
            value_86 = local_t2p_l2375_4d6e20cb2e_6
            value_87 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_86, True)
            value_88 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_87, "base_", True)
            value_89 = _Cell(value_88)
            value_90 = local_t2p_l2370_461196f39a_0
            value_91 = _Cell(value_90)
            value_92 = local_t2p_l2375_4d6e20cb2e_6
            value_93 = _Cell(value_92)
            def value_94(capture0, capture1):
                def invoke(argument2, argument3, argument4, argument5):
                    return unit_de913ad79b15.fn____npm_cache_packages_77ff974cddf37ce0f2_caff79b6dd(state, capture0, capture1, _Cell(argument2), _Cell(argument3), _Cell(argument4), _Cell(argument5))
                def clone():
                    value_95 = capture0._value if not capture0._state else capture0.get()
                    value_96 = _Cell(value_95)
                    value_97 = capture1._value if not capture1._state else capture1.get()
                    value_98 = _Cell(value_97)
                    return value_94(value_96, value_98)
                return _Function(unit_de913ad79b15.fn____npm_cache_packages_77ff974cddf37ce0f2_caff79b6dd, invoke, clone, state._function_code(unit_de913ad79b15.fn____npm_cache_packages_77ff974cddf37ce0f2_caff79b6dd), (state, capture0, capture1,))
            value_99 = value_94(value_91, value_93)
            value_100 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, "", 1.0, "", False, True, value_99, True)
            value_101 = _Cell(value_100)
            value_102 = _Vector([value_89, value_101], 2)
            local_t2p_l2384_b454300488_102 = _Cell(value_102)
            value_104 = local_t2p_l2384_b454300488_102
            value_105 = value_104
            value_106 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_84, value_85, value_105, "each", True, True)
            value_107 = local_t2p_l2375_4d6e20cb2e_6
            value_108 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_107, True)
            value_109 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_108, "copy_", True)
            local_t2p_l2385_29702a686e_109 = value_109
            value_111 = local_t2p_l2385_29702a686e_109
            value_112 = "clear"
            value_113 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_112,))
            value_114 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_111, value_113, True)
            local_t2p_l2386_da0dc383be_114 = value_114
            value_116 = local_t2p_l2385_29702a686e_109
            value_117 = local_t2p_l2386_da0dc383be_114
            value_118 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_116, value_117, True)
            local_t2p_l2387_6edb331aa4_118 = value_118
            value_120 = local_t2p_l2387_6edb331aa4_118
            value_121 = local_t2p_l2385_29702a686e_109
            value_122 = local_t2p_l2386_da0dc383be_114
            value_123 = _Vector([], 0)
            local_t2p_l2388_ad22449c8c_123 = _Cell(value_123)
            value_125 = local_t2p_l2388_ad22449c8c_123
            value_126 = value_125
            value_127 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_120, value_121, value_122, value_126, True)
            value_128 = value_127
        else:
            pass
        value_129 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_129
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_77ff974cddf37ce0f2_96707b2c2b = False
def fn____npm_cache_packages_77ff974cddf37ce0f2_96707b2c2b(state, local_t2p_l2631_8bbb6d3601_0, local_t2p_l2632_1064e526d8_1, local_t2p_l2633_f1f79225a8_2, local_t2p_l2634_62fc095f2f_3, local_t2p_l2635_bd99457d47_4, local_t2p_l2636_043cf7a3dc_5, local_t2p_l2637_e1b25702c3_6, _by_value=False):
    "Generated function: fn____npm_cache_packages_77ff974cddf37ce0f2_96707b2c2b"
    if not _by_value:
        local_t2p_l2631_8bbb6d3601_0 = local_t2p_l2631_8bbb6d3601_0._value if not local_t2p_l2631_8bbb6d3601_0._state else local_t2p_l2631_8bbb6d3601_0.get()
        local_t2p_l2632_1064e526d8_1 = local_t2p_l2632_1064e526d8_1._value if not local_t2p_l2632_1064e526d8_1._state else local_t2p_l2632_1064e526d8_1.get()
        local_t2p_l2633_f1f79225a8_2 = local_t2p_l2633_f1f79225a8_2._value if not local_t2p_l2633_f1f79225a8_2._state else local_t2p_l2633_f1f79225a8_2.get()
        local_t2p_l2634_62fc095f2f_3 = local_t2p_l2634_62fc095f2f_3._value if not local_t2p_l2634_62fc095f2f_3._state else local_t2p_l2634_62fc095f2f_3.get()
        local_t2p_l2635_bd99457d47_4 = local_t2p_l2635_bd99457d47_4._value if not local_t2p_l2635_bd99457d47_4._state else local_t2p_l2635_bd99457d47_4.get()
        local_t2p_l2636_043cf7a3dc_5 = local_t2p_l2636_043cf7a3dc_5._value if not local_t2p_l2636_043cf7a3dc_5._state else local_t2p_l2636_043cf7a3dc_5.get()
        local_t2p_l2637_e1b25702c3_6 = local_t2p_l2637_e1b25702c3_6._value if not local_t2p_l2637_e1b25702c3_6._state else local_t2p_l2637_e1b25702c3_6.get()
    global _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_96707b2c2b, unit_29c5323b51b8, unit_51fda80c043a
    if not _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_96707b2c2b:
        from pcc_npm_immer.units.dist.immer_de4d652390.functions import part_6 as unit_29c5323b51b8
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_96707b2c2b = True
    try:
        value_8 = local_t2p_l2631_8bbb6d3601_0
        value_9 = local_t2p_l2632_1064e526d8_1
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l2633_f1f79225a8_2
        value_12 = _Cell(value_11)
        value_13 = local_t2p_l2635_bd99457d47_4
        value_14 = _Cell(value_13)
        value_15 = local_t2p_l2634_62fc095f2f_3
        value_16 = local_t2p_l2636_043cf7a3dc_5
        value_17 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_16, 0.0, True)
        value_18 = local_t2p_l2636_043cf7a3dc_5
        value_19 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_18, 1.0, True)
        value_20 = local_t2p_l2637_e1b25702c3_6
        value_21 = unit_29c5323b51b8.fn____npm_cache_packages_77ff974cddf37ce0f2_ea99d0011a(state, value_8, value_10, value_12, value_14, value_15, value_17, value_19, value_20, True)
        return value_21
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_77ff974cddf37ce0f2_6744de6faa = False
def fn____npm_cache_packages_77ff974cddf37ce0f2_6744de6faa(state, local_t2p_l2656_ad7650555a_0, local_t2p_l2657_81f0b54e1b_1, local_t2p_l2658_93bafbe743_2, local_t2p_l2659_61be9619bc_3, local_t2p_l2660_ddefda8e71_4, local_t2p_l2661_654e6cf3ca_5, _by_value=False):
    "Generated function: fn____npm_cache_packages_77ff974cddf37ce0f2_6744de6faa"
    if not _by_value:
        local_t2p_l2658_93bafbe743_2 = local_t2p_l2658_93bafbe743_2._value if not local_t2p_l2658_93bafbe743_2._state else local_t2p_l2658_93bafbe743_2.get()
        local_t2p_l2659_61be9619bc_3 = local_t2p_l2659_61be9619bc_3._value if not local_t2p_l2659_61be9619bc_3._state else local_t2p_l2659_61be9619bc_3.get()
        local_t2p_l2661_654e6cf3ca_5 = local_t2p_l2661_654e6cf3ca_5._value if not local_t2p_l2661_654e6cf3ca_5._state else local_t2p_l2661_654e6cf3ca_5.get()
    global _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_6744de6faa, unit_014911dcc996, unit_3d0c4d3b503e, unit_51fda80c043a, unit_7b3fe7ddb961, unit_978244ecfe9e, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_d79bc5f7d0bd, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_6744de6faa:
        from pcc_npm_immer.units.dist import immer_de4d652390 as unit_014911dcc996
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_6744de6faa = True
    try:
        value_7 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "state", False, True)
        local_t2p_l2662_8ee177aea1_7 = value_7
        value_9 = local_t2p_l2662_8ee177aea1_7
        value_10 = local_t2p_l2659_61be9619bc_3
        value_11 = state.global____npm_cache_packages_77ff974cddf37ce0f2_978b8cd868
        value_11 = value_11._value if not value_11._state else value_11.get()
        value_12 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_11, "DRAFT_STATE", True)
        value_13 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsGetKey_358758____d3e7ff3efc(state, value_10, value_12, True)
        value_14 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_9, value_13, True)
        value_15 = local_t2p_l2658_93bafbe743_2
        value_16 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_15, True)
        value_17 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_18 = local_t2p_l2662_8ee177aea1_7
        value_19 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_18, True)
        value_20 = _Cell(value_19)
        value_21 = _Vector([value_20], 1)
        local_t2p_l2663_5073f6205c_21 = _Cell(value_21)
        value_23 = local_t2p_l2663_5073f6205c_21
        value_24 = value_23
        value_25 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_16, value_17, value_24, "assertUnrevoked", True, True)
        value_26 = local_t2p_l2662_8ee177aea1_7
        value_27 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_26, True)
        value_28 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_27, "copy_", True)
        value_29 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_28, True)
        value_30 = not (value_29)
        value_31 = value_30
        value_32 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_31,))
        value_33 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_32, True)
        if value_33:
            value_34 = local_t2p_l2662_8ee177aea1_7
            value_35 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_34, True)
            value_36 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_35, "base_", True)
            local_t2p_l2664_55074d5486_36 = value_36
            value_38 = local_t2p_l2664_55074d5486_36
            value_39 = "has"
            value_40 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_39,))
            value_41 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_38, value_40, True)
            local_t2p_l2665_801c35dd20_41 = value_41
            value_43 = local_t2p_l2664_55074d5486_36
            value_44 = local_t2p_l2665_801c35dd20_41
            value_45 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_43, value_44, True)
            local_t2p_l2666_8a1fe421eb_45 = value_45
            value_47 = local_t2p_l2666_8a1fe421eb_45
            value_48 = local_t2p_l2664_55074d5486_36
            value_49 = local_t2p_l2665_801c35dd20_41
            value_50 = local_t2p_l2661_654e6cf3ca_5
            value_51 = _Cell(value_50)
            value_52 = _Vector([value_51], 1)
            local_t2p_l2667_ed06f3093e_52 = _Cell(value_52)
            value_54 = local_t2p_l2667_ed06f3093e_52
            value_55 = value_54
            value_56 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_47, value_48, value_49, value_55, True)
            value_57 = value_56
            return value_57
        else:
            pass
        value_58 = local_t2p_l2662_8ee177aea1_7
        value_59 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_58, True)
        value_60 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_59, "copy_", True)
        local_t2p_l2668_88db75a495_60 = value_60
        value_62 = local_t2p_l2668_88db75a495_60
        value_63 = "has"
        value_64 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_63,))
        value_65 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_62, value_64, True)
        local_t2p_l2669_51c0d98159_65 = value_65
        value_67 = local_t2p_l2668_88db75a495_60
        value_68 = local_t2p_l2669_51c0d98159_65
        value_69 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_67, value_68, True)
        local_t2p_l2670_63dc496705_69 = value_69
        value_71 = local_t2p_l2670_63dc496705_69
        value_72 = local_t2p_l2668_88db75a495_60
        value_73 = local_t2p_l2669_51c0d98159_65
        value_74 = local_t2p_l2661_654e6cf3ca_5
        value_75 = _Cell(value_74)
        value_76 = _Vector([value_75], 1)
        local_t2p_l2671_a152dd866f_76 = _Cell(value_76)
        value_78 = local_t2p_l2671_a152dd866f_76
        value_79 = value_78
        value_80 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_71, value_72, value_73, value_79, True)
        value_81 = value_80
        value_82 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_81, True)
        if value_82:
            value_83 = True
            value_84 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_83,))
            return value_84
        else:
            pass
        value_85 = local_t2p_l2662_8ee177aea1_7
        value_86 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_85, True)
        value_87 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_86, "drafts_", True)
        local_t2p_l2672_71cba14d80_87 = value_87
        value_89 = local_t2p_l2672_71cba14d80_87
        value_90 = "has"
        value_91 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_90,))
        value_92 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_89, value_91, True)
        local_t2p_l2673_d95e56851b_92 = value_92
        value_94 = local_t2p_l2672_71cba14d80_87
        value_95 = local_t2p_l2673_d95e56851b_92
        value_96 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_94, value_95, True)
        local_t2p_l2674_2ea4419074_96 = value_96
        value_98 = local_t2p_l2674_2ea4419074_96
        value_99 = local_t2p_l2672_71cba14d80_87
        value_100 = local_t2p_l2673_d95e56851b_92
        value_101 = local_t2p_l2661_654e6cf3ca_5
        value_102 = _Cell(value_101)
        value_103 = _Vector([value_102], 1)
        local_t2p_l2675_9c086e6359_103 = _Cell(value_103)
        value_105 = local_t2p_l2675_9c086e6359_103
        value_106 = value_105
        value_107 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_98, value_99, value_100, value_106, True)
        value_108 = value_107
        local_t2p_l2676_d621fb9f8b_108 = value_108
        value_110 = local_t2p_l2676_d621fb9f8b_108
        value_111 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_110, True)
        if value_111:
            value_113 = local_t2p_l2662_8ee177aea1_7
            value_114 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_113, True)
            value_115 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_114, "copy_", True)
            local_t2p_l2677_c0b0a795d2_115 = value_115
            value_117 = local_t2p_l2677_c0b0a795d2_115
            value_118 = "has"
            value_119 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_118,))
            value_120 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_117, value_119, True)
            local_t2p_l2678_e604e47136_120 = value_120
            value_122 = local_t2p_l2677_c0b0a795d2_115
            value_123 = local_t2p_l2678_e604e47136_120
            value_124 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_122, value_123, True)
            local_t2p_l2679_6bc98fd03f_124 = value_124
            value_126 = local_t2p_l2679_6bc98fd03f_124
            value_127 = local_t2p_l2677_c0b0a795d2_115
            value_128 = local_t2p_l2678_e604e47136_120
            value_129 = local_t2p_l2662_8ee177aea1_7
            value_130 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_129, True)
            value_131 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_130, "drafts_", True)
            local_t2p_l2680_bff87c0e41_131 = value_131
            value_133 = local_t2p_l2680_bff87c0e41_131
            value_134 = "get"
            value_135 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_134,))
            value_136 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_133, value_135, True)
            local_t2p_l2681_1849d71306_136 = value_136
            value_138 = local_t2p_l2680_bff87c0e41_131
            value_139 = local_t2p_l2681_1849d71306_136
            value_140 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_138, value_139, True)
            local_t2p_l2682_caff49f910_140 = value_140
            value_142 = local_t2p_l2682_caff49f910_140
            value_143 = local_t2p_l2680_bff87c0e41_131
            value_144 = local_t2p_l2681_1849d71306_136
            value_145 = local_t2p_l2661_654e6cf3ca_5
            value_146 = _Cell(value_145)
            value_147 = _Vector([value_146], 1)
            local_t2p_l2683_2c4d508d0a_147 = _Cell(value_147)
            value_149 = local_t2p_l2683_2c4d508d0a_147
            value_150 = value_149
            value_151 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_142, value_143, value_144, value_150, True)
            value_152 = value_151
            value_153 = _Cell(value_152)
            value_154 = _Vector([value_153], 1)
            local_t2p_l2684_a256f8fb03_154 = _Cell(value_154)
            value_156 = local_t2p_l2684_a256f8fb03_154
            value_157 = value_156
            value_158 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_126, value_127, value_128, value_157, True)
            value_159 = value_158
            value_112 = value_159
        else:
            value_160 = local_t2p_l2676_d621fb9f8b_108
            value_112 = value_160
        value_161 = value_112
        value_162 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_161, True)
        if value_162:
            value_163 = True
            value_164 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_163,))
            return value_164
        else:
            pass
        value_165 = False
        value_166 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_165,))
        return value_166
        value_167 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_167
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_77ff974cddf37ce0f2_63a579aa28 = False
def fn____npm_cache_packages_77ff974cddf37ce0f2_63a579aa28(state, local_t2p_l2790_2097b847f2_0, local_t2p_l2791_6cf931f913_1, local_t2p_l2792_6d9003f2f5_2, local_t2p_l2793_29f223a44c_3, local_t2p_l2794_0ab71f0033_4, _by_value=False):
    "Generated function: fn____npm_cache_packages_77ff974cddf37ce0f2_63a579aa28"
    if not _by_value:
        local_t2p_l2791_6cf931f913_1 = local_t2p_l2791_6cf931f913_1._value if not local_t2p_l2791_6cf931f913_1._state else local_t2p_l2791_6cf931f913_1.get()
        local_t2p_l2792_6d9003f2f5_2 = local_t2p_l2792_6d9003f2f5_2._value if not local_t2p_l2792_6d9003f2f5_2._state else local_t2p_l2792_6d9003f2f5_2.get()
        local_t2p_l2793_29f223a44c_3 = local_t2p_l2793_29f223a44c_3._value if not local_t2p_l2793_29f223a44c_3._state else local_t2p_l2793_29f223a44c_3.get()
    global _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_63a579aa28, unit_014911dcc996, unit_3d0c4d3b503e, unit_51fda80c043a, unit_7b3fe7ddb961, unit_978244ecfe9e, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_d79bc5f7d0bd, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_63a579aa28:
        from pcc_npm_immer.units.dist import immer_de4d652390 as unit_014911dcc996
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_63a579aa28 = True
    try:
        value_6 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "state", False, True)
        local_t2p_l2795_9ff50ed9f5_6 = value_6
        value_8 = local_t2p_l2795_9ff50ed9f5_6
        value_9 = local_t2p_l2793_29f223a44c_3
        value_10 = state.global____npm_cache_packages_77ff974cddf37ce0f2_978b8cd868
        value_10 = value_10._value if not value_10._state else value_10.get()
        value_11 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_10, "DRAFT_STATE", True)
        value_12 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsGetKey_358758____d3e7ff3efc(state, value_9, value_11, True)
        value_13 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_8, value_12, True)
        value_14 = local_t2p_l2792_6d9003f2f5_2
        value_15 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_14, True)
        value_16 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_17 = local_t2p_l2795_9ff50ed9f5_6
        value_18 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_17, True)
        value_19 = _Cell(value_18)
        value_20 = _Vector([value_19], 1)
        local_t2p_l2796_53cb465322_20 = _Cell(value_20)
        value_22 = local_t2p_l2796_53cb465322_20
        value_23 = value_22
        value_24 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_15, value_16, value_23, "assertUnrevoked", True, True)
        value_25 = local_t2p_l2791_6cf931f913_1
        value_26 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_25, True)
        value_27 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_28 = local_t2p_l2795_9ff50ed9f5_6
        value_29 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_28, True)
        value_30 = _Cell(value_29)
        value_31 = _Vector([value_30], 1)
        local_t2p_l2797_785b1071ba_31 = _Cell(value_31)
        value_33 = local_t2p_l2797_785b1071ba_31
        value_34 = value_33
        value_35 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_26, value_27, value_34, "prepareSetCopy", True, True)
        value_36 = local_t2p_l2795_9ff50ed9f5_6
        value_37 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_36, True)
        value_38 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_37, "copy_", True)
        local_t2p_l2798_e115780eee_38 = value_38
        value_40 = local_t2p_l2798_e115780eee_38
        value_41 = "entries"
        value_42 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_41,))
        value_43 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_40, value_42, True)
        local_t2p_l2799_5083a3a16b_43 = value_43
        value_45 = local_t2p_l2798_e115780eee_38
        value_46 = local_t2p_l2799_5083a3a16b_43
        value_47 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_45, value_46, True)
        local_t2p_l2800_89ff6f3a56_47 = value_47
        value_49 = local_t2p_l2800_89ff6f3a56_47
        value_50 = local_t2p_l2798_e115780eee_38
        value_51 = local_t2p_l2799_5083a3a16b_43
        value_52 = _Vector([], 0)
        local_t2p_l2801_c641143c4d_52 = _Cell(value_52)
        value_54 = local_t2p_l2801_c641143c4d_52
        value_55 = value_54
        value_56 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_49, value_50, value_51, value_55, True)
        value_57 = value_56
        return value_57
        value_58 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_58
        return None
    except _Return as returned:
        return returned.value
