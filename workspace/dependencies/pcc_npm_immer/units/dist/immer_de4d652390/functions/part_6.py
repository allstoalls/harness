# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_npm_immer._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _leave, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_npm_immer import _values as _storage
_linked_fn____npm_cache_packages_77ff974cddf37ce0f2_96ca443267 = False
def fn____npm_cache_packages_77ff974cddf37ce0f2_96ca443267(state, local_t2p_l290_3751000242_0, local_t2p_l291_5809a249c8_1, local_t2p_l292_88a9b18506_2):
    "Generated function: fn____npm_cache_packages_77ff974cddf37ce0f2_96ca443267"
    global _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_96ca443267, unit_014911dcc996, unit_d79bc5f7d0bd, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_96ca443267:
        from pcc_npm_immer.units.dist import immer_de4d652390 as unit_014911dcc996
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_96ca443267 = True
    try:
        value_4 = state.global____npm_cache_packages_77ff974cddf37ce0f2_025b7389d6
        value_4 = value_4._value if not value_4._state else value_4.get()
        value_5 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_4, "currentScope", True)
        return value_5
        value_6 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_6
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_77ff974cddf37ce0f2_1079b61f89 = False
def fn____npm_cache_packages_77ff974cddf37ce0f2_1079b61f89(state, local_t2p_l777_73013fae5a_0, local_t2p_l778_53aa33fb10_1, local_t2p_l779_c8c1da2317_2, local_t2p_l780_fbfd6948bc_3, _by_value=False):
    "Generated function: fn____npm_cache_packages_77ff974cddf37ce0f2_1079b61f89"
    if not _by_value:
        local_t2p_l777_73013fae5a_0 = local_t2p_l777_73013fae5a_0._value if not local_t2p_l777_73013fae5a_0._state else local_t2p_l777_73013fae5a_0.get()
        local_t2p_l778_53aa33fb10_1 = local_t2p_l778_53aa33fb10_1._value if not local_t2p_l778_53aa33fb10_1._state else local_t2p_l778_53aa33fb10_1.get()
        local_t2p_l780_fbfd6948bc_3 = local_t2p_l780_fbfd6948bc_3._value if not local_t2p_l780_fbfd6948bc_3._state else local_t2p_l780_fbfd6948bc_3.get()
    global _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_1079b61f89, unit_51fda80c043a, unit_c3722fe670d9
    if not _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_1079b61f89:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_npm_immer.units.dist.immer_de4d652390.functions import part_7 as unit_c3722fe670d9
        _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_1079b61f89 = True
    try:
        value_5 = local_t2p_l778_53aa33fb10_1
        value_6 = _Cell(value_5)
        value_7 = local_t2p_l780_fbfd6948bc_3
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l777_73013fae5a_0
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l780_fbfd6948bc_3
        value_12 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_11, 0.0, True)
        value_13 = unit_c3722fe670d9.fn____npm_cache_packages_77ff974cddf37ce0f2_7ccb05c991(state, value_6, value_8, value_10, value_12, True)
        return value_13
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_77ff974cddf37ce0f2_ab64b8d565 = False
def fn____npm_cache_packages_77ff974cddf37ce0f2_ab64b8d565(state, local_t2p_l947_dfaeb78d22_0, local_t2p_l948_6a49b6293e_1, local_t2p_l949_8b2ab5495f_2, local_t2p_l950_7de07bd2bf_3, _by_value=False):
    "Generated function: fn____npm_cache_packages_77ff974cddf37ce0f2_ab64b8d565"
    if not _by_value:
        local_t2p_l947_dfaeb78d22_0 = local_t2p_l947_dfaeb78d22_0._value if not local_t2p_l947_dfaeb78d22_0._state else local_t2p_l947_dfaeb78d22_0.get()
        local_t2p_l948_6a49b6293e_1 = local_t2p_l948_6a49b6293e_1._value if not local_t2p_l948_6a49b6293e_1._state else local_t2p_l948_6a49b6293e_1.get()
        local_t2p_l950_7de07bd2bf_3 = local_t2p_l950_7de07bd2bf_3._value if not local_t2p_l950_7de07bd2bf_3._state else local_t2p_l950_7de07bd2bf_3.get()
    global _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_ab64b8d565, unit_51fda80c043a, unit_9efdf695ef3d
    if not _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_ab64b8d565:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_npm_immer.units.dist.immer_de4d652390.functions import part_3 as unit_9efdf695ef3d
        _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_ab64b8d565 = True
    try:
        value_5 = local_t2p_l948_6a49b6293e_1
        value_6 = _Cell(value_5)
        value_7 = local_t2p_l950_7de07bd2bf_3
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l947_dfaeb78d22_0
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l950_7de07bd2bf_3
        value_12 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_11, 0.0, True)
        value_13 = local_t2p_l950_7de07bd2bf_3
        value_14 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_13, 1.0, True)
        value_15 = unit_9efdf695ef3d.fn____npm_cache_packages_77ff974cddf37ce0f2_c30f2c1893(state, value_6, value_8, value_10, value_12, value_14, True)
        return value_15
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_77ff974cddf37ce0f2_87a240c8e6 = False
def fn____npm_cache_packages_77ff974cddf37ce0f2_87a240c8e6(state, local_t2p_l1007_cf393ce8a8_0, local_t2p_l1008_bf0a245b94_1, local_t2p_l1009_59750beb02_2, local_t2p_l1010_9d06159309_3, _by_value=False):
    "Generated function: fn____npm_cache_packages_77ff974cddf37ce0f2_87a240c8e6"
    if not _by_value:
        local_t2p_l1007_cf393ce8a8_0 = local_t2p_l1007_cf393ce8a8_0._value if not local_t2p_l1007_cf393ce8a8_0._state else local_t2p_l1007_cf393ce8a8_0.get()
        local_t2p_l1008_bf0a245b94_1 = local_t2p_l1008_bf0a245b94_1._value if not local_t2p_l1008_bf0a245b94_1._state else local_t2p_l1008_bf0a245b94_1.get()
        local_t2p_l1010_9d06159309_3 = local_t2p_l1010_9d06159309_3._value if not local_t2p_l1010_9d06159309_3._state else local_t2p_l1010_9d06159309_3.get()
    global _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_87a240c8e6, unit_51fda80c043a, unit_c3722fe670d9
    if not _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_87a240c8e6:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_npm_immer.units.dist.immer_de4d652390.functions import part_7 as unit_c3722fe670d9
        _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_87a240c8e6 = True
    try:
        value_5 = local_t2p_l1008_bf0a245b94_1
        value_6 = _Cell(value_5)
        value_7 = local_t2p_l1010_9d06159309_3
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l1007_cf393ce8a8_0
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l1010_9d06159309_3
        value_12 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_11, 0.0, True)
        value_13 = local_t2p_l1010_9d06159309_3
        value_14 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_13, 1.0, True)
        value_15 = unit_c3722fe670d9.fn____npm_cache_packages_77ff974cddf37ce0f2_6866aae31f(state, value_6, value_8, value_10, value_12, value_14, True)
        return value_15
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_77ff974cddf37ce0f2_4c216ccdfb = False
def fn____npm_cache_packages_77ff974cddf37ce0f2_4c216ccdfb(state, local_t2p_l1119_a7f4635d43_0, local_t2p_l1120_c39107b961_1, local_t2p_l1121_bb05cbfa67_2, local_t2p_l1122_b3c1f89f72_3, local_t2p_l1123_ac5b5e871f_4, _by_value=False):
    "Generated function: fn____npm_cache_packages_77ff974cddf37ce0f2_4c216ccdfb"
    if not _by_value:
        local_t2p_l1123_ac5b5e871f_4 = local_t2p_l1123_ac5b5e871f_4._value if not local_t2p_l1123_ac5b5e871f_4._state else local_t2p_l1123_ac5b5e871f_4.get()
    global _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_4c216ccdfb, unit_014911dcc996, unit_978244ecfe9e, unit_a3f5c78ce292, unit_d79bc5f7d0bd, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_4c216ccdfb:
        from pcc_npm_immer.units.dist import immer_de4d652390 as unit_014911dcc996
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_4c216ccdfb = True
    try:
        value_6 = state.global____npm_cache_packages_77ff974cddf37ce0f2_08252c2175
        value_6 = value_6._value if not value_6._state else value_6.get()
        value_7 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_6, "getPrototypeOf", True)
        value_8 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_9 = local_t2p_l1123_ac5b5e871f_4
        value_10 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_9, "base_", True)
        value_11 = _Cell(value_10)
        value_12 = _Vector([value_11], 1)
        local_t2p_l1124_23445257a5_12 = _Cell(value_12)
        value_14 = local_t2p_l1124_23445257a5_12
        value_15 = value_14
        value_16 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_7, value_8, value_15, "getPrototypeOf", True, True)
        return value_16
        value_17 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_17
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_77ff974cddf37ce0f2_8ceb2dc75e = False
def fn____npm_cache_packages_77ff974cddf37ce0f2_8ceb2dc75e(state, local_t2p_l1210_f2562269ef_0, local_t2p_l1211_2004cbb1f3_1, local_t2p_l1212_1a9f128058_2, local_t2p_l1213_2ffbcadcdd_3, _by_value=False):
    "Generated function: fn____npm_cache_packages_77ff974cddf37ce0f2_8ceb2dc75e"
    if not _by_value:
        local_t2p_l1210_f2562269ef_0 = local_t2p_l1210_f2562269ef_0._value if not local_t2p_l1210_f2562269ef_0._state else local_t2p_l1210_f2562269ef_0.get()
        local_t2p_l1211_2004cbb1f3_1 = local_t2p_l1211_2004cbb1f3_1._value if not local_t2p_l1211_2004cbb1f3_1._state else local_t2p_l1211_2004cbb1f3_1.get()
        local_t2p_l1213_2ffbcadcdd_3 = local_t2p_l1213_2ffbcadcdd_3._value if not local_t2p_l1213_2ffbcadcdd_3._state else local_t2p_l1213_2ffbcadcdd_3.get()
    global _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_8ceb2dc75e, unit_51fda80c043a, unit_609a8d483fcd
    if not _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_8ceb2dc75e:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_npm_immer.units.dist.immer_de4d652390.functions import part_c as unit_609a8d483fcd
        _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_8ceb2dc75e = True
    try:
        value_5 = local_t2p_l1211_2004cbb1f3_1
        value_6 = _Cell(value_5)
        value_7 = local_t2p_l1213_2ffbcadcdd_3
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l1210_f2562269ef_0
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l1213_2ffbcadcdd_3
        value_12 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_11, 0.0, True)
        value_13 = unit_609a8d483fcd.fn____npm_cache_packages_77ff974cddf37ce0f2_e182154064(state, value_6, value_8, value_10, value_12, True)
        return value_13
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_77ff974cddf37ce0f2_3bee5b6488 = False
def fn____npm_cache_packages_77ff974cddf37ce0f2_3bee5b6488(state, local_t2p_l1260_54ede439a7_0, local_t2p_l1261_b8de300dd3_1, local_t2p_l1262_54f2257155_2, _by_value=False):
    "Generated function: fn____npm_cache_packages_77ff974cddf37ce0f2_3bee5b6488"
    if not _by_value:
        local_t2p_l1261_b8de300dd3_1 = local_t2p_l1261_b8de300dd3_1._value if not local_t2p_l1261_b8de300dd3_1._state else local_t2p_l1261_b8de300dd3_1.get()
        local_t2p_l1262_54f2257155_2 = local_t2p_l1262_54f2257155_2._value if not local_t2p_l1262_54f2257155_2._state else local_t2p_l1262_54f2257155_2.get()
    global _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_3bee5b6488, unit_4d89f1d7a209, unit_d79bc5f7d0bd
    if not _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_3bee5b6488:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_3bee5b6488 = True
    try:
        value_4 = local_t2p_l1261_b8de300dd3_1
        local_t2p_l1263_ded13b6c2a_4 = value_4
        value_6 = "autoFreeze_"
        value_7 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_6,))
        local_t2p_l1264_205ab2dc4c_7 = value_7
        value_9 = local_t2p_l1262_54f2257155_2
        local_t2p_l1265_ed8f8ec145_9 = value_9
        value_11 = local_t2p_l1263_ded13b6c2a_4
        value_12 = local_t2p_l1264_205ab2dc4c_7
        value_13 = local_t2p_l1265_ed8f8ec145_9
        value_14 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSetKeyMode_354490____2404afdcf5(state, value_11, value_12, value_13, True, True)
        value_15 = local_t2p_l1265_ed8f8ec145_9
        value_16 = value_15
        value_17 = value_16
        value_18 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_18
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_77ff974cddf37ce0f2_d66cfb0399 = False
def fn____npm_cache_packages_77ff974cddf37ce0f2_d66cfb0399(state, local_t2p_l1266_4b898b4f34_0, local_t2p_l1267_d33e6ac9cb_1, local_t2p_l1268_099379b84d_2, _by_value=False):
    "Generated function: fn____npm_cache_packages_77ff974cddf37ce0f2_d66cfb0399"
    if not _by_value:
        local_t2p_l1266_4b898b4f34_0 = local_t2p_l1266_4b898b4f34_0._value if not local_t2p_l1266_4b898b4f34_0._state else local_t2p_l1266_4b898b4f34_0.get()
        local_t2p_l1267_d33e6ac9cb_1 = local_t2p_l1267_d33e6ac9cb_1._value if not local_t2p_l1267_d33e6ac9cb_1._state else local_t2p_l1267_d33e6ac9cb_1.get()
        local_t2p_l1268_099379b84d_2 = local_t2p_l1268_099379b84d_2._value if not local_t2p_l1268_099379b84d_2._state else local_t2p_l1268_099379b84d_2.get()
    global _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_d66cfb0399, unit_51fda80c043a
    if not _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_d66cfb0399:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_d66cfb0399 = True
    try:
        value_4 = local_t2p_l1266_4b898b4f34_0
        value_5 = _Cell(value_4)
        value_6 = local_t2p_l1267_d33e6ac9cb_1
        value_7 = local_t2p_l1268_099379b84d_2
        value_8 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_7, 0.0, True)
        value_9 = fn____npm_cache_packages_77ff974cddf37ce0f2_3bee5b6488(state, value_5, value_6, value_8, True)
        return value_9
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_77ff974cddf37ce0f2_a3dddc44c9 = False
def fn____npm_cache_packages_77ff974cddf37ce0f2_a3dddc44c9(state, local_t2p_l1278_68996767a6_0, local_t2p_l1279_3218deda96_1, local_t2p_l1280_d765974cf1_2, _by_value=False):
    "Generated function: fn____npm_cache_packages_77ff974cddf37ce0f2_a3dddc44c9"
    if not _by_value:
        local_t2p_l1279_3218deda96_1 = local_t2p_l1279_3218deda96_1._value if not local_t2p_l1279_3218deda96_1._state else local_t2p_l1279_3218deda96_1.get()
        local_t2p_l1280_d765974cf1_2 = local_t2p_l1280_d765974cf1_2._value if not local_t2p_l1280_d765974cf1_2._state else local_t2p_l1280_d765974cf1_2.get()
    global _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_a3dddc44c9, unit_4d89f1d7a209, unit_d79bc5f7d0bd
    if not _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_a3dddc44c9:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_a3dddc44c9 = True
    try:
        value_4 = local_t2p_l1279_3218deda96_1
        local_t2p_l1281_1d37910f04_4 = value_4
        value_6 = "useStrictIteration_"
        value_7 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_6,))
        local_t2p_l1282_a3c76ab328_7 = value_7
        value_9 = local_t2p_l1280_d765974cf1_2
        local_t2p_l1283_c52587626a_9 = value_9
        value_11 = local_t2p_l1281_1d37910f04_4
        value_12 = local_t2p_l1282_a3c76ab328_7
        value_13 = local_t2p_l1283_c52587626a_9
        value_14 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSetKeyMode_354490____2404afdcf5(state, value_11, value_12, value_13, True, True)
        value_15 = local_t2p_l1283_c52587626a_9
        value_16 = value_15
        value_17 = value_16
        value_18 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_18
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_77ff974cddf37ce0f2_e23f40d171 = False
def fn____npm_cache_packages_77ff974cddf37ce0f2_e23f40d171(state, local_t2p_l1284_8eb395771a_0, local_t2p_l1285_349f76df3f_1, local_t2p_l1286_6858a65314_2, _by_value=False):
    "Generated function: fn____npm_cache_packages_77ff974cddf37ce0f2_e23f40d171"
    if not _by_value:
        local_t2p_l1284_8eb395771a_0 = local_t2p_l1284_8eb395771a_0._value if not local_t2p_l1284_8eb395771a_0._state else local_t2p_l1284_8eb395771a_0.get()
        local_t2p_l1285_349f76df3f_1 = local_t2p_l1285_349f76df3f_1._value if not local_t2p_l1285_349f76df3f_1._state else local_t2p_l1285_349f76df3f_1.get()
        local_t2p_l1286_6858a65314_2 = local_t2p_l1286_6858a65314_2._value if not local_t2p_l1286_6858a65314_2._state else local_t2p_l1286_6858a65314_2.get()
    global _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_e23f40d171, unit_51fda80c043a
    if not _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_e23f40d171:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_e23f40d171 = True
    try:
        value_4 = local_t2p_l1284_8eb395771a_0
        value_5 = _Cell(value_4)
        value_6 = local_t2p_l1285_349f76df3f_1
        value_7 = local_t2p_l1286_6858a65314_2
        value_8 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_7, 0.0, True)
        value_9 = fn____npm_cache_packages_77ff974cddf37ce0f2_a3dddc44c9(state, value_5, value_6, value_8, True)
        return value_9
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_77ff974cddf37ce0f2_bacf8f50d5 = False
def fn____npm_cache_packages_77ff974cddf37ce0f2_bacf8f50d5(state, local_t2p_l1446_00fdbe6111_0, local_t2p_l1447_d40dc0db3a_1, local_t2p_l1448_57f6fbc394_2, local_t2p_l1449_bccc8241d6_3, local_t2p_l1450_b5967a632e_4, local_t2p_l1451_1d76c18c75_5, local_t2p_l1452_e5cf3b933a_6, local_t2p_l1453_f235627b99_7, _by_value=False):
    "Generated function: fn____npm_cache_packages_77ff974cddf37ce0f2_bacf8f50d5"
    if not _by_value:
        local_t2p_l1446_00fdbe6111_0 = local_t2p_l1446_00fdbe6111_0._value if not local_t2p_l1446_00fdbe6111_0._state else local_t2p_l1446_00fdbe6111_0.get()
        local_t2p_l1447_d40dc0db3a_1 = local_t2p_l1447_d40dc0db3a_1._value if not local_t2p_l1447_d40dc0db3a_1._state else local_t2p_l1447_d40dc0db3a_1.get()
        local_t2p_l1448_57f6fbc394_2 = local_t2p_l1448_57f6fbc394_2._value if not local_t2p_l1448_57f6fbc394_2._state else local_t2p_l1448_57f6fbc394_2.get()
        local_t2p_l1452_e5cf3b933a_6 = local_t2p_l1452_e5cf3b933a_6._value if not local_t2p_l1452_e5cf3b933a_6._state else local_t2p_l1452_e5cf3b933a_6.get()
        local_t2p_l1453_f235627b99_7 = local_t2p_l1453_f235627b99_7._value if not local_t2p_l1453_f235627b99_7._state else local_t2p_l1453_f235627b99_7.get()
    global _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_bacf8f50d5, unit_51fda80c043a, unit_7b3fe7ddb961, unit_ac2a4879f67a, unit_d79bc5f7d0bd, unit_de913ad79b15
    if not _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_bacf8f50d5:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_npm_immer.units.dist.immer_de4d652390.functions import part_1 as unit_de913ad79b15
        _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_bacf8f50d5 = True
    try:
        value_9 = local_t2p_l1447_d40dc0db3a_1
        local_t2p_l1454_ea662182fb_9 = value_9
        value_11 = local_t2p_l1454_ea662182fb_9
        value_12 = "produceWithPatches"
        value_13 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_12,))
        value_14 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_11, value_13, True)
        local_t2p_l1455_12aa55b642_14 = value_14
        value_16 = local_t2p_l1454_ea662182fb_9
        value_17 = local_t2p_l1455_12aa55b642_14
        value_18 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_16, value_17, True)
        local_t2p_l1456_c9ca9afa10_18 = value_18
        value_20 = local_t2p_l1456_c9ca9afa10_18
        value_21 = local_t2p_l1454_ea662182fb_9
        value_22 = local_t2p_l1455_12aa55b642_14
        value_23 = local_t2p_l1452_e5cf3b933a_6
        value_24 = _Cell(value_23)
        value_25 = local_t2p_l1446_00fdbe6111_0
        value_26 = _Cell(value_25)
        value_27 = local_t2p_l1448_57f6fbc394_2
        value_28 = _Cell(value_27)
        value_29 = local_t2p_l1453_f235627b99_7
        value_30 = _Cell(value_29)
        def value_31(capture0, capture1, capture2):
            def invoke(argument3, argument4, argument5, argument6):
                return unit_de913ad79b15.fn____npm_cache_packages_77ff974cddf37ce0f2_1f7752b96e(state, capture0, capture1, capture2, _Cell(argument3), _Cell(argument4), _Cell(argument5), _Cell(argument6))
            def clone():
                value_32 = capture0._value if not capture0._state else capture0.get()
                value_33 = _Cell(value_32)
                value_34 = capture1._value if not capture1._state else capture1.get()
                value_35 = _storage._copy_e18b50ad06c684(value_34, True)
                value_36 = _Cell(value_35)
                value_37 = capture2._value if not capture2._state else capture2.get()
                value_38 = _storage._copy_e18b50ad06c684(value_37, True)
                value_39 = _Cell(value_38)
                return value_31(value_33, value_36, value_39)
            return _Function(unit_de913ad79b15.fn____npm_cache_packages_77ff974cddf37ce0f2_1f7752b96e, invoke, clone, state._function_code(unit_de913ad79b15.fn____npm_cache_packages_77ff974cddf37ce0f2_1f7752b96e), (state, capture0, capture1, capture2,))
        value_40 = value_31(value_26, value_28, value_30)
        value_41 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, "", 1.0, "", False, True, value_40, True)
        value_42 = _Cell(value_41)
        value_43 = _Vector([value_24, value_42], 2)
        local_t2p_l1457_fed9838c88_43 = _Cell(value_43)
        value_45 = local_t2p_l1457_fed9838c88_43
        value_46 = value_45
        value_47 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_20, value_21, value_22, value_46, True)
        value_48 = value_47
        return value_48
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_77ff974cddf37ce0f2_5078eb93aa = False
def fn____npm_cache_packages_77ff974cddf37ce0f2_5078eb93aa(state, local_t2p_l1878_8fe7fe1461_0, local_t2p_l1879_d1454baf46_1, local_t2p_l1880_657ac10569_2, local_t2p_l1881_7b0c7ba553_3, local_t2p_l1882_24408d83c1_4, local_t2p_l1883_7eedaf20ca_5, local_t2p_l1884_e2935acd67_6, local_t2p_l1885_76ecdb8310_7, local_t2p_l1886_7ac3c057ab_8, _by_value=False):
    "Generated function: fn____npm_cache_packages_77ff974cddf37ce0f2_5078eb93aa"
    if not _by_value:
        local_t2p_l1878_8fe7fe1461_0 = local_t2p_l1878_8fe7fe1461_0._value if not local_t2p_l1878_8fe7fe1461_0._state else local_t2p_l1878_8fe7fe1461_0.get()
        local_t2p_l1883_7eedaf20ca_5 = local_t2p_l1883_7eedaf20ca_5._value if not local_t2p_l1883_7eedaf20ca_5._state else local_t2p_l1883_7eedaf20ca_5.get()
        local_t2p_l1884_e2935acd67_6 = local_t2p_l1884_e2935acd67_6._value if not local_t2p_l1884_e2935acd67_6._state else local_t2p_l1884_e2935acd67_6.get()
        local_t2p_l1885_76ecdb8310_7 = local_t2p_l1885_76ecdb8310_7._value if not local_t2p_l1885_76ecdb8310_7._state else local_t2p_l1885_76ecdb8310_7.get()
        local_t2p_l1886_7ac3c057ab_8 = local_t2p_l1886_7ac3c057ab_8._value if not local_t2p_l1886_7ac3c057ab_8._state else local_t2p_l1886_7ac3c057ab_8.get()
    global _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_5078eb93aa, unit_014911dcc996, unit_232313f05355, unit_51fda80c043a, unit_7b3fe7ddb961, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_c5fed1039dd5, unit_d79bc5f7d0bd, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_5078eb93aa:
        from pcc_npm_immer.units.dist import immer_de4d652390 as unit_014911dcc996
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_5078eb93aa = True
    try:
        value_10 = local_t2p_l1885_76ecdb8310_7
        local_t2p_l1887_e8d24eeff2_10 = value_10
        value_12 = local_t2p_l1887_e8d24eeff2_10
        value_13 = "push"
        value_14 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_13,))
        value_15 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_12, value_14, True)
        local_t2p_l1888_4a70e2bfc5_15 = value_15
        value_17 = local_t2p_l1887_e8d24eeff2_10
        value_18 = local_t2p_l1888_4a70e2bfc5_15
        value_19 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_17, value_18, True)
        local_t2p_l1889_15e4a43fb1_19 = value_19
        value_21 = local_t2p_l1889_15e4a43fb1_19
        value_22 = local_t2p_l1887_e8d24eeff2_10
        value_23 = local_t2p_l1888_4a70e2bfc5_15
        value_24 = unit_232313f05355.fn_t2p_rt_core_ts_jsObjectNew_21134____b62172c965(state)
        local_t2p_l1890_ed09ee3299_24 = value_24
        value_26 = local_t2p_l1890_ed09ee3299_24
        value_27 = local_t2p_l1878_8fe7fe1461_0
        value_28 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_27, True)
        value_29 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_26, "op", value_28, True)
        value_30 = local_t2p_l1890_ed09ee3299_24
        value_31 = _Vector([], 0)
        local_t2p_l1891_a5f4bf42ff_31 = _Cell(value_31)
        value_33 = local_t2p_l1891_a5f4bf42ff_31
        value_34 = value_33
        value_35 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArrayNew_64670____2ea65cc3ef(state, value_34, True)
        value_36 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_30, "path", value_35, True)
        value_37 = local_t2p_l1890_ed09ee3299_24
        value_38 = local_t2p_l1884_e2935acd67_6
        value_39 = state.global____npm_cache_packages_77ff974cddf37ce0f2_afd67f157c
        value_39 = value_39._value if not value_39._state else value_39.get()
        value_40 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_39, "NOTHING", True)
        value_41 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_38, value_40, True)
        value_42 = value_41
        value_43 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_42,))
        value_44 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_43, True)
        if value_44:
            value_46 = 0.0
            value_47 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_46,))
            value_48 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
            value_49 = value_48
            value_45 = value_49
        else:
            value_50 = local_t2p_l1884_e2935acd67_6
            value_45 = value_50
        value_51 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_37, "value", value_45, True)
        value_52 = local_t2p_l1890_ed09ee3299_24
        value_53 = value_52
        value_54 = _Cell(value_53)
        value_55 = _Vector([value_54], 1)
        local_t2p_l1892_7e834fefd5_55 = _Cell(value_55)
        value_57 = local_t2p_l1892_7e834fefd5_55
        value_58 = value_57
        value_59 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_21, value_22, value_23, value_58, True)
        value_60 = value_59
        value_61 = local_t2p_l1886_7ac3c057ab_8
        local_t2p_l1893_8b144a1ce0_61 = value_61
        value_63 = local_t2p_l1893_8b144a1ce0_61
        value_64 = "push"
        value_65 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_64,))
        value_66 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_63, value_65, True)
        local_t2p_l1894_2c10ac8920_66 = value_66
        value_68 = local_t2p_l1893_8b144a1ce0_61
        value_69 = local_t2p_l1894_2c10ac8920_66
        value_70 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_68, value_69, True)
        local_t2p_l1895_7046e2934f_70 = value_70
        value_72 = local_t2p_l1895_7046e2934f_70
        value_73 = local_t2p_l1893_8b144a1ce0_61
        value_74 = local_t2p_l1894_2c10ac8920_66
        value_75 = unit_232313f05355.fn_t2p_rt_core_ts_jsObjectNew_21134____b62172c965(state)
        local_t2p_l1896_d8e19aa529_75 = value_75
        value_77 = local_t2p_l1896_d8e19aa529_75
        value_78 = local_t2p_l1878_8fe7fe1461_0
        value_79 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_78, True)
        value_80 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_77, "op", value_79, True)
        value_81 = local_t2p_l1896_d8e19aa529_75
        value_82 = _Vector([], 0)
        local_t2p_l1897_b3d2fb176d_82 = _Cell(value_82)
        value_84 = local_t2p_l1897_b3d2fb176d_82
        value_85 = value_84
        value_86 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArrayNew_64670____2ea65cc3ef(state, value_85, True)
        value_87 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_81, "path", value_86, True)
        value_88 = local_t2p_l1896_d8e19aa529_75
        value_89 = local_t2p_l1883_7eedaf20ca_5
        value_90 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_88, "value", value_89, True)
        value_91 = local_t2p_l1896_d8e19aa529_75
        value_92 = value_91
        value_93 = _Cell(value_92)
        value_94 = _Vector([value_93], 1)
        local_t2p_l1898_567562dcd4_94 = _Cell(value_94)
        value_96 = local_t2p_l1898_567562dcd4_94
        value_97 = value_96
        value_98 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_72, value_73, value_74, value_97, True)
        value_99 = value_98
        value_100 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_100
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_77ff974cddf37ce0f2_c95c53c13e = False
def fn____npm_cache_packages_77ff974cddf37ce0f2_c95c53c13e(state, local_t2p_l2006_4eeafad773_0, local_t2p_l2007_8fcd3faea7_1, local_t2p_l2008_5f870fe065_2, local_t2p_l2009_f670b30780_3, local_t2p_l2010_212b194a15_4, local_t2p_l2011_a12269e2a2_5, local_t2p_l2012_bae27620fb_6, local_t2p_l2013_55024c2d40_7, local_t2p_l2014_0259681da8_8, local_t2p_l2015_5f0ad967f0_9, local_t2p_l2016_ca709060e8_10, _by_value=False):
    "Generated function: fn____npm_cache_packages_77ff974cddf37ce0f2_c95c53c13e"
    if not _by_value:
        local_t2p_l2006_4eeafad773_0 = local_t2p_l2006_4eeafad773_0._value if not local_t2p_l2006_4eeafad773_0._state else local_t2p_l2006_4eeafad773_0.get()
        local_t2p_l2007_8fcd3faea7_1 = local_t2p_l2007_8fcd3faea7_1._value if not local_t2p_l2007_8fcd3faea7_1._state else local_t2p_l2007_8fcd3faea7_1.get()
        local_t2p_l2008_5f870fe065_2 = local_t2p_l2008_5f870fe065_2._value if not local_t2p_l2008_5f870fe065_2._state else local_t2p_l2008_5f870fe065_2.get()
        local_t2p_l2009_f670b30780_3 = local_t2p_l2009_f670b30780_3._value if not local_t2p_l2009_f670b30780_3._state else local_t2p_l2009_f670b30780_3.get()
        local_t2p_l2010_212b194a15_4 = local_t2p_l2010_212b194a15_4._value if not local_t2p_l2010_212b194a15_4._state else local_t2p_l2010_212b194a15_4.get()
        local_t2p_l2015_5f0ad967f0_9 = local_t2p_l2015_5f0ad967f0_9._value if not local_t2p_l2015_5f0ad967f0_9._state else local_t2p_l2015_5f0ad967f0_9.get()
        local_t2p_l2016_ca709060e8_10 = local_t2p_l2016_ca709060e8_10._value if not local_t2p_l2016_ca709060e8_10._state else local_t2p_l2016_ca709060e8_10.get()
    global _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_c95c53c13e, unit_51fda80c043a, unit_7b3fe7ddb961, unit_96befe66df6e, unit_ac2a4879f67a, unit_d79bc5f7d0bd
    if not _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_c95c53c13e:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_npm_immer.units.dist.immer_de4d652390.functions import part_9 as unit_96befe66df6e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_c95c53c13e = True
    try:
        value_12 = local_t2p_l2016_ca709060e8_10
        local_t2p_l2017_f3861869a8_12 = value_12
        value_14 = local_t2p_l2017_f3861869a8_12
        value_15 = "forEach"
        value_16 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_15,))
        value_17 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_14, value_16, True)
        local_t2p_l2018_b7ee36701f_17 = value_17
        value_19 = local_t2p_l2017_f3861869a8_12
        value_20 = local_t2p_l2018_b7ee36701f_17
        value_21 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_19, value_20, True)
        local_t2p_l2019_15fb981a03_21 = value_21
        value_23 = local_t2p_l2019_15fb981a03_21
        value_24 = local_t2p_l2017_f3861869a8_12
        value_25 = local_t2p_l2018_b7ee36701f_17
        value_26 = local_t2p_l2006_4eeafad773_0
        value_27 = _Cell(value_26)
        value_28 = local_t2p_l2007_8fcd3faea7_1
        value_29 = _Cell(value_28)
        value_30 = local_t2p_l2008_5f870fe065_2
        value_31 = _Cell(value_30)
        value_32 = local_t2p_l2009_f670b30780_3
        value_33 = _Cell(value_32)
        value_34 = local_t2p_l2015_5f0ad967f0_9
        value_35 = _Cell(value_34)
        value_36 = local_t2p_l2010_212b194a15_4
        value_37 = _Cell(value_36)
        def value_38(capture0, capture1, capture2, capture3, capture4, capture5):
            def invoke(argument6, argument7, argument8, argument9):
                return unit_96befe66df6e.fn____npm_cache_packages_77ff974cddf37ce0f2_119359ed1e(state, capture0, capture1, capture2, capture3, capture4, capture5, _Cell(argument6), _Cell(argument7), _Cell(argument8), _Cell(argument9))
            def clone():
                value_39 = capture0._value if not capture0._state else capture0.get()
                value_40 = _Cell(value_39)
                value_41 = capture1._value if not capture1._state else capture1.get()
                value_42 = _Cell(value_41)
                value_43 = capture2._value if not capture2._state else capture2.get()
                value_44 = _Cell(value_43)
                value_45 = capture3._value if not capture3._state else capture3.get()
                value_46 = _Cell(value_45)
                value_47 = capture4._value if not capture4._state else capture4.get()
                value_48 = _storage._copy_e18b50ad06c684(value_47, True)
                value_49 = _Cell(value_48)
                value_50 = capture5._value if not capture5._state else capture5.get()
                value_51 = _Cell(value_50)
                return value_38(value_40, value_42, value_44, value_46, value_49, value_51)
            return _Function(unit_96befe66df6e.fn____npm_cache_packages_77ff974cddf37ce0f2_119359ed1e, invoke, clone, state._function_code(unit_96befe66df6e.fn____npm_cache_packages_77ff974cddf37ce0f2_119359ed1e), (state, capture0, capture1, capture2, capture3, capture4, capture5,))
        value_52 = value_38(value_27, value_29, value_31, value_33, value_35, value_37)
        value_53 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, "", 1.0, "", False, True, value_52, True)
        value_54 = _Cell(value_53)
        value_55 = _Vector([value_54], 1)
        local_t2p_l2020_a4e788f130_55 = _Cell(value_55)
        value_57 = local_t2p_l2020_a4e788f130_55
        value_58 = value_57
        value_59 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_23, value_24, value_25, value_58, True)
        value_60 = value_59
        value_61 = local_t2p_l2015_5f0ad967f0_9
        return value_61
        value_62 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_62
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_77ff974cddf37ce0f2_c78fe07419 = False
def fn____npm_cache_packages_77ff974cddf37ce0f2_c78fe07419(state, local_t2p_l2141_f343ed8047_0, local_t2p_l2142_9ddc4df635_1, local_t2p_l2143_af3c324277_2, local_t2p_l2144_a848b50348_3, _by_value=False):
    "Generated function: fn____npm_cache_packages_77ff974cddf37ce0f2_c78fe07419"
    if not _by_value:
        local_t2p_l2141_f343ed8047_0 = local_t2p_l2141_f343ed8047_0._value if not local_t2p_l2141_f343ed8047_0._state else local_t2p_l2141_f343ed8047_0.get()
        local_t2p_l2142_9ddc4df635_1 = local_t2p_l2142_9ddc4df635_1._value if not local_t2p_l2142_9ddc4df635_1._state else local_t2p_l2142_9ddc4df635_1.get()
        local_t2p_l2143_af3c324277_2 = local_t2p_l2143_af3c324277_2._value if not local_t2p_l2143_af3c324277_2._state else local_t2p_l2143_af3c324277_2.get()
        local_t2p_l2144_a848b50348_3 = local_t2p_l2144_a848b50348_3._value if not local_t2p_l2144_a848b50348_3._state else local_t2p_l2144_a848b50348_3.get()
    global _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_c78fe07419, unit_51fda80c043a, unit_96befe66df6e
    if not _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_c78fe07419:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_npm_immer.units.dist.immer_de4d652390.functions import part_9 as unit_96befe66df6e
        _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_c78fe07419 = True
    try:
        value_5 = local_t2p_l2144_a848b50348_3
        value_6 = _Cell(value_5)
        value_7 = local_t2p_l2141_f343ed8047_0
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l2142_9ddc4df635_1
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l2143_af3c324277_2
        value_12 = _Cell(value_11)
        value_13 = local_t2p_l2144_a848b50348_3
        value_14 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_13, 0.0, True)
        value_15 = unit_96befe66df6e.fn____npm_cache_packages_77ff974cddf37ce0f2_0611367cec(state, value_6, value_8, value_10, value_12, value_14, True)
        return value_15
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_77ff974cddf37ce0f2_3f7556be42 = False
def fn____npm_cache_packages_77ff974cddf37ce0f2_3f7556be42(state, local_t2p_l2230_93866a0b9b_0, local_t2p_l2231_9b2a490b24_1, local_t2p_l2232_404e9e3f0f_2, local_t2p_l2233_2bdeed0a57_3, _by_value=False):
    "Generated function: fn____npm_cache_packages_77ff974cddf37ce0f2_3f7556be42"
    if not _by_value:
        local_t2p_l2230_93866a0b9b_0 = local_t2p_l2230_93866a0b9b_0._value if not local_t2p_l2230_93866a0b9b_0._state else local_t2p_l2230_93866a0b9b_0.get()
        local_t2p_l2231_9b2a490b24_1 = local_t2p_l2231_9b2a490b24_1._value if not local_t2p_l2231_9b2a490b24_1._state else local_t2p_l2231_9b2a490b24_1.get()
        local_t2p_l2232_404e9e3f0f_2 = local_t2p_l2232_404e9e3f0f_2._value if not local_t2p_l2232_404e9e3f0f_2._state else local_t2p_l2232_404e9e3f0f_2.get()
        local_t2p_l2233_2bdeed0a57_3 = local_t2p_l2233_2bdeed0a57_3._value if not local_t2p_l2233_2bdeed0a57_3._state else local_t2p_l2233_2bdeed0a57_3.get()
    global _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_3f7556be42, unit_51fda80c043a, unit_e3b8b841a18a
    if not _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_3f7556be42:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_npm_immer.units.dist.immer_de4d652390.functions import part_8 as unit_e3b8b841a18a
        _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_3f7556be42 = True
    try:
        value_5 = local_t2p_l2233_2bdeed0a57_3
        value_6 = _Cell(value_5)
        value_7 = local_t2p_l2230_93866a0b9b_0
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l2231_9b2a490b24_1
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l2232_404e9e3f0f_2
        value_12 = _Cell(value_11)
        value_13 = local_t2p_l2233_2bdeed0a57_3
        value_14 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_13, 0.0, True)
        value_15 = unit_e3b8b841a18a.fn____npm_cache_packages_77ff974cddf37ce0f2_b90db02c23(state, value_6, value_8, value_10, value_12, value_14, True)
        return value_15
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_77ff974cddf37ce0f2_5822796871 = False
def fn____npm_cache_packages_77ff974cddf37ce0f2_5822796871(state, local_t2p_l2272_3a3034b26b_0, local_t2p_l2273_27c24d3fb4_1, local_t2p_l2274_fd9289a24d_2, local_t2p_l2275_b868aa19b7_3, local_t2p_l2276_d5d6ecaea4_4, local_t2p_l2277_ea4ee45495_5, _by_value=False):
    "Generated function: fn____npm_cache_packages_77ff974cddf37ce0f2_5822796871"
    if not _by_value:
        local_t2p_l2272_3a3034b26b_0 = local_t2p_l2272_3a3034b26b_0._value if not local_t2p_l2272_3a3034b26b_0._state else local_t2p_l2272_3a3034b26b_0.get()
        local_t2p_l2273_27c24d3fb4_1 = local_t2p_l2273_27c24d3fb4_1._value if not local_t2p_l2273_27c24d3fb4_1._state else local_t2p_l2273_27c24d3fb4_1.get()
        local_t2p_l2274_fd9289a24d_2 = local_t2p_l2274_fd9289a24d_2._value if not local_t2p_l2274_fd9289a24d_2._state else local_t2p_l2274_fd9289a24d_2.get()
        local_t2p_l2275_b868aa19b7_3 = local_t2p_l2275_b868aa19b7_3._value if not local_t2p_l2275_b868aa19b7_3._state else local_t2p_l2275_b868aa19b7_3.get()
        local_t2p_l2276_d5d6ecaea4_4 = local_t2p_l2276_d5d6ecaea4_4._value if not local_t2p_l2276_d5d6ecaea4_4._state else local_t2p_l2276_d5d6ecaea4_4.get()
        local_t2p_l2277_ea4ee45495_5 = local_t2p_l2277_ea4ee45495_5._value if not local_t2p_l2277_ea4ee45495_5._state else local_t2p_l2277_ea4ee45495_5.get()
    global _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_5822796871, unit_2bc0b27e3f94, unit_51fda80c043a
    if not _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_5822796871:
        from pcc_npm_immer.units.dist.immer_de4d652390.functions import part_f as unit_2bc0b27e3f94
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_5822796871 = True
    try:
        value_7 = local_t2p_l2272_3a3034b26b_0
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l2273_27c24d3fb4_1
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l2274_fd9289a24d_2
        value_12 = _Cell(value_11)
        value_13 = local_t2p_l2276_d5d6ecaea4_4
        value_14 = local_t2p_l2275_b868aa19b7_3
        value_15 = _Cell(value_14)
        value_16 = local_t2p_l2277_ea4ee45495_5
        value_17 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_16, 0.0, True)
        value_18 = unit_2bc0b27e3f94.fn____npm_cache_packages_77ff974cddf37ce0f2_a9cced1001(state, value_8, value_10, value_12, value_13, value_15, value_17, True)
        return value_18
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_77ff974cddf37ce0f2_7bc19e4679 = False
def fn____npm_cache_packages_77ff974cddf37ce0f2_7bc19e4679(state, local_t2p_l2395_24c24955ca_0, local_t2p_l2396_f7888f7815_1, local_t2p_l2397_41e4c50039_2, local_t2p_l2398_8fbc045fe4_3, local_t2p_l2399_59d403042f_4, local_t2p_l2400_f66aabf3ee_5, local_t2p_l2401_867febf691_6, local_t2p_l2402_533fd0da7e_7, local_t2p_l2403_13502bb314_8, local_t2p_l2404_3c43f612dd_9, _by_value=False):
    "Generated function: fn____npm_cache_packages_77ff974cddf37ce0f2_7bc19e4679"
    if not _by_value:
        local_t2p_l2396_f7888f7815_1 = local_t2p_l2396_f7888f7815_1._value if not local_t2p_l2396_f7888f7815_1._state else local_t2p_l2396_f7888f7815_1.get()
        local_t2p_l2397_41e4c50039_2 = local_t2p_l2397_41e4c50039_2._value if not local_t2p_l2397_41e4c50039_2._state else local_t2p_l2397_41e4c50039_2.get()
        local_t2p_l2398_8fbc045fe4_3 = local_t2p_l2398_8fbc045fe4_3._value if not local_t2p_l2398_8fbc045fe4_3._state else local_t2p_l2398_8fbc045fe4_3.get()
        local_t2p_l2403_13502bb314_8 = local_t2p_l2403_13502bb314_8._value if not local_t2p_l2403_13502bb314_8._state else local_t2p_l2403_13502bb314_8.get()
    global _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_7bc19e4679, unit_51fda80c043a, unit_7b3fe7ddb961, unit_ac2a4879f67a, unit_d79bc5f7d0bd
    if not _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_7bc19e4679:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_7bc19e4679 = True
    try:
        value_11 = local_t2p_l2397_41e4c50039_2
        local_t2p_l2405_4b627aeded_11 = value_11
        value_13 = local_t2p_l2405_4b627aeded_11
        value_14 = "call"
        value_15 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_14,))
        value_16 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_13, value_15, True)
        local_t2p_l2406_fa14c38769_16 = value_16
        value_18 = local_t2p_l2405_4b627aeded_11
        value_19 = local_t2p_l2406_fa14c38769_16
        value_20 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_18, value_19, True)
        local_t2p_l2407_7f7a6a023f_20 = value_20
        value_22 = local_t2p_l2407_7f7a6a023f_20
        value_23 = local_t2p_l2405_4b627aeded_11
        value_24 = local_t2p_l2406_fa14c38769_16
        value_25 = local_t2p_l2398_8fbc045fe4_3
        value_26 = _Cell(value_25)
        value_27 = local_t2p_l2396_f7888f7815_1
        local_t2p_l2408_d4fd08d81c_27 = value_27
        value_29 = local_t2p_l2408_d4fd08d81c_27
        value_30 = "get"
        value_31 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_30,))
        value_32 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_29, value_31, True)
        local_t2p_l2409_3809eed3a7_32 = value_32
        value_34 = local_t2p_l2408_d4fd08d81c_27
        value_35 = local_t2p_l2409_3809eed3a7_32
        value_36 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_34, value_35, True)
        local_t2p_l2410_073e2042a6_36 = value_36
        value_38 = local_t2p_l2410_073e2042a6_36
        value_39 = local_t2p_l2408_d4fd08d81c_27
        value_40 = local_t2p_l2409_3809eed3a7_32
        value_41 = local_t2p_l2403_13502bb314_8
        value_42 = _Cell(value_41)
        value_43 = _Vector([value_42], 1)
        local_t2p_l2411_6b69dab564_43 = _Cell(value_43)
        value_45 = local_t2p_l2411_6b69dab564_43
        value_46 = value_45
        value_47 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_38, value_39, value_40, value_46, True)
        value_48 = value_47
        value_49 = _Cell(value_48)
        value_50 = local_t2p_l2403_13502bb314_8
        value_51 = _Cell(value_50)
        value_52 = local_t2p_l2396_f7888f7815_1
        value_53 = _Cell(value_52)
        value_54 = _Vector([value_26, value_49, value_51, value_53], 4)
        local_t2p_l2412_688feffcb4_54 = _Cell(value_54)
        value_56 = local_t2p_l2412_688feffcb4_54
        value_57 = value_56
        value_58 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_22, value_23, value_24, value_57, True)
        value_59 = value_58
        value_60 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_60
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_77ff974cddf37ce0f2_ea99d0011a = False
def fn____npm_cache_packages_77ff974cddf37ce0f2_ea99d0011a(state, local_t2p_l2617_1742403929_0, local_t2p_l2618_c3eb5c4157_1, local_t2p_l2619_66cc41cc57_2, local_t2p_l2620_8127273fb5_3, local_t2p_l2621_c967de8961_4, local_t2p_l2622_3b5bba7ef5_5, local_t2p_l2623_4d66d539eb_6, local_t2p_l2624_5b39513ebe_7, _by_value=False):
    "Generated function: fn____npm_cache_packages_77ff974cddf37ce0f2_ea99d0011a"
    if not _by_value:
        local_t2p_l2617_1742403929_0 = local_t2p_l2617_1742403929_0._value if not local_t2p_l2617_1742403929_0._state else local_t2p_l2617_1742403929_0.get()
        local_t2p_l2621_c967de8961_4 = local_t2p_l2621_c967de8961_4._value if not local_t2p_l2621_c967de8961_4._state else local_t2p_l2621_c967de8961_4.get()
        local_t2p_l2622_3b5bba7ef5_5 = local_t2p_l2622_3b5bba7ef5_5._value if not local_t2p_l2622_3b5bba7ef5_5._state else local_t2p_l2622_3b5bba7ef5_5.get()
        local_t2p_l2623_4d66d539eb_6 = local_t2p_l2623_4d66d539eb_6._value if not local_t2p_l2623_4d66d539eb_6._state else local_t2p_l2623_4d66d539eb_6.get()
        local_t2p_l2624_5b39513ebe_7 = local_t2p_l2624_5b39513ebe_7._value if not local_t2p_l2624_5b39513ebe_7._state else local_t2p_l2624_5b39513ebe_7.get()
    global _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_ea99d0011a, unit_014911dcc996, unit_232313f05355, unit_4d89f1d7a209, unit_609a8d483fcd, unit_73e301235121, unit_7b3fe7ddb961, unit_978244ecfe9e, unit_a28d0c353178, unit_a3f5c78ce292, unit_d79bc5f7d0bd, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_ea99d0011a:
        from pcc_npm_immer.units.dist import immer_de4d652390 as unit_014911dcc996
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_npm_immer.units.dist.immer_de4d652390.functions import part_c as unit_609a8d483fcd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_ea99d0011a = True
    try:
        value_9 = local_t2p_l2621_c967de8961_4
        value_10 = local_t2p_l2620_8127273fb5_3._value if not local_t2p_l2620_8127273fb5_3._state else local_t2p_l2620_8127273fb5_3.get()
        value_11 = _Vector([], 0)
        local_t2p_l2625_0ac5c67c67_11 = _Cell(value_11)
        value_13 = local_t2p_l2625_0ac5c67c67_11
        value_14 = value_13
        value_15 = local_t2p_l2617_1742403929_0
        value_16 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_15, True)
        value_17 = local_t2p_l2624_5b39513ebe_7
        value_18 = unit_232313f05355.fn_t2p_rt_core_ts_jsSuperConstructValueAt_9_3e86d2dade(state, value_9, value_10, value_14, value_16, value_17, True)
        local_t2p_l2620_8127273fb5_3._value = value_18
        local_t2p_l2620_8127273fb5_3._state = 0
        value_19 = local_t2p_l2620_8127273fb5_3._value if not local_t2p_l2620_8127273fb5_3._state else local_t2p_l2620_8127273fb5_3.get()
        local_t2p_l2626_7b4300c799_19 = value_19
        value_21 = state.global____npm_cache_packages_77ff974cddf37ce0f2_978b8cd868
        value_21 = value_21._value if not value_21._state else value_21.get()
        value_22 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_21, "DRAFT_STATE", True)
        local_t2p_l2627_8f038299e1_22 = value_22
        value_24 = unit_232313f05355.fn_t2p_rt_core_ts_jsObjectNew_21134____b62172c965(state)
        local_t2p_l2628_bf5bed9e6d_24 = value_24
        value_26 = local_t2p_l2628_bf5bed9e6d_24
        value_27 = 2.0
        value_28 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_27,))
        value_29 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_26, "type_", value_28, True)
        value_30 = local_t2p_l2628_bf5bed9e6d_24
        value_31 = local_t2p_l2623_4d66d539eb_6
        value_32 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_30, "parent_", value_31, True)
        value_33 = local_t2p_l2628_bf5bed9e6d_24
        value_34 = local_t2p_l2623_4d66d539eb_6
        value_35 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_34, True)
        if value_35:
            value_37 = local_t2p_l2623_4d66d539eb_6
            value_38 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_37, "scope_", True)
            value_36 = value_38
        else:
            def value_39():
                def invoke(argument0, argument1, argument2, argument3):
                    return unit_609a8d483fcd.fn____npm_cache_packages_77ff974cddf37ce0f2_0b2c2e0cd6(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                def clone():
                    return value_39()
                return _Function(unit_609a8d483fcd.fn____npm_cache_packages_77ff974cddf37ce0f2_0b2c2e0cd6, invoke, clone, state._function_code(unit_609a8d483fcd.fn____npm_cache_packages_77ff974cddf37ce0f2_0b2c2e0cd6), (state, ))
            value_40 = value_39()
            value_41 = unit_73e301235121.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_4417b5a705(state, "___npm_cache_packages_77ff974cddf37ce0f28ebf3d80cde63ead56357d81f2962cbbb78e462b5dc32036b01b9b9d397795a625064e2c5d8e4551ae6a4d91810cf2480956efab38e56f_package_dist_immer_mjs:6942", "getCurrentScope", 0.0, "", True, True, value_40, True)
            value_42 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
            value_43 = _Vector([], 0)
            local_t2p_l2629_622a57bfde_43 = _Cell(value_43)
            value_45 = local_t2p_l2629_622a57bfde_43
            value_46 = value_45
            value_47 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_41, value_42, value_46, "getCurrentScope", True, True)
            value_36 = value_47
        value_48 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_33, "scope_", value_36, True)
        value_49 = local_t2p_l2628_bf5bed9e6d_24
        value_50 = False
        value_51 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_50,))
        value_52 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_49, "modified_", value_51, True)
        value_53 = local_t2p_l2628_bf5bed9e6d_24
        value_54 = False
        value_55 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_54,))
        value_56 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_53, "finalized_", value_55, True)
        value_57 = local_t2p_l2628_bf5bed9e6d_24
        value_58 = 0.0
        value_59 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_58,))
        value_60 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_61 = value_60
        value_62 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_57, "copy_", value_61, True)
        value_63 = local_t2p_l2628_bf5bed9e6d_24
        value_64 = 0.0
        value_65 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_64,))
        value_66 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_67 = value_66
        value_68 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_63, "assigned_", value_67, True)
        value_69 = local_t2p_l2628_bf5bed9e6d_24
        value_70 = local_t2p_l2622_3b5bba7ef5_5
        value_71 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_69, "base_", value_70, True)
        value_72 = local_t2p_l2628_bf5bed9e6d_24
        value_73 = local_t2p_l2620_8127273fb5_3._value if not local_t2p_l2620_8127273fb5_3._state else local_t2p_l2620_8127273fb5_3.get()
        value_74 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_72, "draft_", value_73, True)
        value_75 = local_t2p_l2628_bf5bed9e6d_24
        value_76 = False
        value_77 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_76,))
        value_78 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_75, "isManual_", value_77, True)
        value_79 = local_t2p_l2628_bf5bed9e6d_24
        value_80 = False
        value_81 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_80,))
        value_82 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_79, "revoked_", value_81, True)
        value_83 = local_t2p_l2628_bf5bed9e6d_24
        value_84 = value_83
        local_t2p_l2630_9eb1e8ccca_84 = value_84
        value_86 = local_t2p_l2626_7b4300c799_19
        value_87 = local_t2p_l2627_8f038299e1_22
        value_88 = local_t2p_l2630_9eb1e8ccca_84
        value_89 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSetKeyMode_354490____2404afdcf5(state, value_86, value_87, value_88, True, True)
        value_90 = local_t2p_l2630_9eb1e8ccca_84
        value_91 = value_90
        value_92 = value_91
        value_93 = local_t2p_l2620_8127273fb5_3._value if not local_t2p_l2620_8127273fb5_3._state else local_t2p_l2620_8127273fb5_3.get()
        return value_93
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_77ff974cddf37ce0f2_d081684916 = False
def fn____npm_cache_packages_77ff974cddf37ce0f2_d081684916(state, local_t2p_l2870_2aee5315ee_0, local_t2p_l2871_691a6d4acb_1, local_t2p_l2872_70ca752c9f_2, local_t2p_l2873_c16f6eaadb_3, local_t2p_l2874_8fdb0a19c9_4, local_t2p_l2875_fa6bfcd261_5, local_t2p_l2876_52add3e195_6, local_t2p_l2877_b1b7ff14a7_7, _by_value=False):
    "Generated function: fn____npm_cache_packages_77ff974cddf37ce0f2_d081684916"
    if not _by_value:
        local_t2p_l2870_2aee5315ee_0 = local_t2p_l2870_2aee5315ee_0._value if not local_t2p_l2870_2aee5315ee_0._state else local_t2p_l2870_2aee5315ee_0.get()
        local_t2p_l2874_8fdb0a19c9_4 = local_t2p_l2874_8fdb0a19c9_4._value if not local_t2p_l2874_8fdb0a19c9_4._state else local_t2p_l2874_8fdb0a19c9_4.get()
        local_t2p_l2875_fa6bfcd261_5 = local_t2p_l2875_fa6bfcd261_5._value if not local_t2p_l2875_fa6bfcd261_5._state else local_t2p_l2875_fa6bfcd261_5.get()
        local_t2p_l2876_52add3e195_6 = local_t2p_l2876_52add3e195_6._value if not local_t2p_l2876_52add3e195_6._state else local_t2p_l2876_52add3e195_6.get()
        local_t2p_l2877_b1b7ff14a7_7 = local_t2p_l2877_b1b7ff14a7_7._value if not local_t2p_l2877_b1b7ff14a7_7._state else local_t2p_l2877_b1b7ff14a7_7.get()
    global _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_d081684916, unit_014911dcc996, unit_232313f05355, unit_4d89f1d7a209, unit_609a8d483fcd, unit_73e301235121, unit_7b3fe7ddb961, unit_978244ecfe9e, unit_9cf40e83cb9a, unit_a28d0c353178, unit_a3f5c78ce292, unit_d79bc5f7d0bd, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_d081684916:
        from pcc_npm_immer.units.dist import immer_de4d652390 as unit_014911dcc996
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_npm_immer.units.dist.immer_de4d652390.functions import part_c as unit_609a8d483fcd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_d081684916 = True
    try:
        value_9 = local_t2p_l2874_8fdb0a19c9_4
        value_10 = local_t2p_l2873_c16f6eaadb_3._value if not local_t2p_l2873_c16f6eaadb_3._state else local_t2p_l2873_c16f6eaadb_3.get()
        value_11 = _Vector([], 0)
        local_t2p_l2878_02cfe5e390_11 = _Cell(value_11)
        value_13 = local_t2p_l2878_02cfe5e390_11
        value_14 = value_13
        value_15 = local_t2p_l2870_2aee5315ee_0
        value_16 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_15, True)
        value_17 = local_t2p_l2877_b1b7ff14a7_7
        value_18 = unit_232313f05355.fn_t2p_rt_core_ts_jsSuperConstructValueAt_9_3e86d2dade(state, value_9, value_10, value_14, value_16, value_17, True)
        local_t2p_l2873_c16f6eaadb_3._value = value_18
        local_t2p_l2873_c16f6eaadb_3._state = 0
        value_19 = local_t2p_l2873_c16f6eaadb_3._value if not local_t2p_l2873_c16f6eaadb_3._state else local_t2p_l2873_c16f6eaadb_3.get()
        local_t2p_l2879_a3a324f11c_19 = value_19
        value_21 = state.global____npm_cache_packages_77ff974cddf37ce0f2_978b8cd868
        value_21 = value_21._value if not value_21._state else value_21.get()
        value_22 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_21, "DRAFT_STATE", True)
        local_t2p_l2880_e3fd7a56c0_22 = value_22
        value_24 = unit_232313f05355.fn_t2p_rt_core_ts_jsObjectNew_21134____b62172c965(state)
        local_t2p_l2881_34a726802b_24 = value_24
        value_26 = local_t2p_l2881_34a726802b_24
        value_27 = 3.0
        value_28 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_27,))
        value_29 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_26, "type_", value_28, True)
        value_30 = local_t2p_l2881_34a726802b_24
        value_31 = local_t2p_l2876_52add3e195_6
        value_32 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_30, "parent_", value_31, True)
        value_33 = local_t2p_l2881_34a726802b_24
        value_34 = local_t2p_l2876_52add3e195_6
        value_35 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_34, True)
        if value_35:
            value_37 = local_t2p_l2876_52add3e195_6
            value_38 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_37, "scope_", True)
            value_36 = value_38
        else:
            def value_39():
                def invoke(argument0, argument1, argument2, argument3):
                    return unit_609a8d483fcd.fn____npm_cache_packages_77ff974cddf37ce0f2_0b2c2e0cd6(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                def clone():
                    return value_39()
                return _Function(unit_609a8d483fcd.fn____npm_cache_packages_77ff974cddf37ce0f2_0b2c2e0cd6, invoke, clone, state._function_code(unit_609a8d483fcd.fn____npm_cache_packages_77ff974cddf37ce0f2_0b2c2e0cd6), (state, ))
            value_40 = value_39()
            value_41 = unit_73e301235121.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_4417b5a705(state, "___npm_cache_packages_77ff974cddf37ce0f28ebf3d80cde63ead56357d81f2962cbbb78e462b5dc32036b01b9b9d397795a625064e2c5d8e4551ae6a4d91810cf2480956efab38e56f_package_dist_immer_mjs:6942", "getCurrentScope", 0.0, "", True, True, value_40, True)
            value_42 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
            value_43 = _Vector([], 0)
            local_t2p_l2882_d7691964a6_43 = _Cell(value_43)
            value_45 = local_t2p_l2882_d7691964a6_43
            value_46 = value_45
            value_47 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_41, value_42, value_46, "getCurrentScope", True, True)
            value_36 = value_47
        value_48 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_33, "scope_", value_36, True)
        value_49 = local_t2p_l2881_34a726802b_24
        value_50 = False
        value_51 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_50,))
        value_52 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_49, "modified_", value_51, True)
        value_53 = local_t2p_l2881_34a726802b_24
        value_54 = False
        value_55 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_54,))
        value_56 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_53, "finalized_", value_55, True)
        value_57 = local_t2p_l2881_34a726802b_24
        value_58 = 0.0
        value_59 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_58,))
        value_60 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_61 = value_60
        value_62 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_57, "copy_", value_61, True)
        value_63 = local_t2p_l2881_34a726802b_24
        value_64 = local_t2p_l2875_fa6bfcd261_5
        value_65 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_63, "base_", value_64, True)
        value_66 = local_t2p_l2881_34a726802b_24
        value_67 = local_t2p_l2873_c16f6eaadb_3._value if not local_t2p_l2873_c16f6eaadb_3._state else local_t2p_l2873_c16f6eaadb_3.get()
        value_68 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_66, "draft_", value_67, True)
        value_69 = local_t2p_l2881_34a726802b_24
        value_70 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "Map", True, True)
        value_71 = _Vector([], 0)
        local_t2p_l2883_26a18b66a6_71 = _Cell(value_71)
        value_73 = local_t2p_l2883_26a18b66a6_71
        value_74 = value_73
        value_75 = unit_73e301235121.fn_t2p_rt_core_ts_jsConstruct_93262____3fd04064d5(state, value_70, value_74, True)
        value_76 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_69, "drafts_", value_75, True)
        value_77 = local_t2p_l2881_34a726802b_24
        value_78 = False
        value_79 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_78,))
        value_80 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_77, "revoked_", value_79, True)
        value_81 = local_t2p_l2881_34a726802b_24
        value_82 = False
        value_83 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_82,))
        value_84 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_81, "isManual_", value_83, True)
        value_85 = local_t2p_l2881_34a726802b_24
        value_86 = value_85
        local_t2p_l2884_5eae0c7da6_86 = value_86
        value_88 = local_t2p_l2879_a3a324f11c_19
        value_89 = local_t2p_l2880_e3fd7a56c0_22
        value_90 = local_t2p_l2884_5eae0c7da6_86
        value_91 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSetKeyMode_354490____2404afdcf5(state, value_88, value_89, value_90, True, True)
        value_92 = local_t2p_l2884_5eae0c7da6_86
        value_93 = value_92
        value_94 = value_93
        value_95 = local_t2p_l2873_c16f6eaadb_3._value if not local_t2p_l2873_c16f6eaadb_3._state else local_t2p_l2873_c16f6eaadb_3.get()
        return value_95
        return None
    except _Return as returned:
        return returned.value
