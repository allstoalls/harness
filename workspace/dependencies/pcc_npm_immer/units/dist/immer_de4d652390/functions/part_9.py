# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_npm_immer._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _leave, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_npm_immer import _values as _storage
_linked_fn____npm_cache_packages_77ff974cddf37ce0f2_397a4a4734 = False
def fn____npm_cache_packages_77ff974cddf37ce0f2_397a4a4734(state, local_t2p_l164_eedf7b2887_0, local_t2p_l165_e9f40e69ab_1, local_t2p_l166_17780fbaaa_2, local_t2p_l167_539316a31d_3, _by_value=False):
    "Generated function: fn____npm_cache_packages_77ff974cddf37ce0f2_397a4a4734"
    if not _by_value:
        local_t2p_l167_539316a31d_3 = local_t2p_l167_539316a31d_3._value if not local_t2p_l167_539316a31d_3._state else local_t2p_l167_539316a31d_3.get()
    global _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_397a4a4734, unit_a3f5c78ce292, unit_d79bc5f7d0bd
    if not _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_397a4a4734:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_397a4a4734 = True
    try:
        value_5 = local_t2p_l167_539316a31d_3
        value_6 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_5, "copy_", True)
        local_t2p_l168_b0cb593167_6 = value_6
        value_8 = local_t2p_l168_b0cb593167_6
        value_9 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_8, True)
        if value_9:
            value_11 = local_t2p_l168_b0cb593167_6
            value_10 = value_11
        else:
            value_12 = local_t2p_l167_539316a31d_3
            value_13 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_12, "base_", True)
            value_10 = value_13
        value_14 = value_10
        return value_14
        value_15 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_15
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_77ff974cddf37ce0f2_32d93cf971 = False
def fn____npm_cache_packages_77ff974cddf37ce0f2_32d93cf971(state, local_t2p_l943_4bfd2f2df0_0, local_t2p_l944_216d3a158f_1, local_t2p_l945_8ae1cd3c16_2, local_t2p_l946_98d75d0a2a_3, _by_value=False):
    "Generated function: fn____npm_cache_packages_77ff974cddf37ce0f2_32d93cf971"
    if not _by_value:
        local_t2p_l943_4bfd2f2df0_0 = local_t2p_l943_4bfd2f2df0_0._value if not local_t2p_l943_4bfd2f2df0_0._state else local_t2p_l943_4bfd2f2df0_0.get()
        local_t2p_l944_216d3a158f_1 = local_t2p_l944_216d3a158f_1._value if not local_t2p_l944_216d3a158f_1._state else local_t2p_l944_216d3a158f_1.get()
        local_t2p_l946_98d75d0a2a_3 = local_t2p_l946_98d75d0a2a_3._value if not local_t2p_l946_98d75d0a2a_3._state else local_t2p_l946_98d75d0a2a_3.get()
    global _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_32d93cf971, unit_2bc0b27e3f94, unit_51fda80c043a
    if not _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_32d93cf971:
        from pcc_npm_immer.units.dist.immer_de4d652390.functions import part_f as unit_2bc0b27e3f94
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_32d93cf971 = True
    try:
        value_5 = local_t2p_l944_216d3a158f_1
        value_6 = _Cell(value_5)
        value_7 = local_t2p_l946_98d75d0a2a_3
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l943_4bfd2f2df0_0
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l946_98d75d0a2a_3
        value_12 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_11, 0.0, True)
        value_13 = local_t2p_l946_98d75d0a2a_3
        value_14 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_13, 1.0, True)
        value_15 = local_t2p_l946_98d75d0a2a_3
        value_16 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_15, 2.0, True)
        value_17 = unit_2bc0b27e3f94.fn____npm_cache_packages_77ff974cddf37ce0f2_0f9a03197b(state, value_6, value_8, value_10, value_12, value_14, value_16, True)
        return value_17
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_77ff974cddf37ce0f2_d3a6255d57 = False
def fn____npm_cache_packages_77ff974cddf37ce0f2_d3a6255d57(state, local_t2p_l955_ed4038ec66_0, local_t2p_l956_b36f784e82_1, local_t2p_l957_c869e195b8_2, local_t2p_l958_98f1915cd5_3, _by_value=False):
    "Generated function: fn____npm_cache_packages_77ff974cddf37ce0f2_d3a6255d57"
    if not _by_value:
        local_t2p_l955_ed4038ec66_0 = local_t2p_l955_ed4038ec66_0._value if not local_t2p_l955_ed4038ec66_0._state else local_t2p_l955_ed4038ec66_0.get()
        local_t2p_l956_b36f784e82_1 = local_t2p_l956_b36f784e82_1._value if not local_t2p_l956_b36f784e82_1._state else local_t2p_l956_b36f784e82_1.get()
        local_t2p_l958_98f1915cd5_3 = local_t2p_l958_98f1915cd5_3._value if not local_t2p_l958_98f1915cd5_3._state else local_t2p_l958_98f1915cd5_3.get()
    global _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_d3a6255d57, unit_51fda80c043a, unit_e2be5241c219
    if not _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_d3a6255d57:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_npm_immer.units.dist.immer_de4d652390.functions import part_e as unit_e2be5241c219
        _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_d3a6255d57 = True
    try:
        value_5 = local_t2p_l956_b36f784e82_1
        value_6 = _Cell(value_5)
        value_7 = local_t2p_l958_98f1915cd5_3
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l955_ed4038ec66_0
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l958_98f1915cd5_3
        value_12 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_11, 0.0, True)
        value_13 = local_t2p_l958_98f1915cd5_3
        value_14 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_13, 1.0, True)
        value_15 = unit_e2be5241c219.fn____npm_cache_packages_77ff974cddf37ce0f2_77948202ae(state, value_6, value_8, value_10, value_12, value_14, True)
        return value_15
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_77ff974cddf37ce0f2_4acca3f6f1 = False
def fn____npm_cache_packages_77ff974cddf37ce0f2_4acca3f6f1(state, local_t2p_l982_9f3ce3e41f_0, local_t2p_l983_a39571ced0_1, local_t2p_l984_4cbc439eff_2, local_t2p_l985_b7ab385b8e_3, local_t2p_l986_7abf4359b2_4, local_t2p_l987_128bf4d0e4_5, _by_value=False):
    "Generated function: fn____npm_cache_packages_77ff974cddf37ce0f2_4acca3f6f1"
    if not _by_value:
        local_t2p_l986_7abf4359b2_4 = local_t2p_l986_7abf4359b2_4._value if not local_t2p_l986_7abf4359b2_4._state else local_t2p_l986_7abf4359b2_4.get()
        local_t2p_l987_128bf4d0e4_5 = local_t2p_l987_128bf4d0e4_5._value if not local_t2p_l987_128bf4d0e4_5._state else local_t2p_l987_128bf4d0e4_5.get()
    global _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_4acca3f6f1, unit_73e301235121, unit_76991e6ba1af, unit_978244ecfe9e, unit_d79bc5f7d0bd, unit_de618a50001c
    if not _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_4acca3f6f1:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_npm_immer.units.dist.immer_de4d652390.functions import part_4 as unit_76991e6ba1af
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_4acca3f6f1 = True
    try:
        def value_7():
            def invoke(argument0, argument1, argument2, argument3):
                return unit_76991e6ba1af.fn____npm_cache_packages_77ff974cddf37ce0f2_188bc59231(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
            def clone():
                return value_7()
            return _Function(unit_76991e6ba1af.fn____npm_cache_packages_77ff974cddf37ce0f2_188bc59231, invoke, clone, state._function_code(unit_76991e6ba1af.fn____npm_cache_packages_77ff974cddf37ce0f2_188bc59231), (state, ))
        value_8 = value_7()
        value_9 = unit_73e301235121.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_4417b5a705(state, "___npm_cache_packages_77ff974cddf37ce0f28ebf3d80cde63ead56357d81f2962cbbb78e462b5dc32036b01b9b9d397795a625064e2c5d8e4551ae6a4d91810cf2480956efab38e56f_package_dist_immer_mjs:4647", "latest", 1.0, "", True, True, value_8, True)
        value_10 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_11 = local_t2p_l986_7abf4359b2_4
        value_12 = _Cell(value_11)
        value_13 = _Vector([value_12], 1)
        local_t2p_l988_22dce53925_13 = _Cell(value_13)
        value_15 = local_t2p_l988_22dce53925_13
        value_16 = value_15
        value_17 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_9, value_10, value_16, "latest", True, True)
        value_18 = local_t2p_l987_128bf4d0e4_5
        value_19 = unit_de618a50001c.fn_t2p_rt_core_ts_jsIn_399149____b5af548a2d(state, value_17, value_18, True)
        value_20 = value_19
        value_21 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_20,))
        return value_21
        value_22 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_22
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_77ff974cddf37ce0f2_3f085fc423 = False
def fn____npm_cache_packages_77ff974cddf37ce0f2_3f085fc423(state, local_t2p_l1165_8bd52573a1_0, local_t2p_l1166_b1b476dc6f_1, local_t2p_l1167_fd2efa5cf4_2, local_t2p_l1168_3f78e27409_3, _by_value=False):
    "Generated function: fn____npm_cache_packages_77ff974cddf37ce0f2_3f085fc423"
    if not _by_value:
        local_t2p_l1165_8bd52573a1_0 = local_t2p_l1165_8bd52573a1_0._value if not local_t2p_l1165_8bd52573a1_0._state else local_t2p_l1165_8bd52573a1_0.get()
        local_t2p_l1166_b1b476dc6f_1 = local_t2p_l1166_b1b476dc6f_1._value if not local_t2p_l1166_b1b476dc6f_1._state else local_t2p_l1166_b1b476dc6f_1.get()
        local_t2p_l1168_3f78e27409_3 = local_t2p_l1168_3f78e27409_3._value if not local_t2p_l1168_3f78e27409_3._state else local_t2p_l1168_3f78e27409_3.get()
    global _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_3f085fc423, unit_2bc0b27e3f94, unit_51fda80c043a
    if not _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_3f085fc423:
        from pcc_npm_immer.units.dist.immer_de4d652390.functions import part_f as unit_2bc0b27e3f94
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_3f085fc423 = True
    try:
        value_5 = local_t2p_l1168_3f78e27409_3
        value_6 = _Cell(value_5)
        value_7 = local_t2p_l1165_8bd52573a1_0
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l1166_b1b476dc6f_1
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l1168_3f78e27409_3
        value_12 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_11, 0.0, True)
        value_13 = local_t2p_l1168_3f78e27409_3
        value_14 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_13, 1.0, True)
        value_15 = unit_2bc0b27e3f94.fn____npm_cache_packages_77ff974cddf37ce0f2_874818a40c(state, value_6, value_8, value_10, value_12, value_14, True)
        return value_15
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_77ff974cddf37ce0f2_0968872292 = False
def fn____npm_cache_packages_77ff974cddf37ce0f2_0968872292(state, local_t2p_l1218_4fbac1cb27_0, local_t2p_l1219_c8cb06d6da_1, local_t2p_l1220_2a7be5cfb2_2, _by_value=False):
    "Generated function: fn____npm_cache_packages_77ff974cddf37ce0f2_0968872292"
    if not _by_value:
        local_t2p_l1219_c8cb06d6da_1 = local_t2p_l1219_c8cb06d6da_1._value if not local_t2p_l1219_c8cb06d6da_1._state else local_t2p_l1219_c8cb06d6da_1.get()
    global _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_0968872292, unit_014911dcc996, unit_29c5323b51b8, unit_3d0c4d3b503e, unit_4d89f1d7a209, unit_73e301235121, unit_76991e6ba1af, unit_92e2750ee2ae, unit_978244ecfe9e, unit_9efdf695ef3d, unit_a28d0c353178, unit_a3f5c78ce292, unit_c3722fe670d9, unit_d3902b21be09, unit_d79bc5f7d0bd, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_0968872292:
        from pcc_npm_immer.units.dist import immer_de4d652390 as unit_014911dcc996
        from pcc_npm_immer.units.dist.immer_de4d652390.functions import part_6 as unit_29c5323b51b8
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_npm_immer.units.dist.immer_de4d652390.functions import part_4 as unit_76991e6ba1af
        from pcc_npm_immer.units.dist.immer_de4d652390.functions import part_b as unit_92e2750ee2ae
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_npm_immer.units.dist.immer_de4d652390.functions import part_3 as unit_9efdf695ef3d
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_npm_immer.units.dist.immer_de4d652390.functions import part_7 as unit_c3722fe670d9
        from pcc_npm_immer.units.dist.immer_de4d652390.functions import part_0 as unit_d3902b21be09
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_0968872292 = True
    try:
        value_4 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "scope", False, True)
        local_t2p_l1221_e72ebc42ad_4 = value_4
        value_6 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "proxy", False, True)
        local_t2p_l1222_94c6521933_6 = value_6
        def value_8():
            def invoke(argument0, argument1, argument2, argument3):
                return unit_76991e6ba1af.fn____npm_cache_packages_77ff974cddf37ce0f2_2067e6d6cd(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
            def clone():
                return value_8()
            return _Function(unit_76991e6ba1af.fn____npm_cache_packages_77ff974cddf37ce0f2_2067e6d6cd, invoke, clone, state._function_code(unit_76991e6ba1af.fn____npm_cache_packages_77ff974cddf37ce0f2_2067e6d6cd), (state, ))
        value_9 = value_8()
        value_10 = unit_73e301235121.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_4417b5a705(state, "___npm_cache_packages_77ff974cddf37ce0f28ebf3d80cde63ead56357d81f2962cbbb78e462b5dc32036b01b9b9d397795a625064e2c5d8e4551ae6a4d91810cf2480956efab38e56f_package_dist_immer_mjs:2362", "isDraftable", 1.0, "", True, True, value_9, True)
        value_11 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_12 = local_t2p_l1220_2a7be5cfb2_2._value if not local_t2p_l1220_2a7be5cfb2_2._state else local_t2p_l1220_2a7be5cfb2_2.get()
        value_13 = _Cell(value_12)
        value_14 = _Vector([value_13], 1)
        local_t2p_l1223_4ef665522d_14 = _Cell(value_14)
        value_16 = local_t2p_l1223_4ef665522d_14
        value_17 = value_16
        value_18 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_10, value_11, value_17, "isDraftable", True, True)
        value_19 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_18, True)
        value_20 = not (value_19)
        value_21 = value_20
        value_22 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_21,))
        value_23 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_22, True)
        if value_23:
            def value_24():
                def invoke(argument0, argument1, argument2, argument3):
                    return unit_c3722fe670d9.fn____npm_cache_packages_77ff974cddf37ce0f2_59eb871365(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                def clone():
                    return value_24()
                return _Function(unit_c3722fe670d9.fn____npm_cache_packages_77ff974cddf37ce0f2_59eb871365, invoke, clone, state._function_code(unit_c3722fe670d9.fn____npm_cache_packages_77ff974cddf37ce0f2_59eb871365), (state, ))
            value_25 = value_24()
            value_26 = unit_73e301235121.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_4417b5a705(state, "___npm_cache_packages_77ff974cddf37ce0f28ebf3d80cde63ead56357d81f2962cbbb78e462b5dc32036b01b9b9d397795a625064e2c5d8e4551ae6a4d91810cf2480956efab38e56f_package_dist_immer_mjs:1900", "die", 1.0, "", True, True, value_25, True)
            value_27 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
            value_28 = 8.0
            value_29 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_28,))
            value_30 = _Cell(value_29)
            value_31 = _Vector([value_30], 1)
            local_t2p_l1224_64b0c2da61_31 = _Cell(value_31)
            value_33 = local_t2p_l1224_64b0c2da61_31
            value_34 = value_33
            value_35 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_26, value_27, value_34, "die", True, True)
        else:
            pass
        def value_36():
            def invoke(argument0, argument1, argument2, argument3):
                return unit_9efdf695ef3d.fn____npm_cache_packages_77ff974cddf37ce0f2_1b4c740200(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
            def clone():
                return value_36()
            return _Function(unit_9efdf695ef3d.fn____npm_cache_packages_77ff974cddf37ce0f2_1b4c740200, invoke, clone, state._function_code(unit_9efdf695ef3d.fn____npm_cache_packages_77ff974cddf37ce0f2_1b4c740200), (state, ))
        value_37 = value_36()
        value_38 = unit_73e301235121.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_4417b5a705(state, "___npm_cache_packages_77ff974cddf37ce0f28ebf3d80cde63ead56357d81f2962cbbb78e462b5dc32036b01b9b9d397795a625064e2c5d8e4551ae6a4d91810cf2480956efab38e56f_package_dist_immer_mjs:2292", "isDraft", 1.0, "", True, True, value_37, True)
        value_39 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_40 = local_t2p_l1220_2a7be5cfb2_2._value if not local_t2p_l1220_2a7be5cfb2_2._state else local_t2p_l1220_2a7be5cfb2_2.get()
        value_41 = _Cell(value_40)
        value_42 = _Vector([value_41], 1)
        local_t2p_l1225_5f46dc2204_42 = _Cell(value_42)
        value_44 = local_t2p_l1225_5f46dc2204_42
        value_45 = value_44
        value_46 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_38, value_39, value_45, "isDraft", True, True)
        value_47 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_46, True)
        if value_47:
            def value_48():
                def invoke(argument0, argument1, argument2, argument3):
                    return unit_29c5323b51b8.fn____npm_cache_packages_77ff974cddf37ce0f2_8ceb2dc75e(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                def clone():
                    return value_48()
                return _Function(unit_29c5323b51b8.fn____npm_cache_packages_77ff974cddf37ce0f2_8ceb2dc75e, invoke, clone, state._function_code(unit_29c5323b51b8.fn____npm_cache_packages_77ff974cddf37ce0f2_8ceb2dc75e), (state, ))
            value_49 = value_48()
            value_50 = unit_73e301235121.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_4417b5a705(state, "___npm_cache_packages_77ff974cddf37ce0f28ebf3d80cde63ead56357d81f2962cbbb78e462b5dc32036b01b9b9d397795a625064e2c5d8e4551ae6a4d91810cf2480956efab38e56f_package_dist_immer_mjs:22791", "current", 1.0, "", True, True, value_49, True)
            value_51 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
            value_52 = local_t2p_l1220_2a7be5cfb2_2._value if not local_t2p_l1220_2a7be5cfb2_2._state else local_t2p_l1220_2a7be5cfb2_2.get()
            value_53 = _Cell(value_52)
            value_54 = _Vector([value_53], 1)
            local_t2p_l1226_e7e65226d2_54 = _Cell(value_54)
            value_56 = local_t2p_l1226_e7e65226d2_54
            value_57 = value_56
            value_58 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_50, value_51, value_57, "current", True, True)
            local_t2p_l1227_ef2c531b43_58 = value_58
            value_60 = local_t2p_l1227_ef2c531b43_58
            local_t2p_l1220_2a7be5cfb2_2._value = value_60
            local_t2p_l1220_2a7be5cfb2_2._state = 0
            value_61 = local_t2p_l1227_ef2c531b43_58
            value_62 = value_61
            value_63 = value_62
        else:
            pass
        value_64 = local_t2p_l1221_e72ebc42ad_4
        def value_65():
            def invoke(argument0, argument1, argument2, argument3):
                return unit_d3902b21be09.fn____npm_cache_packages_77ff974cddf37ce0f2_284244ce7c(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
            def clone():
                return value_65()
            return _Function(unit_d3902b21be09.fn____npm_cache_packages_77ff974cddf37ce0f2_284244ce7c, invoke, clone, state._function_code(unit_d3902b21be09.fn____npm_cache_packages_77ff974cddf37ce0f2_284244ce7c), (state, ))
        value_66 = value_65()
        value_67 = unit_73e301235121.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_4417b5a705(state, "___npm_cache_packages_77ff974cddf37ce0f28ebf3d80cde63ead56357d81f2962cbbb78e462b5dc32036b01b9b9d397795a625064e2c5d8e4551ae6a4d91810cf2480956efab38e56f_package_dist_immer_mjs:7720", "enterScope", 1.0, "", True, True, value_66, True)
        value_68 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_69 = local_t2p_l1219_c8cb06d6da_1
        value_70 = _Cell(value_69)
        value_71 = _Vector([value_70], 1)
        local_t2p_l1228_8a8582b8d4_71 = _Cell(value_71)
        value_73 = local_t2p_l1228_8a8582b8d4_71
        value_74 = value_73
        value_75 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_67, value_68, value_74, "enterScope", True, True)
        value_76 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_64, value_75, True)
        value_77 = local_t2p_l1222_94c6521933_6
        def value_78():
            def invoke(argument0, argument1, argument2, argument3):
                return fn____npm_cache_packages_77ff974cddf37ce0f2_d3a6255d57(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
            def clone():
                return value_78()
            return _Function(fn____npm_cache_packages_77ff974cddf37ce0f2_d3a6255d57, invoke, clone, state._function_code(fn____npm_cache_packages_77ff974cddf37ce0f2_d3a6255d57), (state, ))
        value_79 = value_78()
        value_80 = unit_73e301235121.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_4417b5a705(state, "___npm_cache_packages_77ff974cddf37ce0f28ebf3d80cde63ead56357d81f2962cbbb78e462b5dc32036b01b9b9d397795a625064e2c5d8e4551ae6a4d91810cf2480956efab38e56f_package_dist_immer_mjs:22449", "createProxy", 2.0, "", True, True, value_79, True)
        value_81 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_82 = local_t2p_l1220_2a7be5cfb2_2._value if not local_t2p_l1220_2a7be5cfb2_2._state else local_t2p_l1220_2a7be5cfb2_2.get()
        value_83 = _Cell(value_82)
        value_84 = 0.0
        value_85 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_84,))
        value_86 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_87 = value_86
        value_88 = _Cell(value_87)
        value_89 = _Vector([value_83, value_88], 2)
        local_t2p_l1229_d26f282504_89 = _Cell(value_89)
        value_91 = local_t2p_l1229_d26f282504_89
        value_92 = value_91
        value_93 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_80, value_81, value_92, "createProxy", True, True)
        value_94 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_77, value_93, True)
        value_95 = local_t2p_l1222_94c6521933_6
        value_96 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_95, True)
        value_97 = state.global____npm_cache_packages_77ff974cddf37ce0f2_978b8cd868
        value_97 = value_97._value if not value_97._state else value_97.get()
        value_98 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_97, "DRAFT_STATE", True)
        value_99 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsGetKey_358758____d3e7ff3efc(state, value_96, value_98, True)
        local_t2p_l1230_61b738fa33_99 = value_99
        value_101 = "isManual_"
        value_102 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_101,))
        local_t2p_l1231_ab187d4a51_102 = value_102
        value_104 = True
        value_105 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_104,))
        local_t2p_l1232_a20fc405fc_105 = value_105
        value_107 = local_t2p_l1230_61b738fa33_99
        value_108 = local_t2p_l1231_ab187d4a51_102
        value_109 = local_t2p_l1232_a20fc405fc_105
        value_110 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSetKeyMode_354490____2404afdcf5(state, value_107, value_108, value_109, True, True)
        value_111 = local_t2p_l1232_a20fc405fc_105
        value_112 = value_111
        value_113 = value_112
        def value_114():
            def invoke(argument0, argument1, argument2, argument3):
                return unit_92e2750ee2ae.fn____npm_cache_packages_77ff974cddf37ce0f2_280def20b7(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
            def clone():
                return value_114()
            return _Function(unit_92e2750ee2ae.fn____npm_cache_packages_77ff974cddf37ce0f2_280def20b7, invoke, clone, state._function_code(unit_92e2750ee2ae.fn____npm_cache_packages_77ff974cddf37ce0f2_280def20b7), (state, ))
        value_115 = value_114()
        value_116 = unit_73e301235121.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_4417b5a705(state, "___npm_cache_packages_77ff974cddf37ce0f28ebf3d80cde63ead56357d81f2962cbbb78e462b5dc32036b01b9b9d397795a625064e2c5d8e4551ae6a4d91810cf2480956efab38e56f_package_dist_immer_mjs:7619", "leaveScope", 1.0, "", True, True, value_115, True)
        value_117 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_118 = local_t2p_l1221_e72ebc42ad_4
        value_119 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_118, True)
        value_120 = _Cell(value_119)
        value_121 = _Vector([value_120], 1)
        local_t2p_l1233_02930c609c_121 = _Cell(value_121)
        value_123 = local_t2p_l1233_02930c609c_121
        value_124 = value_123
        value_125 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_116, value_117, value_124, "leaveScope", True, True)
        value_126 = local_t2p_l1222_94c6521933_6
        value_127 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_126, True)
        return value_127
        value_128 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_128
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_77ff974cddf37ce0f2_f56ef5a5bf = False
def fn____npm_cache_packages_77ff974cddf37ce0f2_f56ef5a5bf(state, local_t2p_l1482_aa6db7a8dd_0, local_t2p_l1483_6c868bb847_1, local_t2p_l1484_3f2dd37de8_2, local_t2p_l1485_573a8904c7_3, local_t2p_l1486_be99b795f5_4, local_t2p_l1487_b1015d86fd_5, local_t2p_l1488_22110936e9_6, _by_value=False):
    "Generated function: fn____npm_cache_packages_77ff974cddf37ce0f2_f56ef5a5bf"
    if not _by_value:
        local_t2p_l1482_aa6db7a8dd_0 = local_t2p_l1482_aa6db7a8dd_0._value if not local_t2p_l1482_aa6db7a8dd_0._state else local_t2p_l1482_aa6db7a8dd_0.get()
        local_t2p_l1483_6c868bb847_1 = local_t2p_l1483_6c868bb847_1._value if not local_t2p_l1483_6c868bb847_1._state else local_t2p_l1483_6c868bb847_1.get()
        local_t2p_l1487_b1015d86fd_5 = local_t2p_l1487_b1015d86fd_5._value if not local_t2p_l1487_b1015d86fd_5._state else local_t2p_l1487_b1015d86fd_5.get()
        local_t2p_l1488_22110936e9_6 = local_t2p_l1488_22110936e9_6._value if not local_t2p_l1488_22110936e9_6._state else local_t2p_l1488_22110936e9_6.get()
    global _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_f56ef5a5bf, unit_2bc0b27e3f94, unit_51fda80c043a, unit_7b3fe7ddb961, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_c3722fe670d9, unit_c5fed1039dd5, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_f56ef5a5bf:
        from pcc_npm_immer.units.dist.immer_de4d652390.functions import part_f as unit_2bc0b27e3f94
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_npm_immer.units.dist.immer_de4d652390.functions import part_7 as unit_c3722fe670d9
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_f56ef5a5bf = True
    try:
        value_8 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "patches", True, True)
        local_t2p_l1489_0387b22330_8 = value_8
        value_10 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "inversePatches", True, True)
        local_t2p_l1490_39ba8a5477_10 = value_10
        value_12 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "result", False, True)
        local_t2p_l1491_dd7adf9f24_12 = value_12
        value_14 = local_t2p_l1487_b1015d86fd_5
        value_15 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsTypeof_133334____fcc7812e26(state, value_14, True)
        value_16 = value_15
        value_17 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_16,))
        value_18 = "function"
        value_19 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_18,))
        value_20 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_17, value_19, True)
        value_21 = value_20
        value_22 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_21,))
        value_23 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_22, True)
        if value_23:
            value_24 = local_t2p_l1482_aa6db7a8dd_0
            value_25 = _Cell(value_24)
            value_26 = local_t2p_l1483_6c868bb847_1
            value_27 = _Cell(value_26)
            value_28 = local_t2p_l1487_b1015d86fd_5
            value_29 = _Cell(value_28)
            def value_30(capture0, capture1, capture2):
                def invoke(argument3, argument4, argument5, argument6):
                    return unit_2bc0b27e3f94.fn____npm_cache_packages_77ff974cddf37ce0f2_6342ee54c5(state, capture0, capture1, capture2, _Cell(argument3), _Cell(argument4), _Cell(argument5), _Cell(argument6))
                def clone():
                    value_31 = capture0._value if not capture0._state else capture0.get()
                    value_32 = _Cell(value_31)
                    value_33 = capture1._value if not capture1._state else capture1.get()
                    value_34 = _storage._copy_e18b50ad06c684(value_33, True)
                    value_35 = _Cell(value_34)
                    value_36 = capture2._value if not capture2._state else capture2.get()
                    value_37 = _storage._copy_e18b50ad06c684(value_36, True)
                    value_38 = _Cell(value_37)
                    return value_30(value_32, value_35, value_38)
                return _Function(unit_2bc0b27e3f94.fn____npm_cache_packages_77ff974cddf37ce0f2_6342ee54c5, invoke, clone, state._function_code(unit_2bc0b27e3f94.fn____npm_cache_packages_77ff974cddf37ce0f2_6342ee54c5), (state, capture0, capture1, capture2,))
            value_39 = value_30(value_25, value_27, value_29)
            value_40 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, "", 1.0, "", False, True, value_39, True)
            return value_40
        else:
            pass
        value_41 = local_t2p_l1489_0387b22330_8
        value_42 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_43 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_41, value_42, True)
        value_44 = local_t2p_l1490_39ba8a5477_10
        value_45 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_46 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_44, value_45, True)
        value_47 = local_t2p_l1491_dd7adf9f24_12
        value_48 = local_t2p_l1483_6c868bb847_1
        local_t2p_l1492_348720cefc_48 = value_48
        value_50 = local_t2p_l1492_348720cefc_48
        value_51 = "produce"
        value_52 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_51,))
        value_53 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_50, value_52, True)
        local_t2p_l1493_3e03d262cd_53 = value_53
        value_55 = local_t2p_l1492_348720cefc_48
        value_56 = local_t2p_l1493_3e03d262cd_53
        value_57 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_55, value_56, True)
        local_t2p_l1494_94e871ed7a_57 = value_57
        value_59 = local_t2p_l1494_94e871ed7a_57
        value_60 = local_t2p_l1492_348720cefc_48
        value_61 = local_t2p_l1493_3e03d262cd_53
        value_62 = local_t2p_l1487_b1015d86fd_5
        value_63 = _Cell(value_62)
        value_64 = local_t2p_l1488_22110936e9_6
        value_65 = _Cell(value_64)
        value_66 = local_t2p_l1482_aa6db7a8dd_0
        value_67 = _Cell(value_66)
        value_68 = local_t2p_l1489_0387b22330_8
        value_69 = _Cell(value_68)
        value_70 = local_t2p_l1490_39ba8a5477_10
        value_71 = _Cell(value_70)
        def value_72(capture0, capture1, capture2):
            def invoke(argument3, argument4, argument5, argument6):
                return unit_c3722fe670d9.fn____npm_cache_packages_77ff974cddf37ce0f2_a29d5636a9(state, capture0, capture1, capture2, _Cell(argument3), _Cell(argument4), _Cell(argument5), _Cell(argument6))
            def clone():
                value_73 = capture0._value if not capture0._state else capture0.get()
                value_74 = _Cell(value_73)
                value_75 = capture1._value if not capture1._state else capture1.get()
                value_76 = _Cell(value_75)
                value_77 = capture2._value if not capture2._state else capture2.get()
                value_78 = _Cell(value_77)
                return value_72(value_74, value_76, value_78)
            return _Function(unit_c3722fe670d9.fn____npm_cache_packages_77ff974cddf37ce0f2_a29d5636a9, invoke, clone, state._function_code(unit_c3722fe670d9.fn____npm_cache_packages_77ff974cddf37ce0f2_a29d5636a9), (state, capture0, capture1, capture2,))
        value_79 = value_72(value_67, value_69, value_71)
        value_80 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, "", 2.0, "", False, True, value_79, True)
        value_81 = _Cell(value_80)
        value_82 = _Vector([value_63, value_65, value_81], 3)
        local_t2p_l1495_4f1b626b35_82 = _Cell(value_82)
        value_84 = local_t2p_l1495_4f1b626b35_82
        value_85 = value_84
        value_86 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_59, value_60, value_61, value_85, True)
        value_87 = value_86
        value_88 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_47, value_87, True)
        value_89 = local_t2p_l1491_dd7adf9f24_12
        value_90 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_89, True)
        value_91 = _Cell(value_90)
        value_92 = local_t2p_l1489_0387b22330_8
        value_93 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_92, True)
        value_94 = _Cell(value_93)
        value_95 = local_t2p_l1490_39ba8a5477_10
        value_96 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_95, True)
        value_97 = _Cell(value_96)
        value_98 = _Vector([value_91, value_94, value_97], 3)
        local_t2p_l1496_8947c97303_98 = _Cell(value_98)
        value_100 = local_t2p_l1496_8947c97303_98
        value_101 = value_100
        value_102 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArrayNew_64670____2ea65cc3ef(state, value_101, True)
        return value_102
        value_103 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_103
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_77ff974cddf37ce0f2_31b07529b0 = False
def fn____npm_cache_packages_77ff974cddf37ce0f2_31b07529b0(state, local_t2p_l1566_95039040d1_0, local_t2p_l1567_78e24b75a8_1, local_t2p_l1568_1f96886123_2, local_t2p_l1569_796877d639_3, local_t2p_l1570_7c3e50e5c3_4, local_t2p_l1571_b53a56d587_5, local_t2p_l1572_4daf635c62_6, local_t2p_l1573_d074ebd4a5_7, local_t2p_l1574_538c9becae_8, local_t2p_l1575_20a0f2bf0e_9, local_t2p_l1576_0335a5efcf_10, _by_value=False):
    "Generated function: fn____npm_cache_packages_77ff974cddf37ce0f2_31b07529b0"
    if not _by_value:
        local_t2p_l1566_95039040d1_0 = local_t2p_l1566_95039040d1_0._value if not local_t2p_l1566_95039040d1_0._state else local_t2p_l1566_95039040d1_0.get()
        local_t2p_l1567_78e24b75a8_1 = local_t2p_l1567_78e24b75a8_1._value if not local_t2p_l1567_78e24b75a8_1._state else local_t2p_l1567_78e24b75a8_1.get()
        local_t2p_l1568_1f96886123_2 = local_t2p_l1568_1f96886123_2._value if not local_t2p_l1568_1f96886123_2._state else local_t2p_l1568_1f96886123_2.get()
        local_t2p_l1573_d074ebd4a5_7 = local_t2p_l1573_d074ebd4a5_7._value if not local_t2p_l1573_d074ebd4a5_7._state else local_t2p_l1573_d074ebd4a5_7.get()
        local_t2p_l1574_538c9becae_8 = local_t2p_l1574_538c9becae_8._value if not local_t2p_l1574_538c9becae_8._state else local_t2p_l1574_538c9becae_8.get()
        local_t2p_l1575_20a0f2bf0e_9 = local_t2p_l1575_20a0f2bf0e_9._value if not local_t2p_l1575_20a0f2bf0e_9._state else local_t2p_l1575_20a0f2bf0e_9.get()
        local_t2p_l1576_0335a5efcf_10 = local_t2p_l1576_0335a5efcf_10._value if not local_t2p_l1576_0335a5efcf_10._state else local_t2p_l1576_0335a5efcf_10.get()
    global _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_31b07529b0, unit_978244ecfe9e, unit_a28d0c353178, unit_a3f5c78ce292, unit_d79bc5f7d0bd
    if not _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_31b07529b0:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_31b07529b0 = True
    try:
        value_12 = local_t2p_l1573_d074ebd4a5_7
        value_13 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_12, "type_", True)
        local_t2p_l1577_59efa7a20f_13 = value_13
        local_t2p_l1578_7ac6d9586f_14 = 4
        value_16 = None
        try:
            try:
                value_18 = local_t2p_l1578_7ac6d9586f_14
                value_19 = value_18 == 4
                value_20 = value_19
                if value_19:
                    value_21 = local_t2p_l1577_59efa7a20f_13
                    value_22 = 0.0
                    value_23 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_22,))
                    value_24 = _storage._equal_e18b50ad06c684(value_21, value_23)
                    value_20 = value_24
                if value_20:
                    def value_25():
                        nonlocal local_t2p_l1566_95039040d1_0, local_t2p_l1567_78e24b75a8_1, local_t2p_l1568_1f96886123_2, local_t2p_l1573_d074ebd4a5_7, local_t2p_l1574_538c9becae_8, local_t2p_l1575_20a0f2bf0e_9, local_t2p_l1576_0335a5efcf_10, local_t2p_l1578_7ac6d9586f_14
                        local_t2p_l1578_7ac6d9586f_14 = 0
                    value_25()
                else:
                    pass
                value_26 = local_t2p_l1578_7ac6d9586f_14
                value_27 = value_26 == 4
                value_28 = value_27
                if value_27:
                    value_29 = local_t2p_l1577_59efa7a20f_13
                    value_30 = 2.0
                    value_31 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_30,))
                    value_32 = _storage._equal_e18b50ad06c684(value_29, value_31)
                    value_28 = value_32
                if value_28:
                    def value_33():
                        nonlocal local_t2p_l1566_95039040d1_0, local_t2p_l1567_78e24b75a8_1, local_t2p_l1568_1f96886123_2, local_t2p_l1573_d074ebd4a5_7, local_t2p_l1574_538c9becae_8, local_t2p_l1575_20a0f2bf0e_9, local_t2p_l1576_0335a5efcf_10, local_t2p_l1578_7ac6d9586f_14
                        local_t2p_l1578_7ac6d9586f_14 = 1
                    value_33()
                else:
                    pass
                value_34 = local_t2p_l1578_7ac6d9586f_14
                value_35 = value_34 == 4
                value_36 = value_35
                if value_35:
                    value_37 = local_t2p_l1577_59efa7a20f_13
                    value_38 = 1.0
                    value_39 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_38,))
                    value_40 = _storage._equal_e18b50ad06c684(value_37, value_39)
                    value_36 = value_40
                if value_36:
                    def value_41():
                        nonlocal local_t2p_l1566_95039040d1_0, local_t2p_l1567_78e24b75a8_1, local_t2p_l1568_1f96886123_2, local_t2p_l1573_d074ebd4a5_7, local_t2p_l1574_538c9becae_8, local_t2p_l1575_20a0f2bf0e_9, local_t2p_l1576_0335a5efcf_10, local_t2p_l1578_7ac6d9586f_14
                        local_t2p_l1578_7ac6d9586f_14 = 2
                    value_41()
                else:
                    pass
                value_42 = local_t2p_l1578_7ac6d9586f_14
                value_43 = value_42 == 4
                value_44 = value_43
                if value_43:
                    value_45 = local_t2p_l1577_59efa7a20f_13
                    value_46 = 3.0
                    value_47 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_46,))
                    value_48 = _storage._equal_e18b50ad06c684(value_45, value_47)
                    value_44 = value_48
                if value_44:
                    def value_49():
                        nonlocal local_t2p_l1566_95039040d1_0, local_t2p_l1567_78e24b75a8_1, local_t2p_l1568_1f96886123_2, local_t2p_l1573_d074ebd4a5_7, local_t2p_l1574_538c9becae_8, local_t2p_l1575_20a0f2bf0e_9, local_t2p_l1576_0335a5efcf_10, local_t2p_l1578_7ac6d9586f_14
                        local_t2p_l1578_7ac6d9586f_14 = 3
                    value_49()
                else:
                    pass
                value_50 = local_t2p_l1578_7ac6d9586f_14
                value_51 = value_50 <= 0
                if value_51:
                    pass
                else:
                    pass
                value_52 = local_t2p_l1578_7ac6d9586f_14
                value_53 = value_52 <= 1
                if value_53:
                    def value_54():
                        nonlocal local_t2p_l1566_95039040d1_0, local_t2p_l1567_78e24b75a8_1, local_t2p_l1568_1f96886123_2, local_t2p_l1573_d074ebd4a5_7, local_t2p_l1574_538c9becae_8, local_t2p_l1575_20a0f2bf0e_9, local_t2p_l1576_0335a5efcf_10, local_t2p_l1578_7ac6d9586f_14
                        value_55 = local_t2p_l1567_78e24b75a8_1
                        value_56 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_55, True)
                        value_57 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                        value_58 = local_t2p_l1573_d074ebd4a5_7
                        value_59 = _Cell(value_58)
                        value_60 = local_t2p_l1574_538c9becae_8
                        value_61 = _Cell(value_60)
                        value_62 = local_t2p_l1575_20a0f2bf0e_9
                        value_63 = _Cell(value_62)
                        value_64 = local_t2p_l1576_0335a5efcf_10
                        value_65 = _Cell(value_64)
                        value_66 = _Vector([value_59, value_61, value_63, value_65], 4)
                        local_t2p_l1579_8206e46504_66 = _Cell(value_66)
                        value_68 = local_t2p_l1579_8206e46504_66
                        value_69 = value_68
                        value_70 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_56, value_57, value_69, "generatePatchesFromAssigned", True, True)
                        raise _Return(value_70)
                    value_54()
                else:
                    pass
                value_71 = local_t2p_l1578_7ac6d9586f_14
                value_72 = value_71 <= 2
                if value_72:
                    def value_73():
                        nonlocal local_t2p_l1566_95039040d1_0, local_t2p_l1567_78e24b75a8_1, local_t2p_l1568_1f96886123_2, local_t2p_l1573_d074ebd4a5_7, local_t2p_l1574_538c9becae_8, local_t2p_l1575_20a0f2bf0e_9, local_t2p_l1576_0335a5efcf_10, local_t2p_l1578_7ac6d9586f_14
                        value_74 = local_t2p_l1566_95039040d1_0
                        value_75 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_74, True)
                        value_76 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                        value_77 = local_t2p_l1573_d074ebd4a5_7
                        value_78 = _Cell(value_77)
                        value_79 = local_t2p_l1574_538c9becae_8
                        value_80 = _Cell(value_79)
                        value_81 = local_t2p_l1575_20a0f2bf0e_9
                        value_82 = _Cell(value_81)
                        value_83 = local_t2p_l1576_0335a5efcf_10
                        value_84 = _Cell(value_83)
                        value_85 = _Vector([value_78, value_80, value_82, value_84], 4)
                        local_t2p_l1580_1909955480_85 = _Cell(value_85)
                        value_87 = local_t2p_l1580_1909955480_85
                        value_88 = value_87
                        value_89 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_75, value_76, value_88, "generateArrayPatches", True, True)
                        raise _Return(value_89)
                    value_73()
                else:
                    pass
                value_90 = local_t2p_l1578_7ac6d9586f_14
                value_91 = value_90 <= 3
                if value_91:
                    def value_92():
                        nonlocal local_t2p_l1566_95039040d1_0, local_t2p_l1567_78e24b75a8_1, local_t2p_l1568_1f96886123_2, local_t2p_l1573_d074ebd4a5_7, local_t2p_l1574_538c9becae_8, local_t2p_l1575_20a0f2bf0e_9, local_t2p_l1576_0335a5efcf_10, local_t2p_l1578_7ac6d9586f_14
                        value_93 = local_t2p_l1568_1f96886123_2
                        value_94 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_93, True)
                        value_95 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                        value_96 = local_t2p_l1573_d074ebd4a5_7
                        value_97 = _Cell(value_96)
                        value_98 = local_t2p_l1574_538c9becae_8
                        value_99 = _Cell(value_98)
                        value_100 = local_t2p_l1575_20a0f2bf0e_9
                        value_101 = _Cell(value_100)
                        value_102 = local_t2p_l1576_0335a5efcf_10
                        value_103 = _Cell(value_102)
                        value_104 = _Vector([value_97, value_99, value_101, value_103], 4)
                        local_t2p_l1581_2d87df055c_104 = _Cell(value_104)
                        value_106 = local_t2p_l1581_2d87df055c_104
                        value_107 = value_106
                        value_108 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_94, value_95, value_107, "generateSetPatches", True, True)
                        raise _Return(value_108)
                    value_92()
                else:
                    pass
            except _Thrown as value_17:
                if value_17.type_key == "_exception_c1d32f4f198340":
                    local_t2p_l1582_c8f5bd2fef_108 = _Cell(value_17.value)
                else:
                    raise
        except BaseException as value_17:
            value_16 = value_17
        if not isinstance(value_16, (_Exit, _Abort)):
            try:
                with _Unwinding(state, value_16):
                    pass
            except BaseException as value_17:
                value_16 = value_17
        if value_16 is not None:
            raise value_16
        value_110 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        raise _Return(value_110)
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_77ff974cddf37ce0f2_119359ed1e = False
def fn____npm_cache_packages_77ff974cddf37ce0f2_119359ed1e(state, local_t2p_l1996_356c446084_0, local_t2p_l1997_acde40acd6_1, local_t2p_l1998_b44d98d499_2, local_t2p_l1999_8519d420e3_3, local_t2p_l2000_20f210833c_4, local_t2p_l2001_7ef093e21e_5, local_t2p_l2002_46b133a14b_6, local_t2p_l2003_7af383778a_7, local_t2p_l2004_c38ca3cb0f_8, local_t2p_l2005_5e6587bdf0_9, _by_value=False):
    "Generated function: fn____npm_cache_packages_77ff974cddf37ce0f2_119359ed1e"
    if not _by_value:
        local_t2p_l1996_356c446084_0 = local_t2p_l1996_356c446084_0._value if not local_t2p_l1996_356c446084_0._state else local_t2p_l1996_356c446084_0.get()
        local_t2p_l1997_acde40acd6_1 = local_t2p_l1997_acde40acd6_1._value if not local_t2p_l1997_acde40acd6_1._state else local_t2p_l1997_acde40acd6_1.get()
        local_t2p_l1998_b44d98d499_2 = local_t2p_l1998_b44d98d499_2._value if not local_t2p_l1998_b44d98d499_2._state else local_t2p_l1998_b44d98d499_2.get()
        local_t2p_l1999_8519d420e3_3 = local_t2p_l1999_8519d420e3_3._value if not local_t2p_l1999_8519d420e3_3._state else local_t2p_l1999_8519d420e3_3.get()
        local_t2p_l2000_20f210833c_4 = local_t2p_l2000_20f210833c_4._value if not local_t2p_l2000_20f210833c_4._state else local_t2p_l2000_20f210833c_4.get()
        local_t2p_l2001_7ef093e21e_5 = local_t2p_l2001_7ef093e21e_5._value if not local_t2p_l2001_7ef093e21e_5._state else local_t2p_l2001_7ef093e21e_5.get()
        local_t2p_l2002_46b133a14b_6 = local_t2p_l2002_46b133a14b_6._value if not local_t2p_l2002_46b133a14b_6._state else local_t2p_l2002_46b133a14b_6.get()
        local_t2p_l2003_7af383778a_7 = local_t2p_l2003_7af383778a_7._value if not local_t2p_l2003_7af383778a_7._state else local_t2p_l2003_7af383778a_7.get()
        local_t2p_l2005_5e6587bdf0_9 = local_t2p_l2005_5e6587bdf0_9._value if not local_t2p_l2005_5e6587bdf0_9._state else local_t2p_l2005_5e6587bdf0_9.get()
    global _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_119359ed1e, unit_51fda80c043a, unit_9efdf695ef3d
    if not _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_119359ed1e:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_npm_immer.units.dist.immer_de4d652390.functions import part_3 as unit_9efdf695ef3d
        _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_119359ed1e = True
    try:
        value_11 = local_t2p_l1996_356c446084_0
        value_12 = local_t2p_l1997_acde40acd6_1
        value_13 = local_t2p_l1998_b44d98d499_2
        value_14 = local_t2p_l1999_8519d420e3_3
        value_15 = local_t2p_l2000_20f210833c_4
        value_16 = local_t2p_l2001_7ef093e21e_5
        value_17 = local_t2p_l2005_5e6587bdf0_9
        value_18 = _Cell(value_17)
        value_19 = local_t2p_l2002_46b133a14b_6
        value_20 = _Cell(value_19)
        value_21 = local_t2p_l2003_7af383778a_7
        value_22 = _Cell(value_21)
        value_23 = local_t2p_l2005_5e6587bdf0_9
        value_24 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_23, 0.0, True)
        value_25 = unit_9efdf695ef3d.fn____npm_cache_packages_77ff974cddf37ce0f2_fba595dc4d(state, value_11, value_12, value_13, value_14, value_15, value_16, value_18, value_20, value_22, value_24, True)
        return value_25
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_77ff974cddf37ce0f2_a0364d7ebe = False
def fn____npm_cache_packages_77ff974cddf37ce0f2_a0364d7ebe(state, local_t2p_l2030_58e210c312_0, local_t2p_l2031_33834f0902_1, local_t2p_l2032_92ed1c5f80_2, local_t2p_l2033_b77441ff6e_3, local_t2p_l2034_c298b8b38f_4, _by_value=False):
    "Generated function: fn____npm_cache_packages_77ff974cddf37ce0f2_a0364d7ebe"
    if not _by_value:
        local_t2p_l2030_58e210c312_0 = local_t2p_l2030_58e210c312_0._value if not local_t2p_l2030_58e210c312_0._state else local_t2p_l2030_58e210c312_0.get()
        local_t2p_l2034_c298b8b38f_4 = local_t2p_l2034_c298b8b38f_4._value if not local_t2p_l2034_c298b8b38f_4._state else local_t2p_l2034_c298b8b38f_4.get()
    global _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_a0364d7ebe, unit_51fda80c043a, unit_73e301235121, unit_978244ecfe9e, unit_a28d0c353178, unit_a3f5c78ce292, unit_d79bc5f7d0bd, unit_de618a50001c, unit_f27a6b9cd6f7
    if not _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_a0364d7ebe:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_a0364d7ebe = True
    try:
        value_6 = local_t2p_l2034_c298b8b38f_4
        value_7 = unit_de618a50001c.fn_t2p_rt_core_ts_jsArrayOf_401150____0f13aff472(state, value_6, True)
        local_t2p_l2035_adac0e9c46_7 = value_7
        local_t2p_l2036_27cc9f395a_8 = _Cell(None, False)
        value_10 = None
        try:
            try:
                value_12 = local_t2p_l2035_adac0e9c46_7
                value_13 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsDestructureGet_401980___579aabc087(state, value_12, 0.0, True)
                local_t2p_l2036_27cc9f395a_8._value = value_13
                local_t2p_l2036_27cc9f395a_8._state = 0
            except _Thrown as value_11:
                if value_11.type_key == "_exception_e18b50ad06c684":
                    local_t2p_l2037_9cbfb3c1ef_13 = _Cell(value_11.value)
                    value_15 = None
                    try:
                        try:
                            def value_17():
                                nonlocal local_t2p_l2030_58e210c312_0, local_t2p_l2034_c298b8b38f_4
                                value_18 = None
                                try:
                                    try:
                                        value_20 = local_t2p_l2035_adac0e9c46_7
                                        value_21 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsDestructureClose_403239_28bf4dc6de(state, value_20, True)
                                    except _Thrown as value_19:
                                        if value_19.type_key == "_exception_e18b50ad06c684":
                                            local_t2p_l2038_28969877e9_21 = _Cell(value_19.value)
                                        else:
                                            raise
                                except BaseException as value_19:
                                    value_18 = value_19
                                if not isinstance(value_18, (_Exit, _Abort)):
                                    try:
                                        with _Unwinding(state, value_18):
                                            pass
                                    except BaseException as value_19:
                                        value_18 = value_19
                                if value_18 is not None:
                                    raise value_18
                            value_17()
                        except _Thrown as value_16:
                            if value_16.type_key == "_exception_e18b50ad06c684":
                                local_t2p_l2039_f8881fe749_22 = _Cell(value_16.value)
                            else:
                                raise
                    except BaseException as value_16:
                        value_15 = value_16
                    if not isinstance(value_15, (_Exit, _Abort)):
                        try:
                            with _Unwinding(state, value_15):
                                pass
                        except BaseException as value_16:
                            value_15 = value_16
                    if value_15 is not None:
                        raise value_15
                    value_24 = local_t2p_l2037_9cbfb3c1ef_13._value if not local_t2p_l2037_9cbfb3c1ef_13._state else local_t2p_l2037_9cbfb3c1ef_13.get()
                    raise _Thrown("_exception_e18b50ad06c684", value_24, True)
                else:
                    raise
        except BaseException as value_11:
            value_10 = value_11
        if not isinstance(value_10, (_Exit, _Abort)):
            try:
                with _Unwinding(state, value_10):
                    pass
            except BaseException as value_11:
                value_10 = value_11
        if value_10 is not None:
            raise value_10
        value_25 = local_t2p_l2036_27cc9f395a_8._value if not local_t2p_l2036_27cc9f395a_8._state else local_t2p_l2036_27cc9f395a_8.get()
        value_26 = value_25
        local_t2p_l2040_d7a048bb7f_26 = value_26
        local_t2p_l2041_07167ea18e_27 = _Cell(None, False)
        value_29 = None
        try:
            try:
                value_31 = local_t2p_l2035_adac0e9c46_7
                value_32 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsDestructureGet_401980___579aabc087(state, value_31, 1.0, True)
                local_t2p_l2041_07167ea18e_27._value = value_32
                local_t2p_l2041_07167ea18e_27._state = 0
            except _Thrown as value_30:
                if value_30.type_key == "_exception_e18b50ad06c684":
                    local_t2p_l2042_9a17d679af_32 = _Cell(value_30.value)
                    value_34 = None
                    try:
                        try:
                            def value_36():
                                nonlocal local_t2p_l2030_58e210c312_0, local_t2p_l2034_c298b8b38f_4
                                value_37 = None
                                try:
                                    try:
                                        value_39 = local_t2p_l2035_adac0e9c46_7
                                        value_40 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsDestructureClose_403239_28bf4dc6de(state, value_39, True)
                                    except _Thrown as value_38:
                                        if value_38.type_key == "_exception_e18b50ad06c684":
                                            local_t2p_l2043_6d6c4dfcc7_40 = _Cell(value_38.value)
                                        else:
                                            raise
                                except BaseException as value_38:
                                    value_37 = value_38
                                if not isinstance(value_37, (_Exit, _Abort)):
                                    try:
                                        with _Unwinding(state, value_37):
                                            pass
                                    except BaseException as value_38:
                                        value_37 = value_38
                                if value_37 is not None:
                                    raise value_37
                            value_36()
                        except _Thrown as value_35:
                            if value_35.type_key == "_exception_e18b50ad06c684":
                                local_t2p_l2044_452e0118f2_41 = _Cell(value_35.value)
                            else:
                                raise
                    except BaseException as value_35:
                        value_34 = value_35
                    if not isinstance(value_34, (_Exit, _Abort)):
                        try:
                            with _Unwinding(state, value_34):
                                pass
                        except BaseException as value_35:
                            value_34 = value_35
                    if value_34 is not None:
                        raise value_34
                    value_43 = local_t2p_l2042_9a17d679af_32._value if not local_t2p_l2042_9a17d679af_32._state else local_t2p_l2042_9a17d679af_32.get()
                    raise _Thrown("_exception_e18b50ad06c684", value_43, True)
                else:
                    raise
        except BaseException as value_30:
            value_29 = value_30
        if not isinstance(value_29, (_Exit, _Abort)):
            try:
                with _Unwinding(state, value_29):
                    pass
            except BaseException as value_30:
                value_29 = value_30
        if value_29 is not None:
            raise value_29
        value_44 = local_t2p_l2041_07167ea18e_27._value if not local_t2p_l2041_07167ea18e_27._state else local_t2p_l2041_07167ea18e_27.get()
        value_45 = value_44
        local_t2p_l2045_ad1b40c91f_45 = value_45
        value_47 = local_t2p_l2035_adac0e9c46_7
        value_48 = unit_73e301235121.fn_t2p_rt_core_ts_jsDestructureFinish_40290_ccf01f8cd9(state, value_47, 2.0, True)
        value_49 = local_t2p_l2040_d7a048bb7f_26
        value_50 = _Cell(value_49)
        value_51 = local_t2p_l2030_58e210c312_0
        value_52 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_51, True)
        value_53 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_54 = local_t2p_l2045_ad1b40c91f_45
        value_55 = _Cell(value_54)
        value_56 = _Vector([value_55], 1)
        local_t2p_l2046_ee3d8f2565_56 = _Cell(value_56)
        value_58 = local_t2p_l2046_ee3d8f2565_56
        value_59 = value_58
        value_60 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_52, value_53, value_59, "deepClonePatchValue", True, True)
        value_61 = _Cell(value_60)
        value_62 = _Vector([value_50, value_61], 2)
        local_t2p_l2047_e24c85f04c_62 = _Cell(value_62)
        value_64 = local_t2p_l2047_e24c85f04c_62
        value_65 = value_64
        value_66 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArrayNew_64670____2ea65cc3ef(state, value_65, True)
        raise _Return(value_66)
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_77ff974cddf37ce0f2_0611367cec = False
def fn____npm_cache_packages_77ff974cddf37ce0f2_0611367cec(state, local_t2p_l2136_a5b7911545_0, local_t2p_l2137_bb41b57ae8_1, local_t2p_l2138_70ba8f31e4_2, local_t2p_l2139_af7692fc3a_3, local_t2p_l2140_a332380b36_4, _by_value=False):
    "Generated function: fn____npm_cache_packages_77ff974cddf37ce0f2_0611367cec"
    if not _by_value:
        local_t2p_l2140_a332380b36_4 = local_t2p_l2140_a332380b36_4._value if not local_t2p_l2140_a332380b36_4._state else local_t2p_l2140_a332380b36_4.get()
    global _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_0611367cec, unit_978244ecfe9e, unit_d79bc5f7d0bd
    if not _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_0611367cec:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_0611367cec = True
    try:
        value_6 = "Cannot apply patch, path doesn't resolve: "
        value_7 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_6,))
        value_8 = local_t2p_l2140_a332380b36_4
        value_9 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_7, value_8, True)
        return value_9
        value_10 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_10
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_77ff974cddf37ce0f2_50b10a57af = False
def fn____npm_cache_packages_77ff974cddf37ce0f2_50b10a57af(state, local_t2p_l2149_7e8e6a5ec7_0, local_t2p_l2150_67249b4711_1, local_t2p_l2151_c22b369a8e_2, local_t2p_l2152_c7ee8a98fe_3, local_t2p_l2153_4c8d611b52_4, local_t2p_l2154_e34bf3a406_5, local_t2p_l2155_4d58ccb075_6, _by_value=False):
    "Generated function: fn____npm_cache_packages_77ff974cddf37ce0f2_50b10a57af"
    if not _by_value:
        local_t2p_l2149_7e8e6a5ec7_0 = local_t2p_l2149_7e8e6a5ec7_0._value if not local_t2p_l2149_7e8e6a5ec7_0._state else local_t2p_l2149_7e8e6a5ec7_0.get()
        local_t2p_l2154_e34bf3a406_5 = local_t2p_l2154_e34bf3a406_5._value if not local_t2p_l2154_e34bf3a406_5._state else local_t2p_l2154_e34bf3a406_5.get()
        local_t2p_l2155_4d58ccb075_6 = local_t2p_l2155_4d58ccb075_6._value if not local_t2p_l2155_4d58ccb075_6._state else local_t2p_l2155_4d58ccb075_6.get()
    global _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_50b10a57af, unit_73e301235121, unit_a28d0c353178, unit_d79bc5f7d0bd
    if not _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_50b10a57af:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_50b10a57af = True
    try:
        value_8 = local_t2p_l2149_7e8e6a5ec7_0
        value_9 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_8, True)
        value_10 = local_t2p_l2154_e34bf3a406_5
        value_11 = _Cell(value_10)
        value_12 = local_t2p_l2155_4d58ccb075_6
        value_13 = _Cell(value_12)
        value_14 = _Vector([value_11, value_13], 2)
        local_t2p_l2156_3417de69d5_14 = _Cell(value_14)
        value_16 = local_t2p_l2156_3417de69d5_14
        value_17 = value_16
        value_18 = unit_73e301235121.fn_t2p_rt_core_ts_jsConstruct_93262____3fd04064d5(state, value_9, value_17, True)
        return value_18
        value_19 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_19
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_77ff974cddf37ce0f2_c6b511198d = False
def fn____npm_cache_packages_77ff974cddf37ce0f2_c6b511198d(state, local_t2p_l2179_f924bfa8a1_0, local_t2p_l2180_de97ee5f90_1, local_t2p_l2181_74553be107_2, local_t2p_l2182_0f3b409b9e_3, local_t2p_l2183_8bc93859a1_4, local_t2p_l2184_9f42a4bd69_5, local_t2p_l2185_58c475bb7c_6, _by_value=False):
    "Generated function: fn____npm_cache_packages_77ff974cddf37ce0f2_c6b511198d"
    if not _by_value:
        local_t2p_l2179_f924bfa8a1_0 = local_t2p_l2179_f924bfa8a1_0._value if not local_t2p_l2179_f924bfa8a1_0._state else local_t2p_l2179_f924bfa8a1_0.get()
        local_t2p_l2184_9f42a4bd69_5 = local_t2p_l2184_9f42a4bd69_5._value if not local_t2p_l2184_9f42a4bd69_5._state else local_t2p_l2184_9f42a4bd69_5.get()
        local_t2p_l2185_58c475bb7c_6 = local_t2p_l2185_58c475bb7c_6._value if not local_t2p_l2185_58c475bb7c_6._state else local_t2p_l2185_58c475bb7c_6.get()
    global _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_c6b511198d, unit_73e301235121, unit_a28d0c353178, unit_d79bc5f7d0bd
    if not _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_c6b511198d:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_c6b511198d = True
    try:
        value_8 = local_t2p_l2179_f924bfa8a1_0
        value_9 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_8, True)
        value_10 = local_t2p_l2184_9f42a4bd69_5
        value_11 = _Cell(value_10)
        value_12 = local_t2p_l2185_58c475bb7c_6
        value_13 = _Cell(value_12)
        value_14 = _Vector([value_11, value_13], 2)
        local_t2p_l2186_5ac137252b_14 = _Cell(value_14)
        value_16 = local_t2p_l2186_5ac137252b_14
        value_17 = value_16
        value_18 = unit_73e301235121.fn_t2p_rt_core_ts_jsConstruct_93262____3fd04064d5(state, value_9, value_17, True)
        return value_18
        value_19 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_19
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_77ff974cddf37ce0f2_59da753872 = False
def fn____npm_cache_packages_77ff974cddf37ce0f2_59da753872(state, local_t2p_l2413_9752f6d49a_0, local_t2p_l2414_3b0b36a685_1, local_t2p_l2415_94af04defd_2, local_t2p_l2416_b193d931da_3, local_t2p_l2417_81cac4db57_4, local_t2p_l2418_b1236133c1_5, local_t2p_l2419_b020fd77bd_6, local_t2p_l2420_5f8d40f5de_7, _by_value=False):
    "Generated function: fn____npm_cache_packages_77ff974cddf37ce0f2_59da753872"
    if not _by_value:
        local_t2p_l2413_9752f6d49a_0 = local_t2p_l2413_9752f6d49a_0._value if not local_t2p_l2413_9752f6d49a_0._state else local_t2p_l2413_9752f6d49a_0.get()
        local_t2p_l2414_3b0b36a685_1 = local_t2p_l2414_3b0b36a685_1._value if not local_t2p_l2414_3b0b36a685_1._state else local_t2p_l2414_3b0b36a685_1.get()
        local_t2p_l2415_94af04defd_2 = local_t2p_l2415_94af04defd_2._value if not local_t2p_l2415_94af04defd_2._state else local_t2p_l2415_94af04defd_2.get()
        local_t2p_l2416_b193d931da_3 = local_t2p_l2416_b193d931da_3._value if not local_t2p_l2416_b193d931da_3._state else local_t2p_l2416_b193d931da_3.get()
        local_t2p_l2417_81cac4db57_4 = local_t2p_l2417_81cac4db57_4._value if not local_t2p_l2417_81cac4db57_4._state else local_t2p_l2417_81cac4db57_4.get()
        local_t2p_l2418_b1236133c1_5 = local_t2p_l2418_b1236133c1_5._value if not local_t2p_l2418_b1236133c1_5._state else local_t2p_l2418_b1236133c1_5.get()
        local_t2p_l2420_5f8d40f5de_7 = local_t2p_l2420_5f8d40f5de_7._value if not local_t2p_l2420_5f8d40f5de_7._state else local_t2p_l2420_5f8d40f5de_7.get()
    global _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_59da753872, unit_29c5323b51b8, unit_51fda80c043a
    if not _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_59da753872:
        from pcc_npm_immer.units.dist.immer_de4d652390.functions import part_6 as unit_29c5323b51b8
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_59da753872 = True
    try:
        value_9 = local_t2p_l2413_9752f6d49a_0
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l2414_3b0b36a685_1
        value_12 = local_t2p_l2415_94af04defd_2
        value_13 = local_t2p_l2416_b193d931da_3
        value_14 = local_t2p_l2420_5f8d40f5de_7
        value_15 = _Cell(value_14)
        value_16 = local_t2p_l2417_81cac4db57_4
        value_17 = _Cell(value_16)
        value_18 = local_t2p_l2418_b1236133c1_5
        value_19 = _Cell(value_18)
        value_20 = local_t2p_l2420_5f8d40f5de_7
        value_21 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_20, 0.0, True)
        value_22 = _Cell(value_21)
        value_23 = local_t2p_l2420_5f8d40f5de_7
        value_24 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_23, 1.0, True)
        value_25 = local_t2p_l2420_5f8d40f5de_7
        value_26 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_25, 2.0, True)
        value_27 = _Cell(value_26)
        value_28 = unit_29c5323b51b8.fn____npm_cache_packages_77ff974cddf37ce0f2_7bc19e4679(state, value_10, value_11, value_12, value_13, value_15, value_17, value_19, value_22, value_24, value_27, True)
        return value_28
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_77ff974cddf37ce0f2_d7e91d33fd = False
def fn____npm_cache_packages_77ff974cddf37ce0f2_d7e91d33fd(state, local_t2p_l2602_68ee85f8b3_0, local_t2p_l2603_084089738a_1, local_t2p_l2604_3f0dd93e69_2, local_t2p_l2605_62ffa0b13a_3, local_t2p_l2606_482246a2f6_4, _by_value=False):
    "Generated function: fn____npm_cache_packages_77ff974cddf37ce0f2_d7e91d33fd"
    if not _by_value:
        local_t2p_l2605_62ffa0b13a_3 = local_t2p_l2605_62ffa0b13a_3._value if not local_t2p_l2605_62ffa0b13a_3._state else local_t2p_l2605_62ffa0b13a_3.get()
    global _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_d7e91d33fd, unit_51fda80c043a, unit_7b3fe7ddb961, unit_ac2a4879f67a, unit_d79bc5f7d0bd
    if not _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_d7e91d33fd:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_d7e91d33fd = True
    try:
        value_6 = local_t2p_l2605_62ffa0b13a_3
        local_t2p_l2607_9cdcf8c05f_6 = value_6
        value_8 = local_t2p_l2607_9cdcf8c05f_6
        value_9 = "entries"
        value_10 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_9,))
        value_11 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_8, value_10, True)
        local_t2p_l2608_4d9e846211_11 = value_11
        value_13 = local_t2p_l2607_9cdcf8c05f_6
        value_14 = local_t2p_l2608_4d9e846211_11
        value_15 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_13, value_14, True)
        local_t2p_l2609_de61bbf02c_15 = value_15
        value_17 = local_t2p_l2609_de61bbf02c_15
        value_18 = local_t2p_l2607_9cdcf8c05f_6
        value_19 = local_t2p_l2608_4d9e846211_11
        value_20 = _Vector([], 0)
        local_t2p_l2610_fca7191765_20 = _Cell(value_20)
        value_22 = local_t2p_l2610_fca7191765_20
        value_23 = value_22
        value_24 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_17, value_18, value_19, value_23, True)
        value_25 = value_24
        return value_25
        value_26 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_26
        return None
    except _Return as returned:
        return returned.value

