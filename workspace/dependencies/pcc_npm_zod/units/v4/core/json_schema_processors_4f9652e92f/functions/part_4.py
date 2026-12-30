# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_npm_zod._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _leave, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_npm_zod import _values as _storage
_linked_fn____npm_cache_packages_e149b34141797f1bdf_63e4c20c60 = False
def fn____npm_cache_packages_e149b34141797f1bdf_63e4c20c60(state, local_t2p_l439_3c123da189_0, local_t2p_l440_8d797c0d3a_1, local_t2p_l441_8510a59661_2, local_t2p_l442_981916214f_3, local_t2p_l443_7cdff1acde_4, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_63e4c20c60"
    if not _by_value:
        local_t2p_l439_3c123da189_0 = local_t2p_l439_3c123da189_0._value if not local_t2p_l439_3c123da189_0._state else local_t2p_l439_3c123da189_0.get()
        local_t2p_l443_7cdff1acde_4 = local_t2p_l443_7cdff1acde_4._value if not local_t2p_l443_7cdff1acde_4._state else local_t2p_l443_7cdff1acde_4.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_63e4c20c60, unit_51fda80c043a, unit_7b3fe7ddb961, unit_ac2a4879f67a, unit_d79bc5f7d0bd
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_63e4c20c60:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_63e4c20c60 = True
    try:
        value_6 = local_t2p_l439_3c123da189_0
        local_t2p_l444_0c7325cf67_6 = value_6
        value_8 = local_t2p_l444_0c7325cf67_6
        value_9 = "includes"
        value_10 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_9,))
        value_11 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_8, value_10, True)
        local_t2p_l445_8af2c7bced_11 = value_11
        value_13 = local_t2p_l444_0c7325cf67_6
        value_14 = local_t2p_l445_8af2c7bced_11
        value_15 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_13, value_14, True)
        local_t2p_l446_a340583acc_15 = value_15
        value_17 = local_t2p_l446_a340583acc_15
        value_18 = local_t2p_l444_0c7325cf67_6
        value_19 = local_t2p_l445_8af2c7bced_11
        value_20 = local_t2p_l443_7cdff1acde_4
        value_21 = _Cell(value_20)
        value_22 = _Vector([value_21], 1)
        local_t2p_l447_55e12650b7_22 = _Cell(value_22)
        value_24 = local_t2p_l447_55e12650b7_22
        value_25 = value_24
        value_26 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_17, value_18, value_19, value_25, True)
        value_27 = value_26
        return value_27
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_87cd4c1d68 = False
def fn____npm_cache_packages_e149b34141797f1bdf_87cd4c1d68(state, local_t2p_l572_9c6a68fa26_0, local_t2p_l573_faea95a5e7_1, local_t2p_l574_0796ad2be3_2, local_t2p_l575_47f4bb310b_3, local_t2p_l576_40d0b7954d_4, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_87cd4c1d68"
    if not _by_value:
        local_t2p_l575_47f4bb310b_3 = local_t2p_l575_47f4bb310b_3._value if not local_t2p_l575_47f4bb310b_3._state else local_t2p_l575_47f4bb310b_3.get()
        local_t2p_l576_40d0b7954d_4 = local_t2p_l576_40d0b7954d_4._value if not local_t2p_l576_40d0b7954d_4._state else local_t2p_l576_40d0b7954d_4.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_87cd4c1d68, unit_0ff292b212bb, unit_978244ecfe9e, unit_a3f5c78ce292, unit_d79bc5f7d0bd, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_87cd4c1d68:
        from pcc_npm_zod.units.v4.core import json_schema_processors_4f9652e92f as unit_0ff292b212bb
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_87cd4c1d68 = True
    try:
        value_6 = state.global____npm_cache_packages_e149b34141797f1bdf_cefc3c3dba
        value_6 = value_6._value if not value_6._state else value_6.get()
        value_7 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_6, "narrowBoth", True)
        value_8 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_9 = local_t2p_l575_47f4bb310b_3
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l576_40d0b7954d_4
        value_12 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_11, "length", True)
        value_13 = _Cell(value_12)
        value_14 = _Vector([value_10, value_13], 2)
        local_t2p_l577_ad277bd12b_14 = _Cell(value_14)
        value_16 = local_t2p_l577_ad277bd12b_14
        value_17 = value_16
        value_18 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_7, value_8, value_17, "narrowBoth", True, True)
        return value_18
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_f29c8fe6f9 = False
def fn____npm_cache_packages_e149b34141797f1bdf_f29c8fe6f9(state, local_t2p_l838_d87e7a1018_0, local_t2p_l839_a396722b54_1, local_t2p_l840_306f836722_2, local_t2p_l841_64d3f155f0_3, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_f29c8fe6f9"
    if not _by_value:
        local_t2p_l838_d87e7a1018_0 = local_t2p_l838_d87e7a1018_0._value if not local_t2p_l838_d87e7a1018_0._state else local_t2p_l838_d87e7a1018_0.get()
        local_t2p_l839_a396722b54_1 = local_t2p_l839_a396722b54_1._value if not local_t2p_l839_a396722b54_1._state else local_t2p_l839_a396722b54_1.get()
        local_t2p_l841_64d3f155f0_3 = local_t2p_l841_64d3f155f0_3._value if not local_t2p_l841_64d3f155f0_3._state else local_t2p_l841_64d3f155f0_3.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_f29c8fe6f9, unit_51fda80c043a, unit_d7b99a5941fd
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_f29c8fe6f9:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_npm_zod.units.v4.core.json_schema_processors_4f9652e92f.functions import part_d as unit_d7b99a5941fd
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_f29c8fe6f9 = True
    try:
        value_5 = local_t2p_l841_64d3f155f0_3
        value_6 = _Cell(value_5)
        value_7 = local_t2p_l838_d87e7a1018_0
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l839_a396722b54_1
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l841_64d3f155f0_3
        value_12 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_11, 0.0, True)
        value_13 = local_t2p_l841_64d3f155f0_3
        value_14 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_13, 1.0, True)
        value_15 = local_t2p_l841_64d3f155f0_3
        value_16 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_15, 2.0, True)
        value_17 = local_t2p_l841_64d3f155f0_3
        value_18 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_17, 3.0, True)
        value_19 = unit_d7b99a5941fd.fn____npm_cache_packages_e149b34141797f1bdf_c98f66fa13(state, value_6, value_8, value_10, value_12, value_14, value_16, value_18, True)
        return value_19
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_786e4c2145 = False
def fn____npm_cache_packages_e149b34141797f1bdf_786e4c2145(state, local_t2p_l963_56f6105e34_0, local_t2p_l964_7a71a6f838_1, local_t2p_l965_1be1a4cd78_2, local_t2p_l966_8e3c83d514_3, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_786e4c2145"
    if not _by_value:
        local_t2p_l963_56f6105e34_0 = local_t2p_l963_56f6105e34_0._value if not local_t2p_l963_56f6105e34_0._state else local_t2p_l963_56f6105e34_0.get()
        local_t2p_l964_7a71a6f838_1 = local_t2p_l964_7a71a6f838_1._value if not local_t2p_l964_7a71a6f838_1._state else local_t2p_l964_7a71a6f838_1.get()
        local_t2p_l966_8e3c83d514_3 = local_t2p_l966_8e3c83d514_3._value if not local_t2p_l966_8e3c83d514_3._state else local_t2p_l966_8e3c83d514_3.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_786e4c2145, unit_51fda80c043a, unit_b4c1e60142c7
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_786e4c2145:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_npm_zod.units.v4.core.json_schema_processors_4f9652e92f.functions import part_b as unit_b4c1e60142c7
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_786e4c2145 = True
    try:
        value_5 = local_t2p_l966_8e3c83d514_3
        value_6 = _Cell(value_5)
        value_7 = local_t2p_l963_56f6105e34_0
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l964_7a71a6f838_1
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l966_8e3c83d514_3
        value_12 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_11, 0.0, True)
        value_13 = unit_b4c1e60142c7.fn____npm_cache_packages_e149b34141797f1bdf_2531e6a5de(state, value_6, value_8, value_10, value_12, True)
        return value_13
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_d7140c5813 = False
def fn____npm_cache_packages_e149b34141797f1bdf_d7140c5813(state, local_t2p_l1256_db7b8302ba_0, local_t2p_l1257_e4bec27cc2_1, local_t2p_l1258_ee2b8dadb8_2, local_t2p_l1259_a8d27df13c_3, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_d7140c5813"
    if not _by_value:
        local_t2p_l1256_db7b8302ba_0 = local_t2p_l1256_db7b8302ba_0._value if not local_t2p_l1256_db7b8302ba_0._state else local_t2p_l1256_db7b8302ba_0.get()
        local_t2p_l1257_e4bec27cc2_1 = local_t2p_l1257_e4bec27cc2_1._value if not local_t2p_l1257_e4bec27cc2_1._state else local_t2p_l1257_e4bec27cc2_1.get()
        local_t2p_l1259_a8d27df13c_3 = local_t2p_l1259_a8d27df13c_3._value if not local_t2p_l1259_a8d27df13c_3._state else local_t2p_l1259_a8d27df13c_3.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_d7140c5813, unit_51fda80c043a, unit_b4c1e60142c7
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_d7140c5813:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_npm_zod.units.v4.core.json_schema_processors_4f9652e92f.functions import part_b as unit_b4c1e60142c7
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_d7140c5813 = True
    try:
        value_5 = local_t2p_l1259_a8d27df13c_3
        value_6 = _Cell(value_5)
        value_7 = local_t2p_l1256_db7b8302ba_0
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l1257_e4bec27cc2_1
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l1259_a8d27df13c_3
        value_12 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_11, 0.0, True)
        value_13 = local_t2p_l1259_a8d27df13c_3
        value_14 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_13, 1.0, True)
        value_15 = local_t2p_l1259_a8d27df13c_3
        value_16 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_15, 2.0, True)
        value_17 = local_t2p_l1259_a8d27df13c_3
        value_18 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_17, 3.0, True)
        value_19 = unit_b4c1e60142c7.fn____npm_cache_packages_e149b34141797f1bdf_1ef186ea68(state, value_6, value_8, value_10, value_12, value_14, value_16, value_18, True)
        return value_19
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_fc752874d6 = False
def fn____npm_cache_packages_e149b34141797f1bdf_fc752874d6(state, local_t2p_l1388_4c3a0f93fa_0, local_t2p_l1389_9c7da1fcaa_1, local_t2p_l1390_68d6b882e2_2, local_t2p_l1391_81777cf70c_3, local_t2p_l1392_2607ed0ebc_4, local_t2p_l1393_f40d76a80a_5, local_t2p_l1394_5457be2611_6, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_fc752874d6"
    if not _by_value:
        local_t2p_l1388_4c3a0f93fa_0 = local_t2p_l1388_4c3a0f93fa_0._value if not local_t2p_l1388_4c3a0f93fa_0._state else local_t2p_l1388_4c3a0f93fa_0.get()
        local_t2p_l1389_9c7da1fcaa_1 = local_t2p_l1389_9c7da1fcaa_1._value if not local_t2p_l1389_9c7da1fcaa_1._state else local_t2p_l1389_9c7da1fcaa_1.get()
        local_t2p_l1390_68d6b882e2_2 = local_t2p_l1390_68d6b882e2_2._value if not local_t2p_l1390_68d6b882e2_2._state else local_t2p_l1390_68d6b882e2_2.get()
        local_t2p_l1391_81777cf70c_3 = local_t2p_l1391_81777cf70c_3._value if not local_t2p_l1391_81777cf70c_3._state else local_t2p_l1391_81777cf70c_3.get()
        local_t2p_l1392_2607ed0ebc_4 = local_t2p_l1392_2607ed0ebc_4._value if not local_t2p_l1392_2607ed0ebc_4._state else local_t2p_l1392_2607ed0ebc_4.get()
        local_t2p_l1394_5457be2611_6 = local_t2p_l1394_5457be2611_6._value if not local_t2p_l1394_5457be2611_6._state else local_t2p_l1394_5457be2611_6.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_fc752874d6, unit_51fda80c043a, unit_c1e6fe15c088
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_fc752874d6:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_npm_zod.units.v4.core.json_schema_processors_4f9652e92f.functions import part_1 as unit_c1e6fe15c088
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_fc752874d6 = True
    try:
        value_8 = local_t2p_l1388_4c3a0f93fa_0
        value_9 = local_t2p_l1389_9c7da1fcaa_1
        value_10 = local_t2p_l1390_68d6b882e2_2
        value_11 = local_t2p_l1394_5457be2611_6
        value_12 = _Cell(value_11)
        value_13 = local_t2p_l1391_81777cf70c_3
        value_14 = _Cell(value_13)
        value_15 = local_t2p_l1392_2607ed0ebc_4
        value_16 = _Cell(value_15)
        value_17 = local_t2p_l1394_5457be2611_6
        value_18 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_17, 0.0, True)
        value_19 = local_t2p_l1394_5457be2611_6
        value_20 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_19, 1.0, True)
        value_21 = unit_c1e6fe15c088.fn____npm_cache_packages_e149b34141797f1bdf_a121222456(state, value_8, value_9, value_10, value_12, value_14, value_16, value_18, value_20, True)
        return value_21
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_a504dd1756 = False
def fn____npm_cache_packages_e149b34141797f1bdf_a504dd1756(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_a504dd1756"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_a504dd1756, unit_0ff292b212bb
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_a504dd1756:
        from pcc_npm_zod.units.v4.core import json_schema_processors_4f9652e92f as unit_0ff292b212bb
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_a504dd1756 = True
    _leaf_result = None
    value_1 = state.global____npm_cache_packages_e149b34141797f1bdf_c7617a175f
    value_1 = value_1._value if not value_1._state else value_1.get()
    _leaf_result = value_1
    return _leaf_result

_linked_fn____npm_cache_packages_e149b34141797f1bdf_6e7a1375b2 = False
def fn____npm_cache_packages_e149b34141797f1bdf_6e7a1375b2(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_6e7a1375b2"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_6e7a1375b2, unit_0ff292b212bb
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_6e7a1375b2:
        from pcc_npm_zod.units.v4.core import json_schema_processors_4f9652e92f as unit_0ff292b212bb
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_6e7a1375b2 = True
    _leaf_result = None
    value_1 = state.global____npm_cache_packages_e149b34141797f1bdf_1654277d1d
    value_1 = value_1._value if not value_1._state else value_1.get()
    _leaf_result = value_1
    return _leaf_result

_linked_fn____npm_cache_packages_e149b34141797f1bdf_9f7c515141 = False
def fn____npm_cache_packages_e149b34141797f1bdf_9f7c515141(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_9f7c515141"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_9f7c515141, unit_0ff292b212bb
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_9f7c515141:
        from pcc_npm_zod.units.v4.core import json_schema_processors_4f9652e92f as unit_0ff292b212bb
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_9f7c515141 = True
    _leaf_result = None
    value_1 = state.global____npm_cache_packages_e149b34141797f1bdf_87356e88de
    value_1 = value_1._value if not value_1._state else value_1.get()
    _leaf_result = value_1
    return _leaf_result

_linked_fn____npm_cache_packages_e149b34141797f1bdf_6419e6dd6d = False
def fn____npm_cache_packages_e149b34141797f1bdf_6419e6dd6d(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_6419e6dd6d"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_6419e6dd6d, unit_0ff292b212bb
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_6419e6dd6d:
        from pcc_npm_zod.units.v4.core import json_schema_processors_4f9652e92f as unit_0ff292b212bb
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_6419e6dd6d = True
    _leaf_result = None
    value_1 = state.global____npm_cache_packages_e149b34141797f1bdf_5471bdb1b3
    value_1 = value_1._value if not value_1._state else value_1.get()
    _leaf_result = value_1
    return _leaf_result

_linked_fn____npm_cache_packages_e149b34141797f1bdf_4f7a9e82ca = False
def fn____npm_cache_packages_e149b34141797f1bdf_4f7a9e82ca(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_4f7a9e82ca"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_4f7a9e82ca, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_4f7a9e82ca:
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_4f7a9e82ca = True
    try:
        value_1 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "neverProcessor", False, True)
        return value_1
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_8e583303f6 = False
def fn____npm_cache_packages_e149b34141797f1bdf_8e583303f6(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_8e583303f6"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_8e583303f6, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_8e583303f6:
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_8e583303f6 = True
    try:
        value_1 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "nanProcessor", False, True)
        return value_1
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_2734b9ca5e = False
def fn____npm_cache_packages_e149b34141797f1bdf_2734b9ca5e(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_2734b9ca5e"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_2734b9ca5e, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_2734b9ca5e:
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_2734b9ca5e = True
    try:
        value_1 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "fileProcessor", False, True)
        return value_1
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_d95c538a4a = False
def fn____npm_cache_packages_e149b34141797f1bdf_d95c538a4a(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_d95c538a4a"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_d95c538a4a, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_d95c538a4a:
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_d95c538a4a = True
    try:
        value_1 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "tupleProcessor", False, True)
        return value_1
        return None
    except _Return as returned:
        return returned.value
