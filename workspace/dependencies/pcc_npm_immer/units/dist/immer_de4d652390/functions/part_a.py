# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_npm_immer._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _leave, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_npm_immer import _values as _storage
_linked_fn____npm_cache_packages_77ff974cddf37ce0f2_a4d87e9e5f = False
def fn____npm_cache_packages_77ff974cddf37ce0f2_a4d87e9e5f(state, local_t2p_l317_421895d534_0, local_t2p_l318_9016ab678c_1, local_t2p_l319_55f9447d0a_2, local_t2p_l320_011cf9de93_3, _by_value=False):
    "Generated function: fn____npm_cache_packages_77ff974cddf37ce0f2_a4d87e9e5f"
    if not _by_value:
        local_t2p_l320_011cf9de93_3 = local_t2p_l320_011cf9de93_3._value if not local_t2p_l320_011cf9de93_3._state else local_t2p_l320_011cf9de93_3.get()
    global _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_a4d87e9e5f, unit_36bf0d881db7, unit_4d89f1d7a209, unit_51fda80c043a, unit_73e301235121, unit_7b3fe7ddb961, unit_92e2750ee2ae, unit_978244ecfe9e, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_d79bc5f7d0bd
    if not _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_a4d87e9e5f:
        from pcc_npm_immer.units.dist.immer_de4d652390.functions import part_5 as unit_36bf0d881db7
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_npm_immer.units.dist.immer_de4d652390.functions import part_b as unit_92e2750ee2ae
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_a4d87e9e5f = True
    try:
        def value_5():
            def invoke(argument0, argument1, argument2, argument3):
                return unit_92e2750ee2ae.fn____npm_cache_packages_77ff974cddf37ce0f2_280def20b7(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
            def clone():
                return value_5()
            return _Function(unit_92e2750ee2ae.fn____npm_cache_packages_77ff974cddf37ce0f2_280def20b7, invoke, clone, state._function_code(unit_92e2750ee2ae.fn____npm_cache_packages_77ff974cddf37ce0f2_280def20b7), (state, ))
        value_6 = value_5()
        value_7 = unit_73e301235121.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_4417b5a705(state, "___npm_cache_packages_77ff974cddf37ce0f28ebf3d80cde63ead56357d81f2962cbbb78e462b5dc32036b01b9b9d397795a625064e2c5d8e4551ae6a4d91810cf2480956efab38e56f_package_dist_immer_mjs:7619", "leaveScope", 1.0, "", True, True, value_6, True)
        value_8 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_9 = local_t2p_l320_011cf9de93_3
        value_10 = _Cell(value_9)
        value_11 = _Vector([value_10], 1)
        local_t2p_l321_fbd27d887b_11 = _Cell(value_11)
        value_13 = local_t2p_l321_fbd27d887b_11
        value_14 = value_13
        value_15 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_7, value_8, value_14, "leaveScope", True, True)
        value_16 = local_t2p_l320_011cf9de93_3
        value_17 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_16, "drafts_", True)
        local_t2p_l322_de35ee4485_17 = value_17
        value_19 = local_t2p_l322_de35ee4485_17
        value_20 = "forEach"
        value_21 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_20,))
        value_22 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_19, value_21, True)
        local_t2p_l323_ed570822ba_22 = value_22
        value_24 = local_t2p_l322_de35ee4485_17
        value_25 = local_t2p_l323_ed570822ba_22
        value_26 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_24, value_25, True)
        local_t2p_l324_b4cf9a5979_26 = value_26
        value_28 = local_t2p_l324_b4cf9a5979_26
        value_29 = local_t2p_l322_de35ee4485_17
        value_30 = local_t2p_l323_ed570822ba_22
        def value_31():
            def invoke(argument0, argument1, argument2, argument3):
                return unit_36bf0d881db7.fn____npm_cache_packages_77ff974cddf37ce0f2_60791b4d32(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
            def clone():
                return value_31()
            return _Function(unit_36bf0d881db7.fn____npm_cache_packages_77ff974cddf37ce0f2_60791b4d32, invoke, clone, state._function_code(unit_36bf0d881db7.fn____npm_cache_packages_77ff974cddf37ce0f2_60791b4d32), (state, ))
        value_32 = value_31()
        value_33 = unit_73e301235121.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_4417b5a705(state, "___npm_cache_packages_77ff974cddf37ce0f28ebf3d80cde63ead56357d81f2962cbbb78e462b5dc32036b01b9b9d397795a625064e2c5d8e4551ae6a4d91810cf2480956efab38e56f_package_dist_immer_mjs:7811", "revokeDraft", 1.0, "", True, True, value_32, True)
        value_34 = _Cell(value_33)
        value_35 = _Vector([value_34], 1)
        local_t2p_l325_70cef00322_35 = _Cell(value_35)
        value_37 = local_t2p_l325_70cef00322_35
        value_38 = value_37
        value_39 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_28, value_29, value_30, value_38, True)
        value_40 = value_39
        value_41 = local_t2p_l320_011cf9de93_3
        local_t2p_l326_c078a6d1d4_41 = value_41
        value_43 = "drafts_"
        value_44 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_43,))
        local_t2p_l327_e6eb69a503_44 = value_44
        value_46 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_1
        local_t2p_l328_670452ffce_46 = value_46
        value_48 = local_t2p_l326_c078a6d1d4_41
        value_49 = local_t2p_l327_e6eb69a503_44
        value_50 = local_t2p_l328_670452ffce_46
        value_51 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSetKeyMode_354490____2404afdcf5(state, value_48, value_49, value_50, True, True)
        value_52 = local_t2p_l328_670452ffce_46
        value_53 = value_52
        value_54 = value_53
        value_55 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_55
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_77ff974cddf37ce0f2_2ad13b4e30 = False
def fn____npm_cache_packages_77ff974cddf37ce0f2_2ad13b4e30(state, local_t2p_l755_ee96717f92_0, local_t2p_l756_af3588b420_1, local_t2p_l757_7ae637eae5_2, local_t2p_l758_dbb6fcd482_3, _by_value=False):
    "Generated function: fn____npm_cache_packages_77ff974cddf37ce0f2_2ad13b4e30"
    if not _by_value:
        local_t2p_l755_ee96717f92_0 = local_t2p_l755_ee96717f92_0._value if not local_t2p_l755_ee96717f92_0._state else local_t2p_l755_ee96717f92_0.get()
        local_t2p_l756_af3588b420_1 = local_t2p_l756_af3588b420_1._value if not local_t2p_l756_af3588b420_1._state else local_t2p_l756_af3588b420_1.get()
        local_t2p_l757_7ae637eae5_2 = local_t2p_l757_7ae637eae5_2._value if not local_t2p_l757_7ae637eae5_2._state else local_t2p_l757_7ae637eae5_2.get()
        local_t2p_l758_dbb6fcd482_3 = local_t2p_l758_dbb6fcd482_3._value if not local_t2p_l758_dbb6fcd482_3._state else local_t2p_l758_dbb6fcd482_3.get()
    global _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_2ad13b4e30, unit_36bf0d881db7, unit_51fda80c043a
    if not _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_2ad13b4e30:
        from pcc_npm_immer.units.dist.immer_de4d652390.functions import part_5 as unit_36bf0d881db7
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_2ad13b4e30 = True
    try:
        value_5 = local_t2p_l758_dbb6fcd482_3
        value_6 = _Cell(value_5)
        value_7 = local_t2p_l755_ee96717f92_0
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l756_af3588b420_1
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l757_7ae637eae5_2
        value_12 = _Cell(value_11)
        value_13 = local_t2p_l758_dbb6fcd482_3
        value_14 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_13, 0.0, True)
        value_15 = unit_36bf0d881db7.fn____npm_cache_packages_77ff974cddf37ce0f2_ef6e62f514(state, value_6, value_8, value_10, value_12, value_14, True)
        return value_15
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_77ff974cddf37ce0f2_1e61680eef = False
def fn____npm_cache_packages_77ff974cddf37ce0f2_1e61680eef(state, local_t2p_l836_70b0063153_0, local_t2p_l837_b176fe1916_1, local_t2p_l838_d87e7a1018_2, local_t2p_l839_a396722b54_3, _by_value=False):
    "Generated function: fn____npm_cache_packages_77ff974cddf37ce0f2_1e61680eef"
    if not _by_value:
        local_t2p_l836_70b0063153_0 = local_t2p_l836_70b0063153_0._value if not local_t2p_l836_70b0063153_0._state else local_t2p_l836_70b0063153_0.get()
        local_t2p_l837_b176fe1916_1 = local_t2p_l837_b176fe1916_1._value if not local_t2p_l837_b176fe1916_1._state else local_t2p_l837_b176fe1916_1.get()
        local_t2p_l839_a396722b54_3 = local_t2p_l839_a396722b54_3._value if not local_t2p_l839_a396722b54_3._state else local_t2p_l839_a396722b54_3.get()
    global _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_1e61680eef, unit_2bc0b27e3f94, unit_51fda80c043a
    if not _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_1e61680eef:
        from pcc_npm_immer.units.dist.immer_de4d652390.functions import part_f as unit_2bc0b27e3f94
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_1e61680eef = True
    try:
        value_5 = local_t2p_l837_b176fe1916_1
        value_6 = _Cell(value_5)
        value_7 = local_t2p_l839_a396722b54_3
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l836_70b0063153_0
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l839_a396722b54_3
        value_12 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_11, 0.0, True)
        value_13 = local_t2p_l839_a396722b54_3
        value_14 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_13, 1.0, True)
        value_15 = unit_2bc0b27e3f94.fn____npm_cache_packages_77ff974cddf37ce0f2_b5b34980fe(state, value_6, value_8, value_10, value_12, value_14, True)
        return value_15
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_77ff974cddf37ce0f2_8fa96277dd = False
def fn____npm_cache_packages_77ff974cddf37ce0f2_8fa96277dd(state, local_t2p_l1269_3d3f5a42c0_0, local_t2p_l1270_8ea8a6f395_1, local_t2p_l1271_b9456dd8da_2, _by_value=False):
    "Generated function: fn____npm_cache_packages_77ff974cddf37ce0f2_8fa96277dd"
    if not _by_value:
        local_t2p_l1270_8ea8a6f395_1 = local_t2p_l1270_8ea8a6f395_1._value if not local_t2p_l1270_8ea8a6f395_1._state else local_t2p_l1270_8ea8a6f395_1.get()
        local_t2p_l1271_b9456dd8da_2 = local_t2p_l1271_b9456dd8da_2._value if not local_t2p_l1271_b9456dd8da_2._state else local_t2p_l1271_b9456dd8da_2.get()
    global _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_8fa96277dd, unit_4d89f1d7a209, unit_d79bc5f7d0bd
    if not _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_8fa96277dd:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_8fa96277dd = True
    try:
        value_4 = local_t2p_l1270_8ea8a6f395_1
        local_t2p_l1272_9f2f24446b_4 = value_4
        value_6 = "useStrictShallowCopy_"
        value_7 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_6,))
        local_t2p_l1273_f9a4ae6046_7 = value_7
        value_9 = local_t2p_l1271_b9456dd8da_2
        local_t2p_l1274_8901729a71_9 = value_9
        value_11 = local_t2p_l1272_9f2f24446b_4
        value_12 = local_t2p_l1273_f9a4ae6046_7
        value_13 = local_t2p_l1274_8901729a71_9
        value_14 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSetKeyMode_354490____2404afdcf5(state, value_11, value_12, value_13, True, True)
        value_15 = local_t2p_l1274_8901729a71_9
        value_16 = value_15
        value_17 = value_16
        value_18 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_18
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_77ff974cddf37ce0f2_6143f5984a = False
def fn____npm_cache_packages_77ff974cddf37ce0f2_6143f5984a(state, local_t2p_l1289_4acf7b4858_0, local_t2p_l1290_1f4f246d68_1, local_t2p_l1291_6c83bfb5c3_2, _by_value=False):
    "Generated function: fn____npm_cache_packages_77ff974cddf37ce0f2_6143f5984a"
    if not _by_value:
        local_t2p_l1289_4acf7b4858_0 = local_t2p_l1289_4acf7b4858_0._value if not local_t2p_l1289_4acf7b4858_0._state else local_t2p_l1289_4acf7b4858_0.get()
        local_t2p_l1290_1f4f246d68_1 = local_t2p_l1290_1f4f246d68_1._value if not local_t2p_l1290_1f4f246d68_1._state else local_t2p_l1290_1f4f246d68_1.get()
    global _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_6143f5984a, unit_609a8d483fcd
    if not _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_6143f5984a:
        from pcc_npm_immer.units.dist.immer_de4d652390.functions import part_c as unit_609a8d483fcd
        _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_6143f5984a = True
    try:
        value_4 = local_t2p_l1289_4acf7b4858_0
        value_5 = _Cell(value_4)
        value_6 = local_t2p_l1290_1f4f246d68_1
        value_7 = unit_609a8d483fcd.fn____npm_cache_packages_77ff974cddf37ce0f2_0c3530cae9(state, value_5, value_6, True)
        return value_7
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_77ff974cddf37ce0f2_085b8adef1 = False
def fn____npm_cache_packages_77ff974cddf37ce0f2_085b8adef1(state, local_t2p_l1379_4a04cc4616_0, local_t2p_l1380_0cf11bbdad_1, local_t2p_l1381_01a430b33d_2, local_t2p_l1382_39d7107cdb_3, local_t2p_l1383_af411e62a2_4, local_t2p_l1384_fdd4fd397e_5, local_t2p_l1385_7ba36f6e3a_6, local_t2p_l1386_3afbee3b07_7, _by_value=False):
    "Generated function: fn____npm_cache_packages_77ff974cddf37ce0f2_085b8adef1"
    if not _by_value:
        local_t2p_l1379_4a04cc4616_0 = local_t2p_l1379_4a04cc4616_0._value if not local_t2p_l1379_4a04cc4616_0._state else local_t2p_l1379_4a04cc4616_0.get()
        local_t2p_l1380_0cf11bbdad_1 = local_t2p_l1380_0cf11bbdad_1._value if not local_t2p_l1380_0cf11bbdad_1._state else local_t2p_l1380_0cf11bbdad_1.get()
        local_t2p_l1384_fdd4fd397e_5 = local_t2p_l1384_fdd4fd397e_5._value if not local_t2p_l1384_fdd4fd397e_5._state else local_t2p_l1384_fdd4fd397e_5.get()
        local_t2p_l1386_3afbee3b07_7 = local_t2p_l1386_3afbee3b07_7._value if not local_t2p_l1386_3afbee3b07_7._state else local_t2p_l1386_3afbee3b07_7.get()
    global _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_085b8adef1, unit_014911dcc996, unit_51fda80c043a, unit_609a8d483fcd, unit_73e301235121, unit_76991e6ba1af, unit_7b3fe7ddb961, unit_92e2750ee2ae, unit_96befe66df6e, unit_978244ecfe9e, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_c3722fe670d9, unit_c5fed1039dd5, unit_d3902b21be09, unit_d79bc5f7d0bd, unit_e3b8b841a18a, unit_eb829ee37b31, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_085b8adef1:
        from pcc_npm_immer.units.dist import immer_de4d652390 as unit_014911dcc996
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_npm_immer.units.dist.immer_de4d652390.functions import part_c as unit_609a8d483fcd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_npm_immer.units.dist.immer_de4d652390.functions import part_4 as unit_76991e6ba1af
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_npm_immer.units.dist.immer_de4d652390.functions import part_b as unit_92e2750ee2ae
        from pcc_npm_immer.units.dist.immer_de4d652390.functions import part_9 as unit_96befe66df6e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_npm_immer.units.dist.immer_de4d652390.functions import part_7 as unit_c3722fe670d9
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_npm_immer.units.dist.immer_de4d652390.functions import part_0 as unit_d3902b21be09
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_npm_immer.units.dist.immer_de4d652390.functions import part_8 as unit_e3b8b841a18a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_085b8adef1 = True
    try:
        value_9 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "result", True, True)
        local_t2p_l1387_105cce1737_9 = value_9
        value_11 = local_t2p_l1384_fdd4fd397e_5
        value_12 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsTypeof_133334____fcc7812e26(state, value_11, True)
        value_13 = value_12
        value_14 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_13,))
        value_15 = "function"
        value_16 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_15,))
        value_17 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_14, value_16, True)
        value_18 = value_17
        value_19 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_18,))
        local_t2p_l1388_4c3a0f93fa_19 = value_19
        value_21 = local_t2p_l1388_4c3a0f93fa_19
        value_22 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_21, True)
        if value_22:
            value_24 = local_t2p_l1385_7ba36f6e3a_6._value if not local_t2p_l1385_7ba36f6e3a_6._state else local_t2p_l1385_7ba36f6e3a_6.get()
            value_25 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsTypeof_133334____fcc7812e26(state, value_24, True)
            value_26 = value_25
            value_27 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_26,))
            value_28 = "function"
            value_29 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_28,))
            value_30 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_27, value_29, True)
            value_31 = not (value_30)
            value_32 = value_31
            value_33 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_32,))
            value_23 = value_33
        else:
            value_34 = local_t2p_l1388_4c3a0f93fa_19
            value_23 = value_34
        value_35 = value_23
        value_36 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_35, True)
        if value_36:
            value_37 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "defaultBase", False, True)
            local_t2p_l1389_9c7da1fcaa_37 = value_37
            value_39 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "self", False, True)
            local_t2p_l1390_68d6b882e2_39 = value_39
            value_41 = local_t2p_l1389_9c7da1fcaa_37
            value_42 = local_t2p_l1385_7ba36f6e3a_6._value if not local_t2p_l1385_7ba36f6e3a_6._state else local_t2p_l1385_7ba36f6e3a_6.get()
            value_43 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_41, value_42, True)
            value_44 = local_t2p_l1384_fdd4fd397e_5
            local_t2p_l1391_81777cf70c_44 = value_44
            value_46 = local_t2p_l1391_81777cf70c_44
            local_t2p_l1385_7ba36f6e3a_6._value = value_46
            local_t2p_l1385_7ba36f6e3a_6._state = 0
            value_47 = local_t2p_l1391_81777cf70c_44
            value_48 = value_47
            value_49 = value_48
            value_50 = local_t2p_l1390_68d6b882e2_39
            value_51 = local_t2p_l1380_0cf11bbdad_1
            value_52 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_50, value_51, True)
            value_53 = local_t2p_l1379_4a04cc4616_0
            value_54 = _Cell(value_53)
            value_55 = local_t2p_l1385_7ba36f6e3a_6
            value_56 = _Cell(value_55)
            value_57 = local_t2p_l1389_9c7da1fcaa_37
            value_58 = _Cell(value_57)
            value_59 = local_t2p_l1390_68d6b882e2_39
            value_60 = _Cell(value_59)
            def value_61(capture0, capture1, capture2, capture3):
                def invoke(argument4, argument5, argument6, argument7):
                    return unit_609a8d483fcd.fn____npm_cache_packages_77ff974cddf37ce0f2_5843fd6b89(state, capture0, capture1, capture2, capture3, _Cell(argument4), _Cell(argument5), _Cell(argument6), _Cell(argument7))
                def clone():
                    value_62 = capture0._value if not capture0._state else capture0.get()
                    value_63 = _Cell(value_62)
                    value_64 = capture1._value if not capture1._state else capture1.get()
                    value_65 = _Cell(value_64)
                    value_66 = capture2._value if not capture2._state else capture2.get()
                    value_67 = _Cell(value_66)
                    value_68 = capture3._value if not capture3._state else capture3.get()
                    value_69 = _Cell(value_68)
                    return value_61(value_63, value_65, value_67, value_69)
                return _Function(unit_609a8d483fcd.fn____npm_cache_packages_77ff974cddf37ce0f2_5843fd6b89, invoke, clone, state._function_code(unit_609a8d483fcd.fn____npm_cache_packages_77ff974cddf37ce0f2_5843fd6b89), (state, capture0, capture1, capture2, capture3,))
            value_70 = value_61(value_54, value_56, value_58, value_60)
            value_71 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, "curriedProduce", 0.0, "", True, True, value_70, True)
            raise _Return(value_71)
        else:
            pass
        value_72 = local_t2p_l1385_7ba36f6e3a_6._value if not local_t2p_l1385_7ba36f6e3a_6._state else local_t2p_l1385_7ba36f6e3a_6.get()
        value_73 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsTypeof_133334____fcc7812e26(state, value_72, True)
        value_74 = value_73
        value_75 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_74,))
        value_76 = "function"
        value_77 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_76,))
        value_78 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_75, value_77, True)
        value_79 = not (value_78)
        value_80 = value_79
        value_81 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_80,))
        value_82 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_81, True)
        if value_82:
            def value_83():
                def invoke(argument0, argument1, argument2, argument3):
                    return unit_c3722fe670d9.fn____npm_cache_packages_77ff974cddf37ce0f2_59eb871365(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                def clone():
                    return value_83()
                return _Function(unit_c3722fe670d9.fn____npm_cache_packages_77ff974cddf37ce0f2_59eb871365, invoke, clone, state._function_code(unit_c3722fe670d9.fn____npm_cache_packages_77ff974cddf37ce0f2_59eb871365), (state, ))
            value_84 = value_83()
            value_85 = unit_73e301235121.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_4417b5a705(state, "___npm_cache_packages_77ff974cddf37ce0f28ebf3d80cde63ead56357d81f2962cbbb78e462b5dc32036b01b9b9d397795a625064e2c5d8e4551ae6a4d91810cf2480956efab38e56f_package_dist_immer_mjs:1900", "die", 1.0, "", True, True, value_84, True)
            value_86 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
            value_87 = 6.0
            value_88 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_87,))
            value_89 = _Cell(value_88)
            value_90 = _Vector([value_89], 1)
            local_t2p_l1392_2607ed0ebc_90 = _Cell(value_90)
            value_92 = local_t2p_l1392_2607ed0ebc_90
            value_93 = value_92
            value_94 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_85, value_86, value_93, "die", True, True)
        else:
            pass
        value_95 = local_t2p_l1386_3afbee3b07_7
        value_96 = 0.0
        value_97 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_96,))
        value_98 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_99 = value_98
        value_100 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_95, value_99, True)
        value_101 = not (value_100)
        value_102 = value_101
        value_103 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_102,))
        local_t2p_l1393_f40d76a80a_103 = value_103
        value_105 = local_t2p_l1393_f40d76a80a_103
        value_106 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_105, True)
        if value_106:
            value_108 = local_t2p_l1386_3afbee3b07_7
            value_109 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsTypeof_133334____fcc7812e26(state, value_108, True)
            value_110 = value_109
            value_111 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_110,))
            value_112 = "function"
            value_113 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_112,))
            value_114 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_111, value_113, True)
            value_115 = not (value_114)
            value_116 = value_115
            value_117 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_116,))
            value_107 = value_117
        else:
            value_118 = local_t2p_l1393_f40d76a80a_103
            value_107 = value_118
        value_119 = value_107
        value_120 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_119, True)
        if value_120:
            def value_121():
                def invoke(argument0, argument1, argument2, argument3):
                    return unit_c3722fe670d9.fn____npm_cache_packages_77ff974cddf37ce0f2_59eb871365(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                def clone():
                    return value_121()
                return _Function(unit_c3722fe670d9.fn____npm_cache_packages_77ff974cddf37ce0f2_59eb871365, invoke, clone, state._function_code(unit_c3722fe670d9.fn____npm_cache_packages_77ff974cddf37ce0f2_59eb871365), (state, ))
            value_122 = value_121()
            value_123 = unit_73e301235121.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_4417b5a705(state, "___npm_cache_packages_77ff974cddf37ce0f28ebf3d80cde63ead56357d81f2962cbbb78e462b5dc32036b01b9b9d397795a625064e2c5d8e4551ae6a4d91810cf2480956efab38e56f_package_dist_immer_mjs:1900", "die", 1.0, "", True, True, value_122, True)
            value_124 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
            value_125 = 7.0
            value_126 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_125,))
            value_127 = _Cell(value_126)
            value_128 = _Vector([value_127], 1)
            local_t2p_l1394_5457be2611_128 = _Cell(value_128)
            value_130 = local_t2p_l1394_5457be2611_128
            value_131 = value_130
            value_132 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_123, value_124, value_131, "die", True, True)
        else:
            pass
        value_133 = local_t2p_l1387_105cce1737_9
        value_134 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_135 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_133, value_134, True)
        def value_136():
            def invoke(argument0, argument1, argument2, argument3):
                return unit_76991e6ba1af.fn____npm_cache_packages_77ff974cddf37ce0f2_2067e6d6cd(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
            def clone():
                return value_136()
            return _Function(unit_76991e6ba1af.fn____npm_cache_packages_77ff974cddf37ce0f2_2067e6d6cd, invoke, clone, state._function_code(unit_76991e6ba1af.fn____npm_cache_packages_77ff974cddf37ce0f2_2067e6d6cd), (state, ))
        value_137 = value_136()
        value_138 = unit_73e301235121.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_4417b5a705(state, "___npm_cache_packages_77ff974cddf37ce0f28ebf3d80cde63ead56357d81f2962cbbb78e462b5dc32036b01b9b9d397795a625064e2c5d8e4551ae6a4d91810cf2480956efab38e56f_package_dist_immer_mjs:2362", "isDraftable", 1.0, "", True, True, value_137, True)
        value_139 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_140 = local_t2p_l1384_fdd4fd397e_5
        value_141 = _Cell(value_140)
        value_142 = _Vector([value_141], 1)
        local_t2p_l1395_1bd7a035ca_142 = _Cell(value_142)
        value_144 = local_t2p_l1395_1bd7a035ca_142
        value_145 = value_144
        value_146 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_138, value_139, value_145, "isDraftable", True, True)
        value_147 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_146, True)
        if value_147:
            value_148 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "scope", False, True)
            local_t2p_l1396_0bf571c5f2_148 = value_148
            value_150 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "proxy", False, True)
            local_t2p_l1397_5bbd5d7212_150 = value_150
            value_152 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "hasError", True, True)
            local_t2p_l1398_3ea74f2555_152 = value_152
            value_154 = local_t2p_l1396_0bf571c5f2_148
            def value_155():
                def invoke(argument0, argument1, argument2, argument3):
                    return unit_d3902b21be09.fn____npm_cache_packages_77ff974cddf37ce0f2_284244ce7c(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                def clone():
                    return value_155()
                return _Function(unit_d3902b21be09.fn____npm_cache_packages_77ff974cddf37ce0f2_284244ce7c, invoke, clone, state._function_code(unit_d3902b21be09.fn____npm_cache_packages_77ff974cddf37ce0f2_284244ce7c), (state, ))
            value_156 = value_155()
            value_157 = unit_73e301235121.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_4417b5a705(state, "___npm_cache_packages_77ff974cddf37ce0f28ebf3d80cde63ead56357d81f2962cbbb78e462b5dc32036b01b9b9d397795a625064e2c5d8e4551ae6a4d91810cf2480956efab38e56f_package_dist_immer_mjs:7720", "enterScope", 1.0, "", True, True, value_156, True)
            value_158 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
            value_159 = local_t2p_l1380_0cf11bbdad_1
            value_160 = _Cell(value_159)
            value_161 = _Vector([value_160], 1)
            local_t2p_l1399_366d1f1bdd_161 = _Cell(value_161)
            value_163 = local_t2p_l1399_366d1f1bdd_161
            value_164 = value_163
            value_165 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_157, value_158, value_164, "enterScope", True, True)
            value_166 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_154, value_165, True)
            value_167 = local_t2p_l1397_5bbd5d7212_150
            def value_168():
                def invoke(argument0, argument1, argument2, argument3):
                    return unit_96befe66df6e.fn____npm_cache_packages_77ff974cddf37ce0f2_d3a6255d57(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                def clone():
                    return value_168()
                return _Function(unit_96befe66df6e.fn____npm_cache_packages_77ff974cddf37ce0f2_d3a6255d57, invoke, clone, state._function_code(unit_96befe66df6e.fn____npm_cache_packages_77ff974cddf37ce0f2_d3a6255d57), (state, ))
            value_169 = value_168()
            value_170 = unit_73e301235121.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_4417b5a705(state, "___npm_cache_packages_77ff974cddf37ce0f28ebf3d80cde63ead56357d81f2962cbbb78e462b5dc32036b01b9b9d397795a625064e2c5d8e4551ae6a4d91810cf2480956efab38e56f_package_dist_immer_mjs:22449", "createProxy", 2.0, "", True, True, value_169, True)
            value_171 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
            value_172 = local_t2p_l1384_fdd4fd397e_5
            value_173 = _Cell(value_172)
            value_174 = 0.0
            value_175 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_174,))
            value_176 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
            value_177 = value_176
            value_178 = _Cell(value_177)
            value_179 = _Vector([value_173, value_178], 2)
            local_t2p_l1400_13202c67ed_179 = _Cell(value_179)
            value_181 = local_t2p_l1400_13202c67ed_179
            value_182 = value_181
            value_183 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_170, value_171, value_182, "createProxy", True, True)
            value_184 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_167, value_183, True)
            value_185 = local_t2p_l1398_3ea74f2555_152
            value_186 = True
            value_187 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_186,))
            value_188 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_185, value_187, True)
            value_189 = None
            try:
                try:
                    def value_191():
                        nonlocal local_t2p_l1379_4a04cc4616_0, local_t2p_l1380_0cf11bbdad_1, local_t2p_l1384_fdd4fd397e_5, local_t2p_l1386_3afbee3b07_7
                        value_192 = local_t2p_l1385_7ba36f6e3a_6._value if not local_t2p_l1385_7ba36f6e3a_6._state else local_t2p_l1385_7ba36f6e3a_6.get()
                        value_193 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                        value_194 = local_t2p_l1397_5bbd5d7212_150
                        value_195 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_194, True)
                        value_196 = _Cell(value_195)
                        value_197 = _Vector([value_196], 1)
                        local_t2p_l1401_297f19986d_197 = _Cell(value_197)
                        value_199 = local_t2p_l1401_297f19986d_197
                        value_200 = value_199
                        value_201 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_192, value_193, value_200, "recipe", True, True)
                        local_t2p_l1402_bacab908d2_201 = value_201
                        value_203 = local_t2p_l1387_105cce1737_9
                        value_204 = local_t2p_l1402_bacab908d2_201
                        value_205 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_203, value_204, True)
                        value_206 = local_t2p_l1402_bacab908d2_201
                        value_207 = value_206
                        value_208 = value_207
                        return value_208
                    value_209 = value_191()
                    def value_210():
                        nonlocal local_t2p_l1379_4a04cc4616_0, local_t2p_l1380_0cf11bbdad_1, local_t2p_l1384_fdd4fd397e_5, local_t2p_l1386_3afbee3b07_7
                        value_211 = False
                        value_212 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_211,))
                        local_t2p_l1403_a9d081a42f_212 = value_212
                        value_214 = local_t2p_l1398_3ea74f2555_152
                        value_215 = local_t2p_l1403_a9d081a42f_212
                        value_216 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_214, value_215, True)
                        value_217 = local_t2p_l1403_a9d081a42f_212
                        value_218 = value_217
                        value_219 = value_218
                        return value_219
                    value_220 = value_210()
                except _Thrown as value_190:
                    raise
            except BaseException as value_190:
                value_189 = value_190
            if not isinstance(value_189, (_Exit, _Abort)):
                try:
                    with _Unwinding(state, value_189):
                        def value_221():
                            nonlocal local_t2p_l1379_4a04cc4616_0, local_t2p_l1380_0cf11bbdad_1, local_t2p_l1384_fdd4fd397e_5, local_t2p_l1386_3afbee3b07_7
                            value_222 = local_t2p_l1398_3ea74f2555_152
                            value_223 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_222, True)
                            value_224 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_223, True)
                            if value_224:
                                def value_225():
                                    def invoke(argument0, argument1, argument2, argument3):
                                        return unit_c3722fe670d9.fn____npm_cache_packages_77ff974cddf37ce0f2_f7f8252e42(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                                    def clone():
                                        return value_225()
                                    return _Function(unit_c3722fe670d9.fn____npm_cache_packages_77ff974cddf37ce0f2_f7f8252e42, invoke, clone, state._function_code(unit_c3722fe670d9.fn____npm_cache_packages_77ff974cddf37ce0f2_f7f8252e42), (state, ))
                                value_226 = value_225()
                                value_227 = unit_73e301235121.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_4417b5a705(state, "___npm_cache_packages_77ff974cddf37ce0f28ebf3d80cde63ead56357d81f2962cbbb78e462b5dc32036b01b9b9d397795a625064e2c5d8e4551ae6a4d91810cf2480956efab38e56f_package_dist_immer_mjs:7504", "revokeScope", 1.0, "", True, True, value_226, True)
                                value_228 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                value_229 = local_t2p_l1396_0bf571c5f2_148
                                value_230 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_229, True)
                                value_231 = _Cell(value_230)
                                value_232 = _Vector([value_231], 1)
                                local_t2p_l1404_188807efad_232 = _Cell(value_232)
                                value_234 = local_t2p_l1404_188807efad_232
                                value_235 = value_234
                                value_236 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_227, value_228, value_235, "revokeScope", True, True)
                            else:
                                def value_237():
                                    def invoke(argument0, argument1, argument2, argument3):
                                        return unit_92e2750ee2ae.fn____npm_cache_packages_77ff974cddf37ce0f2_280def20b7(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                                    def clone():
                                        return value_237()
                                    return _Function(unit_92e2750ee2ae.fn____npm_cache_packages_77ff974cddf37ce0f2_280def20b7, invoke, clone, state._function_code(unit_92e2750ee2ae.fn____npm_cache_packages_77ff974cddf37ce0f2_280def20b7), (state, ))
                                value_238 = value_237()
                                value_239 = unit_73e301235121.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_4417b5a705(state, "___npm_cache_packages_77ff974cddf37ce0f28ebf3d80cde63ead56357d81f2962cbbb78e462b5dc32036b01b9b9d397795a625064e2c5d8e4551ae6a4d91810cf2480956efab38e56f_package_dist_immer_mjs:7619", "leaveScope", 1.0, "", True, True, value_238, True)
                                value_240 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                value_241 = local_t2p_l1396_0bf571c5f2_148
                                value_242 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_241, True)
                                value_243 = _Cell(value_242)
                                value_244 = _Vector([value_243], 1)
                                local_t2p_l1405_b7bec9590d_244 = _Cell(value_244)
                                value_246 = local_t2p_l1405_b7bec9590d_244
                                value_247 = value_246
                                value_248 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_239, value_240, value_247, "leaveScope", True, True)
                        value_221()
                except BaseException as value_190:
                    value_189 = value_190
            if value_189 is not None:
                raise value_189
            def value_249():
                def invoke(argument0, argument1, argument2, argument3):
                    return unit_c3722fe670d9.fn____npm_cache_packages_77ff974cddf37ce0f2_46de6878f8(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                def clone():
                    return value_249()
                return _Function(unit_c3722fe670d9.fn____npm_cache_packages_77ff974cddf37ce0f2_46de6878f8, invoke, clone, state._function_code(unit_c3722fe670d9.fn____npm_cache_packages_77ff974cddf37ce0f2_46de6878f8), (state, ))
            value_250 = value_249()
            value_251 = unit_73e301235121.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_4417b5a705(state, "___npm_cache_packages_77ff974cddf37ce0f28ebf3d80cde63ead56357d81f2962cbbb78e462b5dc32036b01b9b9d397795a625064e2c5d8e4551ae6a4d91810cf2480956efab38e56f_package_dist_immer_mjs:7299", "usePatchesInScope", 2.0, "", True, True, value_250, True)
            value_252 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
            value_253 = local_t2p_l1396_0bf571c5f2_148
            value_254 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_253, True)
            value_255 = _Cell(value_254)
            value_256 = local_t2p_l1386_3afbee3b07_7
            value_257 = _Cell(value_256)
            value_258 = _Vector([value_255, value_257], 2)
            local_t2p_l1406_76b3f97177_258 = _Cell(value_258)
            value_260 = local_t2p_l1406_76b3f97177_258
            value_261 = value_260
            value_262 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_251, value_252, value_261, "usePatchesInScope", True, True)
            def value_263():
                def invoke(argument0, argument1, argument2, argument3):
                    return unit_e3b8b841a18a.fn____npm_cache_packages_77ff974cddf37ce0f2_a149ced527(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                def clone():
                    return value_263()
                return _Function(unit_e3b8b841a18a.fn____npm_cache_packages_77ff974cddf37ce0f2_a149ced527, invoke, clone, state._function_code(unit_e3b8b841a18a.fn____npm_cache_packages_77ff974cddf37ce0f2_a149ced527), (state, ))
            value_264 = value_263()
            value_265 = unit_73e301235121.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_4417b5a705(state, "___npm_cache_packages_77ff974cddf37ce0f28ebf3d80cde63ead56357d81f2962cbbb78e462b5dc32036b01b9b9d397795a625064e2c5d8e4551ae6a4d91810cf2480956efab38e56f_package_dist_immer_mjs:8030", "processResult", 2.0, "", True, True, value_264, True)
            value_266 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
            value_267 = local_t2p_l1387_105cce1737_9
            value_268 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_267, True)
            value_269 = _Cell(value_268)
            value_270 = local_t2p_l1396_0bf571c5f2_148
            value_271 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_270, True)
            value_272 = _Cell(value_271)
            value_273 = _Vector([value_269, value_272], 2)
            local_t2p_l1407_8ae3dcc2cb_273 = _Cell(value_273)
            value_275 = local_t2p_l1407_8ae3dcc2cb_273
            value_276 = value_275
            value_277 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_265, value_266, value_276, "processResult", True, True)
            raise _Return(value_277)
        else:
            value_278 = local_t2p_l1384_fdd4fd397e_5
            value_279 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_278, True)
            value_280 = not (value_279)
            value_281 = value_280
            value_282 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_281,))
            local_t2p_l1408_9f7670c680_282 = value_282
            value_284 = local_t2p_l1408_9f7670c680_282
            value_285 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_284, True)
            if value_285:
                value_287 = local_t2p_l1408_9f7670c680_282
                value_286 = value_287
            else:
                value_288 = local_t2p_l1384_fdd4fd397e_5
                value_289 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsTypeof_133334____fcc7812e26(state, value_288, True)
                value_290 = value_289
                value_291 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_290,))
                value_292 = "object"
                value_293 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_292,))
                value_294 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_291, value_293, True)
                value_295 = not (value_294)
                value_296 = value_295
                value_297 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_296,))
                value_286 = value_297
            value_298 = value_286
            value_299 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_298, True)
            if value_299:
                value_300 = local_t2p_l1385_7ba36f6e3a_6._value if not local_t2p_l1385_7ba36f6e3a_6._state else local_t2p_l1385_7ba36f6e3a_6.get()
                value_301 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                def value_302():
                    nonlocal local_t2p_l1379_4a04cc4616_0, local_t2p_l1380_0cf11bbdad_1, local_t2p_l1384_fdd4fd397e_5, local_t2p_l1386_3afbee3b07_7
                    value_303 = local_t2p_l1384_fdd4fd397e_5
                    value_304 = _Cell(value_303)
                    value_305 = _Vector([value_304], 1)
                    local_t2p_l1409_8ad94046d1_305 = _Cell(value_305)
                    value_307 = local_t2p_l1409_8ad94046d1_305
                    value_308 = value_307
                    return value_308
                value_309 = value_302()
                value_310 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_300, value_301, value_309, "recipe", True, True)
                local_t2p_l1410_94bf5acd57_310 = value_310
                value_312 = local_t2p_l1387_105cce1737_9
                value_313 = local_t2p_l1410_94bf5acd57_310
                value_314 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_312, value_313, True)
                value_315 = local_t2p_l1410_94bf5acd57_310
                value_316 = value_315
                value_317 = value_316
                value_318 = local_t2p_l1387_105cce1737_9
                value_319 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_318, True)
                value_320 = 0.0
                value_321 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_320,))
                value_322 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                value_323 = value_322
                value_324 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_319, value_323, True)
                value_325 = value_324
                value_326 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_325,))
                value_327 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_326, True)
                if value_327:
                    def value_328():
                        nonlocal local_t2p_l1379_4a04cc4616_0, local_t2p_l1380_0cf11bbdad_1, local_t2p_l1384_fdd4fd397e_5, local_t2p_l1386_3afbee3b07_7
                        value_329 = local_t2p_l1384_fdd4fd397e_5
                        local_t2p_l1411_4909ad9f3c_329 = value_329
                        value_331 = local_t2p_l1387_105cce1737_9
                        value_332 = local_t2p_l1411_4909ad9f3c_329
                        value_333 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_331, value_332, True)
                        value_334 = local_t2p_l1411_4909ad9f3c_329
                        value_335 = value_334
                        value_336 = value_335
                        return value_336
                    value_337 = value_328()
                else:
                    pass
                value_338 = local_t2p_l1387_105cce1737_9
                value_339 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_338, True)
                value_340 = state.global____npm_cache_packages_77ff974cddf37ce0f2_afd67f157c
                value_340 = value_340._value if not value_340._state else value_340.get()
                value_341 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_340, "NOTHING", True)
                value_342 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_339, value_341, True)
                value_343 = value_342
                value_344 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_343,))
                value_345 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_344, True)
                if value_345:
                    def value_346():
                        nonlocal local_t2p_l1379_4a04cc4616_0, local_t2p_l1380_0cf11bbdad_1, local_t2p_l1384_fdd4fd397e_5, local_t2p_l1386_3afbee3b07_7
                        value_347 = 0.0
                        value_348 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_347,))
                        value_349 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                        value_350 = value_349
                        local_t2p_l1412_ae748a23bd_350 = value_350
                        value_352 = local_t2p_l1387_105cce1737_9
                        value_353 = local_t2p_l1412_ae748a23bd_350
                        value_354 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_352, value_353, True)
                        value_355 = local_t2p_l1412_ae748a23bd_350
                        value_356 = value_355
                        value_357 = value_356
                        return value_357
                    value_358 = value_346()
                else:
                    pass
                value_359 = local_t2p_l1380_0cf11bbdad_1
                value_360 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_359, "autoFreeze_", True)
                value_361 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_360, True)
                if value_361:
                    def value_362():
                        def invoke(argument0, argument1, argument2, argument3):
                            return fn____npm_cache_packages_77ff974cddf37ce0f2_1e61680eef(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                        def clone():
                            return value_362()
                        return _Function(fn____npm_cache_packages_77ff974cddf37ce0f2_1e61680eef, invoke, clone, state._function_code(fn____npm_cache_packages_77ff974cddf37ce0f2_1e61680eef), (state, ))
                    value_363 = value_362()
                    value_364 = unit_73e301235121.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_4417b5a705(state, "___npm_cache_packages_77ff974cddf37ce0f28ebf3d80cde63ead56357d81f2962cbbb78e462b5dc32036b01b9b9d397795a625064e2c5d8e4551ae6a4d91810cf2480956efab38e56f_package_dist_immer_mjs:5906", "freeze", 1.0, "", True, True, value_363, True)
                    value_365 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                    def value_366():
                        nonlocal local_t2p_l1379_4a04cc4616_0, local_t2p_l1380_0cf11bbdad_1, local_t2p_l1384_fdd4fd397e_5, local_t2p_l1386_3afbee3b07_7
                        value_367 = local_t2p_l1387_105cce1737_9
                        value_368 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_367, True)
                        value_369 = _Cell(value_368)
                        value_370 = True
                        value_371 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_370,))
                        value_372 = _Cell(value_371)
                        value_373 = _Vector([value_369, value_372], 2)
                        local_t2p_l1413_db7f8324f5_373 = _Cell(value_373)
                        value_375 = local_t2p_l1413_db7f8324f5_373
                        value_376 = value_375
                        return value_376
                    value_377 = value_366()
                    value_378 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_364, value_365, value_377, "freeze", True, True)
                else:
                    pass
                value_379 = local_t2p_l1386_3afbee3b07_7
                value_380 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_379, True)
                if value_380:
                    value_381 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "p", False, True)
                    local_t2p_l1414_bb53569d08_381 = value_381
                    value_383 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "ip", False, True)
                    local_t2p_l1415_7f79b0c548_383 = value_383
                    value_385 = local_t2p_l1414_bb53569d08_381
                    def value_386():
                        nonlocal local_t2p_l1379_4a04cc4616_0, local_t2p_l1380_0cf11bbdad_1, local_t2p_l1384_fdd4fd397e_5, local_t2p_l1386_3afbee3b07_7
                        value_387 = _Vector([], 0)
                        local_t2p_l1416_b1b9360b0e_387 = _Cell(value_387)
                        value_389 = local_t2p_l1416_b1b9360b0e_387
                        value_390 = value_389
                        return value_390
                    value_391 = value_386()
                    value_392 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArrayNew_64670____2ea65cc3ef(state, value_391, True)
                    value_393 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_385, value_392, True)
                    value_394 = local_t2p_l1415_7f79b0c548_383
                    def value_395():
                        nonlocal local_t2p_l1379_4a04cc4616_0, local_t2p_l1380_0cf11bbdad_1, local_t2p_l1384_fdd4fd397e_5, local_t2p_l1386_3afbee3b07_7
                        value_396 = _Vector([], 0)
                        local_t2p_l1417_99a0287a9e_396 = _Cell(value_396)
                        value_398 = local_t2p_l1417_99a0287a9e_396
                        value_399 = value_398
                        return value_399
                    value_400 = value_395()
                    value_401 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArrayNew_64670____2ea65cc3ef(state, value_400, True)
                    value_402 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_394, value_401, True)
                    def value_403():
                        nonlocal local_t2p_l1379_4a04cc4616_0, local_t2p_l1380_0cf11bbdad_1, local_t2p_l1384_fdd4fd397e_5, local_t2p_l1386_3afbee3b07_7
                        def value_404():
                            def invoke(argument0, argument1, argument2, argument3):
                                return unit_c3722fe670d9.fn____npm_cache_packages_77ff974cddf37ce0f2_7ddfaa69e8(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                            def clone():
                                return value_404()
                            return _Function(unit_c3722fe670d9.fn____npm_cache_packages_77ff974cddf37ce0f2_7ddfaa69e8, invoke, clone, state._function_code(unit_c3722fe670d9.fn____npm_cache_packages_77ff974cddf37ce0f2_7ddfaa69e8), (state, ))
                        value_405 = value_404()
                        value_406 = unit_73e301235121.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_4417b5a705(state, "___npm_cache_packages_77ff974cddf37ce0f28ebf3d80cde63ead56357d81f2962cbbb78e462b5dc32036b01b9b9d397795a625064e2c5d8e4551ae6a4d91810cf2480956efab38e56f_package_dist_immer_mjs:6651", "getPlugin", 1.0, "", True, True, value_405, True)
                        value_407 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                        value_408 = "Patches"
                        value_409 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_408,))
                        value_410 = _Cell(value_409)
                        value_411 = _Vector([value_410], 1)
                        local_t2p_l1418_902e7ed3e9_411 = _Cell(value_411)
                        value_413 = local_t2p_l1418_902e7ed3e9_411
                        value_414 = value_413
                        value_415 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_406, value_407, value_414, "getPlugin", True, True)
                        local_t2p_l1419_3bca362783_415 = value_415
                        value_417 = local_t2p_l1419_3bca362783_415
                        value_418 = "generateReplacementPatches_"
                        value_419 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_418,))
                        value_420 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_417, value_419, True)
                        local_t2p_l1420_5cc24457d0_420 = value_420
                        value_422 = local_t2p_l1419_3bca362783_415
                        value_423 = local_t2p_l1420_5cc24457d0_420
                        value_424 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_422, value_423, True)
                        local_t2p_l1421_7a7f85c6ff_424 = value_424
                        value_426 = local_t2p_l1421_7a7f85c6ff_424
                        value_427 = local_t2p_l1419_3bca362783_415
                        value_428 = local_t2p_l1420_5cc24457d0_420
                        value_429 = local_t2p_l1384_fdd4fd397e_5
                        value_430 = _Cell(value_429)
                        value_431 = local_t2p_l1387_105cce1737_9
                        value_432 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_431, True)
                        value_433 = _Cell(value_432)
                        value_434 = local_t2p_l1414_bb53569d08_381
                        value_435 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_434, True)
                        value_436 = _Cell(value_435)
                        value_437 = local_t2p_l1415_7f79b0c548_383
                        value_438 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_437, True)
                        value_439 = _Cell(value_438)
                        value_440 = _Vector([value_430, value_433, value_436, value_439], 4)
                        local_t2p_l1422_0c1ef68a4a_440 = _Cell(value_440)
                        value_442 = local_t2p_l1422_0c1ef68a4a_440
                        value_443 = value_442
                        value_444 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_426, value_427, value_428, value_443, True)
                        value_445 = value_444
                        return value_445
                    value_446 = value_403()
                    value_447 = local_t2p_l1386_3afbee3b07_7
                    value_448 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                    def value_449():
                        nonlocal local_t2p_l1379_4a04cc4616_0, local_t2p_l1380_0cf11bbdad_1, local_t2p_l1384_fdd4fd397e_5, local_t2p_l1386_3afbee3b07_7
                        value_450 = local_t2p_l1414_bb53569d08_381
                        value_451 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_450, True)
                        value_452 = _Cell(value_451)
                        value_453 = local_t2p_l1415_7f79b0c548_383
                        value_454 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_453, True)
                        value_455 = _Cell(value_454)
                        value_456 = _Vector([value_452, value_455], 2)
                        local_t2p_l1423_b61c97da51_456 = _Cell(value_456)
                        value_458 = local_t2p_l1423_b61c97da51_456
                        value_459 = value_458
                        return value_459
                    value_460 = value_449()
                    value_461 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_447, value_448, value_460, "patchListener", True, True)
                else:
                    pass
                value_462 = local_t2p_l1387_105cce1737_9
                value_463 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_462, True)
                raise _Return(value_463)
            else:
                def value_464():
                    def invoke(argument0, argument1, argument2, argument3):
                        return unit_c3722fe670d9.fn____npm_cache_packages_77ff974cddf37ce0f2_59eb871365(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                    def clone():
                        return value_464()
                    return _Function(unit_c3722fe670d9.fn____npm_cache_packages_77ff974cddf37ce0f2_59eb871365, invoke, clone, state._function_code(unit_c3722fe670d9.fn____npm_cache_packages_77ff974cddf37ce0f2_59eb871365), (state, ))
                value_465 = value_464()
                value_466 = unit_73e301235121.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_4417b5a705(state, "___npm_cache_packages_77ff974cddf37ce0f28ebf3d80cde63ead56357d81f2962cbbb78e462b5dc32036b01b9b9d397795a625064e2c5d8e4551ae6a4d91810cf2480956efab38e56f_package_dist_immer_mjs:1900", "die", 1.0, "", True, True, value_465, True)
                value_467 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                value_468 = 1.0
                value_469 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_468,))
                value_470 = _Cell(value_469)
                value_471 = local_t2p_l1384_fdd4fd397e_5
                value_472 = _Cell(value_471)
                value_473 = _Vector([value_470, value_472], 2)
                local_t2p_l1424_668479c746_473 = _Cell(value_473)
                value_475 = local_t2p_l1424_668479c746_473
                value_476 = value_475
                value_477 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_466, value_467, value_476, "die", True, True)
        value_478 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        raise _Return(value_478)
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_77ff974cddf37ce0f2_84cae6f95b = False
def fn____npm_cache_packages_77ff974cddf37ce0f2_84cae6f95b(state, local_t2p_l2145_586903718d_0, local_t2p_l2146_336636d9f4_1, local_t2p_l2147_f4b405b5bc_2, local_t2p_l2148_b0c31e9121_3, _by_value=False):
    "Generated function: fn____npm_cache_packages_77ff974cddf37ce0f2_84cae6f95b"
    if not _by_value:
        local_t2p_l2145_586903718d_0 = local_t2p_l2145_586903718d_0._value if not local_t2p_l2145_586903718d_0._state else local_t2p_l2145_586903718d_0.get()
        local_t2p_l2146_336636d9f4_1 = local_t2p_l2146_336636d9f4_1._value if not local_t2p_l2146_336636d9f4_1._state else local_t2p_l2146_336636d9f4_1.get()
        local_t2p_l2148_b0c31e9121_3 = local_t2p_l2148_b0c31e9121_3._value if not local_t2p_l2148_b0c31e9121_3._state else local_t2p_l2148_b0c31e9121_3.get()
    global _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_84cae6f95b, unit_51fda80c043a, unit_d3902b21be09
    if not _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_84cae6f95b:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_npm_immer.units.dist.immer_de4d652390.functions import part_0 as unit_d3902b21be09
        _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_84cae6f95b = True
    try:
        value_5 = local_t2p_l2146_336636d9f4_1
        value_6 = _Cell(value_5)
        value_7 = local_t2p_l2148_b0c31e9121_3
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l2145_586903718d_0
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l2148_b0c31e9121_3
        value_12 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_11, 0.0, True)
        value_13 = local_t2p_l2148_b0c31e9121_3
        value_14 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_13, 1.0, True)
        value_15 = unit_d3902b21be09.fn____npm_cache_packages_77ff974cddf37ce0f2_023a1d7aba(state, value_6, value_8, value_10, value_12, value_14, True)
        return value_15
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_77ff974cddf37ce0f2_294f015602 = False
def fn____npm_cache_packages_77ff974cddf37ce0f2_294f015602(state, local_t2p_l2644_0ead6f4b59_0, local_t2p_l2645_da16324bab_1, local_t2p_l2646_8ecc23b773_2, local_t2p_l2647_a934dd05c8_3, local_t2p_l2648_5156f2e91c_4, _by_value=False):
    "Generated function: fn____npm_cache_packages_77ff974cddf37ce0f2_294f015602"
    if not _by_value:
        local_t2p_l2647_a934dd05c8_3 = local_t2p_l2647_a934dd05c8_3._value if not local_t2p_l2647_a934dd05c8_3._state else local_t2p_l2647_a934dd05c8_3.get()
    global _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_294f015602, unit_014911dcc996, unit_3d0c4d3b503e, unit_73e301235121, unit_76991e6ba1af, unit_978244ecfe9e, unit_a3f5c78ce292, unit_d79bc5f7d0bd, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_294f015602:
        from pcc_npm_immer.units.dist import immer_de4d652390 as unit_014911dcc996
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_npm_immer.units.dist.immer_de4d652390.functions import part_4 as unit_76991e6ba1af
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_294f015602 = True
    try:
        def value_6():
            def invoke(argument0, argument1, argument2, argument3):
                return unit_76991e6ba1af.fn____npm_cache_packages_77ff974cddf37ce0f2_188bc59231(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
            def clone():
                return value_6()
            return _Function(unit_76991e6ba1af.fn____npm_cache_packages_77ff974cddf37ce0f2_188bc59231, invoke, clone, state._function_code(unit_76991e6ba1af.fn____npm_cache_packages_77ff974cddf37ce0f2_188bc59231), (state, ))
        value_7 = value_6()
        value_8 = unit_73e301235121.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_4417b5a705(state, "___npm_cache_packages_77ff974cddf37ce0f28ebf3d80cde63ead56357d81f2962cbbb78e462b5dc32036b01b9b9d397795a625064e2c5d8e4551ae6a4d91810cf2480956efab38e56f_package_dist_immer_mjs:4647", "latest", 1.0, "", True, True, value_7, True)
        value_9 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_10 = local_t2p_l2647_a934dd05c8_3
        value_11 = state.global____npm_cache_packages_77ff974cddf37ce0f2_978b8cd868
        value_11 = value_11._value if not value_11._state else value_11.get()
        value_12 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_11, "DRAFT_STATE", True)
        value_13 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsGetKey_358758____d3e7ff3efc(state, value_10, value_12, True)
        value_14 = _Cell(value_13)
        value_15 = _Vector([value_14], 1)
        local_t2p_l2649_3240fbff18_15 = _Cell(value_15)
        value_17 = local_t2p_l2649_3240fbff18_15
        value_18 = value_17
        value_19 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_8, value_9, value_18, "latest", True, True)
        value_20 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_19, "size", True)
        return value_20
        value_21 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_21
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_77ff974cddf37ce0f2_b5ef986e65 = False
def fn____npm_cache_packages_77ff974cddf37ce0f2_b5ef986e65(state, local_t2p_l2885_8148a133b5_0, local_t2p_l2886_4d7394d300_1, local_t2p_l2887_2942209dab_2, local_t2p_l2888_dbea72fed7_3, local_t2p_l2889_9fbe72d862_4, local_t2p_l2890_a92042bd63_5, local_t2p_l2891_dcab88f2e5_6, _by_value=False):
    "Generated function: fn____npm_cache_packages_77ff974cddf37ce0f2_b5ef986e65"
    if not _by_value:
        local_t2p_l2885_8148a133b5_0 = local_t2p_l2885_8148a133b5_0._value if not local_t2p_l2885_8148a133b5_0._state else local_t2p_l2885_8148a133b5_0.get()
        local_t2p_l2886_4d7394d300_1 = local_t2p_l2886_4d7394d300_1._value if not local_t2p_l2886_4d7394d300_1._state else local_t2p_l2886_4d7394d300_1.get()
        local_t2p_l2887_2942209dab_2 = local_t2p_l2887_2942209dab_2._value if not local_t2p_l2887_2942209dab_2._state else local_t2p_l2887_2942209dab_2.get()
        local_t2p_l2888_dbea72fed7_3 = local_t2p_l2888_dbea72fed7_3._value if not local_t2p_l2888_dbea72fed7_3._state else local_t2p_l2888_dbea72fed7_3.get()
        local_t2p_l2889_9fbe72d862_4 = local_t2p_l2889_9fbe72d862_4._value if not local_t2p_l2889_9fbe72d862_4._state else local_t2p_l2889_9fbe72d862_4.get()
        local_t2p_l2890_a92042bd63_5 = local_t2p_l2890_a92042bd63_5._value if not local_t2p_l2890_a92042bd63_5._state else local_t2p_l2890_a92042bd63_5.get()
        local_t2p_l2891_dcab88f2e5_6 = local_t2p_l2891_dcab88f2e5_6._value if not local_t2p_l2891_dcab88f2e5_6._state else local_t2p_l2891_dcab88f2e5_6.get()
    global _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_b5ef986e65, unit_29c5323b51b8, unit_51fda80c043a
    if not _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_b5ef986e65:
        from pcc_npm_immer.units.dist.immer_de4d652390.functions import part_6 as unit_29c5323b51b8
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_b5ef986e65 = True
    try:
        value_8 = local_t2p_l2885_8148a133b5_0
        value_9 = local_t2p_l2886_4d7394d300_1
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l2887_2942209dab_2
        value_12 = _Cell(value_11)
        value_13 = local_t2p_l2889_9fbe72d862_4
        value_14 = _Cell(value_13)
        value_15 = local_t2p_l2888_dbea72fed7_3
        value_16 = local_t2p_l2890_a92042bd63_5
        value_17 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_16, 0.0, True)
        value_18 = local_t2p_l2890_a92042bd63_5
        value_19 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_18, 1.0, True)
        value_20 = local_t2p_l2891_dcab88f2e5_6
        value_21 = unit_29c5323b51b8.fn____npm_cache_packages_77ff974cddf37ce0f2_d081684916(state, value_8, value_10, value_12, value_14, value_15, value_17, value_19, value_20, True)
        return value_21
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_77ff974cddf37ce0f2_f3132c7624 = False
def fn____npm_cache_packages_77ff974cddf37ce0f2_f3132c7624(state):
    "Generated function: fn____npm_cache_packages_77ff974cddf37ce0f2_f3132c7624"
    global _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_f3132c7624, unit_014911dcc996
    if not _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_f3132c7624:
        from pcc_npm_immer.units.dist import immer_de4d652390 as unit_014911dcc996
        _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_f3132c7624 = True
    _leaf_result = None
    value_1 = state.global____npm_cache_packages_77ff974cddf37ce0f2_3361ff0dcc
    value_1 = value_1._value if not value_1._state else value_1.get()
    _leaf_result = value_1
    return _leaf_result