def fn____npm_cache_packages_77ff974cddf37ce0f2_f3ed0471ca(state, local_t2p_l2611_006dd8deff_0, local_t2p_l2612_d68874409b_1, local_t2p_l2613_c60f8bb757_2, local_t2p_l2614_64b6db43fa_3, local_t2p_l2615_2f658c6c21_4, local_t2p_l2616_97124c5666_5, _by_value=False):
    "Generated function: fn____npm_cache_packages_77ff974cddf37ce0f2_f3ed0471ca"
    if not _by_value:
        local_t2p_l2611_006dd8deff_0 = local_t2p_l2611_006dd8deff_0._value if not local_t2p_l2611_006dd8deff_0._state else local_t2p_l2611_006dd8deff_0.get()
        local_t2p_l2612_d68874409b_1 = local_t2p_l2612_d68874409b_1._value if not local_t2p_l2612_d68874409b_1._state else local_t2p_l2612_d68874409b_1.get()
        local_t2p_l2613_c60f8bb757_2 = local_t2p_l2613_c60f8bb757_2._value if not local_t2p_l2613_c60f8bb757_2._state else local_t2p_l2613_c60f8bb757_2.get()
        local_t2p_l2614_64b6db43fa_3 = local_t2p_l2614_64b6db43fa_3._value if not local_t2p_l2614_64b6db43fa_3._state else local_t2p_l2614_64b6db43fa_3.get()
        local_t2p_l2615_2f658c6c21_4 = local_t2p_l2615_2f658c6c21_4._value if not local_t2p_l2615_2f658c6c21_4._state else local_t2p_l2615_2f658c6c21_4.get()
    try:
        value_7 = local_t2p_l2611_006dd8deff_0
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l2612_d68874409b_1
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l2613_c60f8bb757_2
        value_12 = _Cell(value_11)
        value_13 = local_t2p_l2615_2f658c6c21_4
        value_14 = local_t2p_l2614_64b6db43fa_3
        value_15 = _Cell(value_14)
        value_16 = fn____npm_cache_packages_77ff974cddf37ce0f2_d7e91d33fd(state, value_8, value_10, value_12, value_13, value_15, True)
        return value_16
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_77ff974cddf37ce0f2_91124cebca = False
def fn____npm_cache_packages_77ff974cddf37ce0f2_91124cebca(state, local_t2p_l2772_2f3dbbb2c9_0, local_t2p_l2773_6a20345c5f_1, local_t2p_l2774_9c6f0d3278_2, local_t2p_l2775_f58ca8aef3_3, local_t2p_l2776_5b73c7619d_4, _by_value=False):
    "Generated function: fn____npm_cache_packages_77ff974cddf37ce0f2_91124cebca"
    if not _by_value:
        local_t2p_l2773_6a20345c5f_1 = local_t2p_l2773_6a20345c5f_1._value if not local_t2p_l2773_6a20345c5f_1._state else local_t2p_l2773_6a20345c5f_1.get()
        local_t2p_l2774_9c6f0d3278_2 = local_t2p_l2774_9c6f0d3278_2._value if not local_t2p_l2774_9c6f0d3278_2._state else local_t2p_l2774_9c6f0d3278_2.get()
        local_t2p_l2775_f58ca8aef3_3 = local_t2p_l2775_f58ca8aef3_3._value if not local_t2p_l2775_f58ca8aef3_3._state else local_t2p_l2775_f58ca8aef3_3.get()
    global _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_91124cebca, unit_014911dcc996, unit_3d0c4d3b503e, unit_51fda80c043a, unit_7b3fe7ddb961, unit_978244ecfe9e, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_d79bc5f7d0bd, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_91124cebca:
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
        _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_91124cebca = True
    try:
        value_6 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "state", False, True)
        local_t2p_l2777_fe9804094c_6 = value_6
        value_8 = local_t2p_l2777_fe9804094c_6
        value_9 = local_t2p_l2775_f58ca8aef3_3
        value_10 = state.global____npm_cache_packages_77ff974cddf37ce0f2_978b8cd868
        value_10 = value_10._value if not value_10._state else value_10.get()
        value_11 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_10, "DRAFT_STATE", True)
        value_12 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsGetKey_358758____d3e7ff3efc(state, value_9, value_11, True)
        value_13 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_8, value_12, True)
        value_14 = local_t2p_l2774_9c6f0d3278_2
        value_15 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_14, True)
        value_16 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_17 = local_t2p_l2777_fe9804094c_6
        value_18 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_17, True)
        value_19 = _Cell(value_18)
        value_20 = _Vector([value_19], 1)
        local_t2p_l2778_f72c3ae2ed_20 = _Cell(value_20)
        value_22 = local_t2p_l2778_f72c3ae2ed_20
        value_23 = value_22
        value_24 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_15, value_16, value_23, "assertUnrevoked", True, True)
        value_25 = local_t2p_l2773_6a20345c5f_1
        value_26 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_25, True)
        value_27 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_28 = local_t2p_l2777_fe9804094c_6
        value_29 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_28, True)
        value_30 = _Cell(value_29)
        value_31 = _Vector([value_30], 1)
        local_t2p_l2779_f1688a00a4_31 = _Cell(value_31)
        value_33 = local_t2p_l2779_f1688a00a4_31
        value_34 = value_33
        value_35 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_26, value_27, value_34, "prepareSetCopy", True, True)
        value_36 = local_t2p_l2777_fe9804094c_6
        value_37 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_36, True)
        value_38 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_37, "copy_", True)
        local_t2p_l2780_f94fce7664_38 = value_38
        value_40 = local_t2p_l2780_f94fce7664_38
        value_41 = "values"
        value_42 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_41,))
        value_43 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_40, value_42, True)
        local_t2p_l2781_9e59dacc4d_43 = value_43
        value_45 = local_t2p_l2780_f94fce7664_38
        value_46 = local_t2p_l2781_9e59dacc4d_43
        value_47 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_45, value_46, True)
        local_t2p_l2782_f8b153b9a7_47 = value_47
        value_49 = local_t2p_l2782_f8b153b9a7_47
        value_50 = local_t2p_l2780_f94fce7664_38
        value_51 = local_t2p_l2781_9e59dacc4d_43
        value_52 = _Vector([], 0)
        local_t2p_l2783_ca3cacd1eb_52 = _Cell(value_52)
        value_54 = local_t2p_l2783_ca3cacd1eb_52
        value_55 = value_54
        value_56 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_49, value_50, value_51, value_55, True)
        value_57 = value_56
        return value_57
        value_58 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_58
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_77ff974cddf37ce0f2_2e84d5ddae = False
def fn____npm_cache_packages_77ff974cddf37ce0f2_2e84d5ddae(state, local_t2p_l2802_7dd8cf4d89_0, local_t2p_l2803_0569d49b4d_1, local_t2p_l2804_adede86484_2, local_t2p_l2805_e6992b8e8d_3, local_t2p_l2806_5ddb714e46_4, local_t2p_l2807_c88bc5687f_5, _by_value=False):
    "Generated function: fn____npm_cache_packages_77ff974cddf37ce0f2_2e84d5ddae"
    if not _by_value:
        local_t2p_l2802_7dd8cf4d89_0 = local_t2p_l2802_7dd8cf4d89_0._value if not local_t2p_l2802_7dd8cf4d89_0._state else local_t2p_l2802_7dd8cf4d89_0.get()
        local_t2p_l2803_0569d49b4d_1 = local_t2p_l2803_0569d49b4d_1._value if not local_t2p_l2803_0569d49b4d_1._state else local_t2p_l2803_0569d49b4d_1.get()
        local_t2p_l2804_adede86484_2 = local_t2p_l2804_adede86484_2._value if not local_t2p_l2804_adede86484_2._state else local_t2p_l2804_adede86484_2.get()
        local_t2p_l2805_e6992b8e8d_3 = local_t2p_l2805_e6992b8e8d_3._value if not local_t2p_l2805_e6992b8e8d_3._state else local_t2p_l2805_e6992b8e8d_3.get()
        local_t2p_l2806_5ddb714e46_4 = local_t2p_l2806_5ddb714e46_4._value if not local_t2p_l2806_5ddb714e46_4._state else local_t2p_l2806_5ddb714e46_4.get()
    global _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_2e84d5ddae, unit_e3b8b841a18a
    if not _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_2e84d5ddae:
        from pcc_npm_immer.units.dist.immer_de4d652390.functions import part_8 as unit_e3b8b841a18a
        _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_2e84d5ddae = True
    try:
        value_7 = local_t2p_l2802_7dd8cf4d89_0
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l2803_0569d49b4d_1
        value_10 = local_t2p_l2804_adede86484_2
        value_11 = local_t2p_l2806_5ddb714e46_4
        value_12 = local_t2p_l2805_e6992b8e8d_3
        value_13 = _Cell(value_12)
        value_14 = unit_e3b8b841a18a.fn____npm_cache_packages_77ff974cddf37ce0f2_63a579aa28(state, value_8, value_9, value_10, value_11, value_13, True)
        return value_14
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_77ff974cddf37ce0f2_8fe4f65a65 = False
def fn____npm_cache_packages_77ff974cddf37ce0f2_8fe4f65a65(state):
    "Generated function: fn____npm_cache_packages_77ff974cddf37ce0f2_8fe4f65a65"
    global _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_8fe4f65a65, unit_73e301235121, unit_c3722fe670d9
    if not _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_8fe4f65a65:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_npm_immer.units.dist.immer_de4d652390.functions import part_7 as unit_c3722fe670d9
        _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_8fe4f65a65 = True
    try:
        def value_1():
            def invoke(argument0, argument1, argument2, argument3):
                return unit_c3722fe670d9.fn____npm_cache_packages_77ff974cddf37ce0f2_500a398755(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
            def clone():
                return value_1()
            return _Function(unit_c3722fe670d9.fn____npm_cache_packages_77ff974cddf37ce0f2_500a398755, invoke, clone, state._function_code(unit_c3722fe670d9.fn____npm_cache_packages_77ff974cddf37ce0f2_500a398755), (state, ))
        value_2 = value_1()
        value_3 = unit_73e301235121.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_4417b5a705(state, "___npm_cache_packages_77ff974cddf37ce0f28ebf3d80cde63ead56357d81f2962cbbb78e462b5dc32036b01b9b9d397795a625064e2c5d8e4551ae6a4d91810cf2480956efab38e56f_package_dist_immer_mjs:37722", "castDraft", 1.0, "", True, True, value_2, True)
        return value_3
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_77ff974cddf37ce0f2_8306637ea7 = False
def fn____npm_cache_packages_77ff974cddf37ce0f2_8306637ea7(state):
    "Generated function: fn____npm_cache_packages_77ff974cddf37ce0f2_8306637ea7"
    global _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_8306637ea7, unit_014911dcc996
    if not _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_8306637ea7:
        from pcc_npm_immer.units.dist import immer_de4d652390 as unit_014911dcc996
        _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_8306637ea7 = True
    _leaf_result = None
    value_1 = state.global____npm_cache_packages_77ff974cddf37ce0f2_afd67f157c
    value_1 = value_1._value if not value_1._state else value_1.get()
    _leaf_result = value_1
    return _leaf_result

_linked_fn____npm_cache_packages_77ff974cddf37ce0f2_77f75fa214 = False
def fn____npm_cache_packages_77ff974cddf37ce0f2_77f75fa214(state):
    "Generated function: fn____npm_cache_packages_77ff974cddf37ce0f2_77f75fa214"
    global _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_77f75fa214, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_77f75fa214:
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_77f75fa214 = True
    try:
        value_1 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleVarCell_5723____00f4678e59(state, "setAutoFreeze", True)
        return value_1
        return None
    except _Return as returned:
        return returned.value