_linked_fn____npm_cache_packages_77ff974cddf37ce0f2_bf25612169 = False
def fn____npm_cache_packages_77ff974cddf37ce0f2_bf25612169(state):
    "Generated function: fn____npm_cache_packages_77ff974cddf37ce0f2_bf25612169"
    global _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_bf25612169, unit_73e301235121, unit_9efdf695ef3d
    if not _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_bf25612169:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_npm_immer.units.dist.immer_de4d652390.functions import part_3 as unit_9efdf695ef3d
        _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_bf25612169 = True
    try:
        def value_1():
            def invoke(argument0, argument1, argument2, argument3):
                return unit_9efdf695ef3d.fn____npm_cache_packages_77ff974cddf37ce0f2_1b4c740200(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
            def clone():
                return value_1()
            return _Function(unit_9efdf695ef3d.fn____npm_cache_packages_77ff974cddf37ce0f2_1b4c740200, invoke, clone, state._function_code(unit_9efdf695ef3d.fn____npm_cache_packages_77ff974cddf37ce0f2_1b4c740200), (state, ))
        value_2 = value_1()
        value_3 = unit_73e301235121.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_4417b5a705(state, "___npm_cache_packages_77ff974cddf37ce0f28ebf3d80cde63ead56357d81f2962cbbb78e462b5dc32036b01b9b9d397795a625064e2c5d8e4551ae6a4d91810cf2480956efab38e56f_package_dist_immer_mjs:2292", "isDraft", 1.0, "", True, True, value_2, True)
        return value_3
        return None
    except _Return as returned:
        return returned.value
