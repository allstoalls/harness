# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_npm_zod._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _leave, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_npm_zod import _values as _storage
_linked_fn____npm_cache_packages_e149b34141797f1bdf_2e05fa98e0 = False
def fn____npm_cache_packages_e149b34141797f1bdf_2e05fa98e0(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_2e05fa98e0"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_2e05fa98e0, unit_00eb3e0eb282, unit_27fa1200fdb8, unit_3fe9f79533a7, unit_9afd73769868, unit_c6a971e3d376
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_2e05fa98e0:
        from pcc_npm_zod.units.v4.classic import schemas_9c70400467 as unit_00eb3e0eb282
        from pcc_npm_zod.units.v4.core import util_ddfb7f8cc2 as unit_27fa1200fdb8
        from pcc_npm_zod.units.v4.classic import iso_464b8f7965 as unit_3fe9f79533a7
        from pcc_npm_zod.units.v4.classic import checks_5618dc4382 as unit_9afd73769868
        from pcc_npm_zod.units.v4.core import registries_6ce8e88ea1 as unit_c6a971e3d376
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_2e05fa98e0 = True
    try:
        value_1 = state.global____npm_cache_packages_e149b34141797f1bdf_43669fa668
        value_1 = value_1._value if not value_1._state else value_1.get()
        value_2 = _Cell(value_1)
        value_3 = state.global____npm_cache_packages_e149b34141797f1bdf_c2a4b062bd
        value_3 = value_3._value if not value_3._state else value_3.get()
        value_4 = _Cell(value_3)
        value_5 = state.global____npm_cache_packages_e149b34141797f1bdf_39709d3d23
        value_5 = value_5._value if not value_5._state else value_5.get()
        value_6 = _Cell(value_5)
        value_7 = state.global____npm_cache_packages_e149b34141797f1bdf_77a01348fb
        value_7 = value_7._value if not value_7._state else value_7.get()
        value_8 = _Cell(value_7)
        value_9 = state.global____npm_cache_packages_e149b34141797f1bdf_e2436104be
        value_9 = value_9._value if not value_9._state else value_9.get()
        value_10 = _Cell(value_9)
        value_11 = _Vector([value_2, value_4, value_6, value_8, value_10], 5)
        local_t2p_l1162_e6a8369cc0_11 = _Cell(value_11)
        value_13 = local_t2p_l1162_e6a8369cc0_11
        return value_13
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_65a2f23eb0 = False
def fn____npm_cache_packages_e149b34141797f1bdf_65a2f23eb0(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_65a2f23eb0"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_65a2f23eb0, unit_521a1f47167b, unit_5f1acd6a945c
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_65a2f23eb0:
        from pcc_npm_zod.units.v4.classic.from_json_schema_3cc29ff9e8.functions import part_b as unit_521a1f47167b
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_65a2f23eb0 = True
    try:
        def value_1():
            def invoke():
                return unit_521a1f47167b.fn____npm_cache_packages_e149b34141797f1bdf_44b9bc012e(state)
            def clone():
                return value_1()
            return _Function(unit_521a1f47167b.fn____npm_cache_packages_e149b34141797f1bdf_44b9bc012e, invoke, clone, state._function_code(unit_521a1f47167b.fn____npm_cache_packages_e149b34141797f1bdf_44b9bc012e), (state, ))
        value_2 = value_1()
        value_3 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleImportB_f4146a38f0(state, "globalRegistry", "../core/registries.js", value_2, True)
        value_4 = _Cell(value_3)
        def value_5():
            def invoke():
                return fn____npm_cache_packages_e149b34141797f1bdf_85cba96d8a(state)
            def clone():
                return value_5()
            return _Function(fn____npm_cache_packages_e149b34141797f1bdf_85cba96d8a, invoke, clone, state._function_code(fn____npm_cache_packages_e149b34141797f1bdf_85cba96d8a), (state, ))
        value_6 = value_5()
        value_7 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleImportB_f4146a38f0(state, "assignProp", "../core/util.js", value_6, True)
        value_8 = _Cell(value_7)
        def value_9():
            def invoke():
                return fn____npm_cache_packages_e149b34141797f1bdf_85cba96d8a(state)
            def clone():
                return value_9()
            return _Function(fn____npm_cache_packages_e149b34141797f1bdf_85cba96d8a, invoke, clone, state._function_code(fn____npm_cache_packages_e149b34141797f1bdf_85cba96d8a), (state, ))
        value_10 = value_9()
        value_11 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleImportB_f4146a38f0(state, "isPlainObject", "../core/util.js", value_10, True)
        value_12 = _Cell(value_11)
        value_13 = _Vector([value_4, value_8, value_12], 3)
        local_t2p_l1164_4b9bf41520_13 = _Cell(value_13)
        value_15 = local_t2p_l1164_4b9bf41520_13
        return value_15
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_85cba96d8a = False
def fn____npm_cache_packages_e149b34141797f1bdf_85cba96d8a(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_85cba96d8a"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_85cba96d8a, unit_27fa1200fdb8
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_85cba96d8a:
        from pcc_npm_zod.units.v4.core import util_ddfb7f8cc2 as unit_27fa1200fdb8
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_85cba96d8a = True
    _leaf_result = None
    value_1 = state.global____npm_cache_packages_e149b34141797f1bdf_c2a4b062bd
    value_1 = value_1._value if not value_1._state else value_1.get()
    _leaf_result = value_1
    return _leaf_result

_linked_fn____npm_cache_packages_e149b34141797f1bdf_b88f8c66ab = False
def fn____npm_cache_packages_e149b34141797f1bdf_b88f8c66ab(state, local_t2p_l1362_19ec6714a5_0, local_t2p_l1363_a1cdd80621_1, local_t2p_l1364_02d590daf2_2, local_t2p_l1365_b7974e2deb_3, local_t2p_l1366_2ccc6e7158_4, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_b88f8c66ab"
    if not _by_value:
        local_t2p_l1362_19ec6714a5_0 = local_t2p_l1362_19ec6714a5_0._value if not local_t2p_l1362_19ec6714a5_0._state else local_t2p_l1362_19ec6714a5_0.get()
        local_t2p_l1363_a1cdd80621_1 = local_t2p_l1363_a1cdd80621_1._value if not local_t2p_l1363_a1cdd80621_1._state else local_t2p_l1363_a1cdd80621_1.get()
        local_t2p_l1364_02d590daf2_2 = local_t2p_l1364_02d590daf2_2._value if not local_t2p_l1364_02d590daf2_2._state else local_t2p_l1364_02d590daf2_2.get()
        local_t2p_l1366_2ccc6e7158_4 = local_t2p_l1366_2ccc6e7158_4._value if not local_t2p_l1366_2ccc6e7158_4._state else local_t2p_l1366_2ccc6e7158_4.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_b88f8c66ab, unit_51fda80c043a, unit_a30dd35574e2
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_b88f8c66ab:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_npm_zod.units.v4.classic.from_json_schema_3cc29ff9e8.functions import part_e as unit_a30dd35574e2
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_b88f8c66ab = True
    try:
        value_6 = local_t2p_l1362_19ec6714a5_0
        value_7 = local_t2p_l1366_2ccc6e7158_4
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l1363_a1cdd80621_1
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l1364_02d590daf2_2
        value_12 = _Cell(value_11)
        value_13 = local_t2p_l1366_2ccc6e7158_4
        value_14 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_13, 0.0, True)
        value_15 = unit_a30dd35574e2.fn____npm_cache_packages_e149b34141797f1bdf_0a4f920dba(state, value_6, value_8, value_10, value_12, value_14, True)
        return value_15
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_43b6df44c3 = False
def fn____npm_cache_packages_e149b34141797f1bdf_43b6df44c3(state, local_t2p_l1464_3128207296_0, local_t2p_l1465_f4a0fcda21_1, local_t2p_l1466_d158c475a8_2, local_t2p_l1467_43e691ddd3_3, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_43b6df44c3"
    if not _by_value:
        local_t2p_l1464_3128207296_0 = local_t2p_l1464_3128207296_0._value if not local_t2p_l1464_3128207296_0._state else local_t2p_l1464_3128207296_0.get()
        local_t2p_l1465_f4a0fcda21_1 = local_t2p_l1465_f4a0fcda21_1._value if not local_t2p_l1465_f4a0fcda21_1._state else local_t2p_l1465_f4a0fcda21_1.get()
        local_t2p_l1467_43e691ddd3_3 = local_t2p_l1467_43e691ddd3_3._value if not local_t2p_l1467_43e691ddd3_3._state else local_t2p_l1467_43e691ddd3_3.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_43b6df44c3, unit_51fda80c043a, unit_84a57eab5fce
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_43b6df44c3:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_npm_zod.units.v4.classic.from_json_schema_3cc29ff9e8.functions import part_d as unit_84a57eab5fce
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_43b6df44c3 = True
    try:
        value_5 = local_t2p_l1465_f4a0fcda21_1
        value_6 = _Cell(value_5)
        value_7 = local_t2p_l1467_43e691ddd3_3
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l1464_3128207296_0
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l1467_43e691ddd3_3
        value_12 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_11, 0.0, True)
        value_13 = local_t2p_l1467_43e691ddd3_3
        value_14 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_13, 1.0, True)
        value_15 = unit_84a57eab5fce.fn____npm_cache_packages_e149b34141797f1bdf_229793fbf5(state, value_6, value_8, value_10, value_12, value_14, True)
        return value_15
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_90cdadaa15 = False
def fn____npm_cache_packages_e149b34141797f1bdf_90cdadaa15(state, local_t2p_l1491_dd7adf9f24_0, local_t2p_l1492_348720cefc_1, local_t2p_l1493_3e03d262cd_2, local_t2p_l1494_94e871ed7a_3, local_t2p_l1495_4f1b626b35_4, local_t2p_l1496_8947c97303_5, local_t2p_l1497_9cb091352b_6, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_90cdadaa15"
    if not _by_value:
        local_t2p_l1491_dd7adf9f24_0 = local_t2p_l1491_dd7adf9f24_0._value if not local_t2p_l1491_dd7adf9f24_0._state else local_t2p_l1491_dd7adf9f24_0.get()
        local_t2p_l1492_348720cefc_1 = local_t2p_l1492_348720cefc_1._value if not local_t2p_l1492_348720cefc_1._state else local_t2p_l1492_348720cefc_1.get()
        local_t2p_l1493_3e03d262cd_2 = local_t2p_l1493_3e03d262cd_2._value if not local_t2p_l1493_3e03d262cd_2._state else local_t2p_l1493_3e03d262cd_2.get()
        local_t2p_l1497_9cb091352b_6 = local_t2p_l1497_9cb091352b_6._value if not local_t2p_l1497_9cb091352b_6._state else local_t2p_l1497_9cb091352b_6.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_90cdadaa15, unit_168f5efb5441, unit_232313f05355, unit_27fa1200fdb8, unit_3d0c4d3b503e, unit_4d89f1d7a209, unit_51fda80c043a, unit_5f1acd6a945c, unit_7b3fe7ddb961, unit_978244ecfe9e, unit_9cf40e83cb9a, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_c5fed1039dd5, unit_d79bc5f7d0bd, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_90cdadaa15:
        from pcc_npm_zod.units.v4.classic.from_json_schema_3cc29ff9e8.functions import part_4 as unit_168f5efb5441
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_npm_zod.units.v4.core import util_ddfb7f8cc2 as unit_27fa1200fdb8
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_90cdadaa15 = True
    try:
        value_8 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "unrecognized", False, True)
        local_t2p_l1498_b2674d39a4_8 = value_8
        value_10 = state.global____npm_cache_packages_e149b34141797f1bdf_c2a4b062bd
        value_10 = value_10._value if not value_10._state else value_10.get()
        value_11 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleReadImp_0de124bd2a(state, value_10, "isPlainObject", "isPlainObject", True)
        value_12 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_13 = local_t2p_l1497_9cb091352b_6
        value_14 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_13, "value", True)
        value_15 = _Cell(value_14)
        value_16 = _Vector([value_15], 1)
        local_t2p_l1499_42784488eb_16 = _Cell(value_16)
        value_18 = local_t2p_l1499_42784488eb_16
        value_19 = value_18
        value_20 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_11, value_12, value_19, "isPlainObject", True, True)
        value_21 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_20, True)
        value_22 = not (value_21)
        value_23 = value_22
        value_24 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_23,))
        value_25 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_24, True)
        if value_25:
            value_26 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
            raise _Return(value_26)
        else:
            pass
        value_27 = local_t2p_l1498_b2674d39a4_8
        value_28 = _Vector([], 0)
        local_t2p_l1500_256fbf4309_28 = _Cell(value_28)
        value_30 = local_t2p_l1500_256fbf4309_28
        value_31 = value_30
        value_32 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArrayNew_64670____2ea65cc3ef(state, value_31, True)
        value_33 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_27, value_32, True)
        value_34 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "Object", True, True)
        local_t2p_l1501_29f929da22_34 = value_34
        value_36 = local_t2p_l1501_29f929da22_34
        value_37 = "keys"
        value_38 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_37,))
        value_39 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_36, value_38, True)
        local_t2p_l1502_4282b984c5_39 = value_39
        value_41 = local_t2p_l1501_29f929da22_34
        value_42 = local_t2p_l1502_4282b984c5_39
        value_43 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_41, value_42, True)
        local_t2p_l1503_c15165fe78_43 = value_43
        value_45 = local_t2p_l1503_c15165fe78_43
        value_46 = local_t2p_l1501_29f929da22_34
        value_47 = local_t2p_l1502_4282b984c5_39
        value_48 = local_t2p_l1497_9cb091352b_6
        value_49 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_48, "value", True)
        value_50 = _Cell(value_49)
        value_51 = _Vector([value_50], 1)
        local_t2p_l1504_5bcf5dec1c_51 = _Cell(value_51)
        value_53 = local_t2p_l1504_5bcf5dec1c_51
        value_54 = value_53
        value_55 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_45, value_46, value_47, value_54, True)
        value_56 = value_55
        value_57 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsForOfStart_284206____aeeee07127(state, value_56, True)
        local_t2p_l1505_d5ef840ef8_57 = value_57
        value_59 = local_t2p_l1505_d5ef840ef8_57
        value_60 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsForOfNext_287520____888bf17603(state, value_59, 0.0, True)
        local_t2p_l1506_64be332e84_60 = value_60
        value_62 = None
        try:
            try:
                while True:
                    value_64 = local_t2p_l1506_64be332e84_60
                    value_65 = value_64 >= 0.0
                    value_66 = value_65
                    if not value_66:
                        break
                    try:
                        def value_67():
                            nonlocal local_t2p_l1491_dd7adf9f24_0, local_t2p_l1492_348720cefc_1, local_t2p_l1493_3e03d262cd_2, local_t2p_l1497_9cb091352b_6, local_t2p_l1506_64be332e84_60
                            value_68 = local_t2p_l1505_d5ef840ef8_57
                            value_69 = local_t2p_l1506_64be332e84_60
                            value_70 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsForOfAt_289047____56f5fc81da(state, value_68, value_69, True)
                            value_71 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsToStringChecked_134157__1e1f6b0e9d(state, value_70, True)
                            local_t2p_l1507_9728d5a870_71 = value_71
                            value_73 = local_t2p_l1491_dd7adf9f24_0
                            value_74 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_73, True)
                            local_t2p_l1508_b6b480bde9_74 = value_74
                            value_76 = local_t2p_l1508_b6b480bde9_74
                            value_77 = "includes"
                            value_78 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_77,))
                            value_79 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_76, value_78, True)
                            local_t2p_l1509_b53483743d_79 = value_79
                            value_81 = local_t2p_l1508_b6b480bde9_74
                            value_82 = local_t2p_l1509_b53483743d_79
                            value_83 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_81, value_82, True)
                            local_t2p_l1510_6138a3bfe8_83 = value_83
                            value_85 = local_t2p_l1510_6138a3bfe8_83
                            value_86 = local_t2p_l1508_b6b480bde9_74
                            value_87 = local_t2p_l1509_b53483743d_79
                            value_88 = local_t2p_l1507_9728d5a870_71
                            value_89 = value_88
                            value_90 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_89,))
                            value_91 = _Cell(value_90)
                            value_92 = _Vector([value_91], 1)
                            local_t2p_l1511_ccf4a2c3c8_92 = _Cell(value_92)
                            value_94 = local_t2p_l1511_ccf4a2c3c8_92
                            value_95 = value_94
                            value_96 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_85, value_86, value_87, value_95, True)
                            value_97 = value_96
                            value_98 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_97, True)
                            if value_98:
                                raise _Continue()
                            else:
                                pass
                            value_99 = local_t2p_l1492_348720cefc_1
                            value_100 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_99, True)
                            local_t2p_l1512_9bdb08a4b7_100 = value_100
                            value_102 = local_t2p_l1512_9bdb08a4b7_100
                            value_103 = "some"
                            value_104 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_103,))
                            value_105 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_102, value_104, True)
                            local_t2p_l1513_dfad8940a9_105 = value_105
                            value_107 = local_t2p_l1512_9bdb08a4b7_100
                            value_108 = local_t2p_l1513_dfad8940a9_105
                            value_109 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_107, value_108, True)
                            local_t2p_l1514_fb6db232c5_109 = value_109
                            value_111 = local_t2p_l1514_fb6db232c5_109
                            value_112 = local_t2p_l1512_9bdb08a4b7_100
                            value_113 = local_t2p_l1513_dfad8940a9_105
                            value_114 = local_t2p_l1507_9728d5a870_71
                            value_115 = _Cell(value_114)
                            def value_116(capture0):
                                def invoke(argument1, argument2, argument3, argument4):
                                    return unit_168f5efb5441.fn____npm_cache_packages_e149b34141797f1bdf_74add46268(state, capture0, _Cell(argument1), _Cell(argument2), _Cell(argument3), _Cell(argument4))
                                def clone():
                                    value_117 = capture0._value if not capture0._state else capture0.get()
                                    value_118 = _Cell(value_117)
                                    return value_116(value_118)
                                return _Function(unit_168f5efb5441.fn____npm_cache_packages_e149b34141797f1bdf_74add46268, invoke, clone, state._function_code(unit_168f5efb5441.fn____npm_cache_packages_e149b34141797f1bdf_74add46268), (state, capture0,))
                            value_119 = value_116(value_115)
                            value_120 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, "", 1.0, "(regex) => regex.test(key)", False, True, value_119, True)
                            value_121 = _Cell(value_120)
                            value_122 = _Vector([value_121], 1)
                            local_t2p_l1515_03dadc0f6a_122 = _Cell(value_122)
                            value_124 = local_t2p_l1515_03dadc0f6a_122
                            value_125 = value_124
                            value_126 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_111, value_112, value_113, value_125, True)
                            value_127 = value_126
                            value_128 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_127, True)
                            if value_128:
                                raise _Continue()
                            else:
                                pass
                            value_129 = local_t2p_l1498_b2674d39a4_8
                            value_130 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_129, True)
                            local_t2p_l1516_06f61a9aa2_130 = value_130
                            value_132 = local_t2p_l1516_06f61a9aa2_130
                            value_133 = "push"
                            value_134 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_133,))
                            value_135 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_132, value_134, True)
                            local_t2p_l1517_e1e7112b94_135 = value_135
                            value_137 = local_t2p_l1516_06f61a9aa2_130
                            value_138 = local_t2p_l1517_e1e7112b94_135
                            value_139 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_137, value_138, True)
                            local_t2p_l1518_a18278d261_139 = value_139
                            value_141 = local_t2p_l1518_a18278d261_139
                            value_142 = local_t2p_l1516_06f61a9aa2_130
                            value_143 = local_t2p_l1517_e1e7112b94_135
                            value_144 = local_t2p_l1507_9728d5a870_71
                            value_145 = value_144
                            value_146 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_145,))
                            value_147 = _Cell(value_146)
                            value_148 = _Vector([value_147], 1)
                            local_t2p_l1519_3a6d5b8c39_148 = _Cell(value_148)
                            value_150 = local_t2p_l1519_3a6d5b8c39_148
                            value_151 = value_150
                            value_152 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_141, value_142, value_143, value_151, True)
                            value_153 = value_152
                        value_67()
                    except _Continue:
                        pass
                    except _Break:
                        break
                    try:
                        def value_154():
                            nonlocal local_t2p_l1491_dd7adf9f24_0, local_t2p_l1492_348720cefc_1, local_t2p_l1493_3e03d262cd_2, local_t2p_l1497_9cb091352b_6, local_t2p_l1506_64be332e84_60
                            value_155 = local_t2p_l1505_d5ef840ef8_57
                            value_156 = local_t2p_l1506_64be332e84_60
                            value_157 = value_156 + 1.0
                            value_158 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsForOfNext_287520____888bf17603(state, value_155, value_157, True)
                            local_t2p_l1506_64be332e84_60 = value_158
                        value_154()
                    except _Continue:
                        continue
                    except _Break:
                        break
            except _Thrown as value_63:
                if value_63.type_key == "_exception_e18b50ad06c684":
                    local_t2p_l1520_c39725d8eb_158 = _Cell(value_63.value)
                    value_160 = None
                    try:
                        try:
                            def value_162():
                                nonlocal local_t2p_l1491_dd7adf9f24_0, local_t2p_l1492_348720cefc_1, local_t2p_l1493_3e03d262cd_2, local_t2p_l1497_9cb091352b_6, local_t2p_l1506_64be332e84_60
                                value_163 = local_t2p_l1505_d5ef840ef8_57
                                value_164 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsForOfClose_286668____964b5bc6b7(state, value_163, True)
                            value_162()
                        except _Thrown as value_161:
                            if value_161.type_key == "_exception_e18b50ad06c684":
                                local_t2p_l1521_01997123cb_164 = _Cell(value_161.value)
                            else:
                                raise
                    except BaseException as value_161:
                        value_160 = value_161
                    if not isinstance(value_160, (_Exit, _Abort)):
                        try:
                            with _Unwinding(state, value_160):
                                pass
                        except BaseException as value_161:
                            value_160 = value_161
                    if value_160 is not None:
                        raise value_160
                    value_166 = local_t2p_l1520_c39725d8eb_158._value if not local_t2p_l1520_c39725d8eb_158._state else local_t2p_l1520_c39725d8eb_158.get()
                    raise _Thrown("_exception_e18b50ad06c684", value_166, True)
                else:
                    raise
        except BaseException as value_63:
            value_62 = value_63
        if not isinstance(value_62, (_Exit, _Abort)):
            try:
                with _Unwinding(state, value_62):
                    value_167 = local_t2p_l1505_d5ef840ef8_57
                    value_168 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsForOfClose_286668____964b5bc6b7(state, value_167, True)
            except BaseException as value_63:
                value_62 = value_63
        if value_62 is not None:
            raise value_62
        value_169 = local_t2p_l1498_b2674d39a4_8
        value_170 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_169, True)
        value_171 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_170, "length", True)
        value_172 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_171, True)
        if value_172:
            value_173 = local_t2p_l1497_9cb091352b_6
            value_174 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_173, "issues", True)
            local_t2p_l1522_212f692a1a_174 = value_174
            value_176 = local_t2p_l1522_212f692a1a_174
            value_177 = "push"
            value_178 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_177,))
            value_179 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_176, value_178, True)
            local_t2p_l1523_60ece38d42_179 = value_179
            value_181 = local_t2p_l1522_212f692a1a_174
            value_182 = local_t2p_l1523_60ece38d42_179
            value_183 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_181, value_182, True)
            local_t2p_l1524_0d5aecad37_183 = value_183
            value_185 = local_t2p_l1524_0d5aecad37_183
            value_186 = local_t2p_l1522_212f692a1a_174
            value_187 = local_t2p_l1523_60ece38d42_179
            value_188 = unit_232313f05355.fn_t2p_rt_core_ts_jsObjectNew_21134____b62172c965(state)
            local_t2p_l1525_6ce5f32d6a_188 = value_188
            value_190 = local_t2p_l1525_6ce5f32d6a_188
            value_191 = "unrecognized_keys"
            value_192 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_191,))
            value_193 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_190, "code", value_192, True)
            value_194 = local_t2p_l1525_6ce5f32d6a_188
            value_195 = local_t2p_l1498_b2674d39a4_8
            value_196 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_195, True)
            value_197 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_194, "keys", value_196, True)
            value_198 = local_t2p_l1525_6ce5f32d6a_188
            value_199 = local_t2p_l1497_9cb091352b_6
            value_200 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_199, "value", True)
            value_201 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_198, "input", value_200, True)
            value_202 = local_t2p_l1525_6ce5f32d6a_188
            value_203 = local_t2p_l1493_3e03d262cd_2
            value_204 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_203, True)
            value_205 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_202, "inst", value_204, True)
            value_206 = local_t2p_l1525_6ce5f32d6a_188
            value_207 = value_206
            value_208 = _Cell(value_207)
            value_209 = _Vector([value_208], 1)
            local_t2p_l1526_ae5860fdbb_209 = _Cell(value_209)
            value_211 = local_t2p_l1526_ae5860fdbb_209
            value_212 = value_211
            value_213 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_185, value_186, value_187, value_212, True)
            value_214 = value_213
        else:
            pass
        value_215 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        raise _Return(value_215)
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_2aba67fb1d = False
def fn____npm_cache_packages_e149b34141797f1bdf_2aba67fb1d(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_2aba67fb1d"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_2aba67fb1d, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_2aba67fb1d:
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_2aba67fb1d = True
    try:
        value_1 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "RECOGNIZED_KEYS", False, True)
        return value_1
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_c00a7b3f5a = False
def fn____npm_cache_packages_e149b34141797f1bdf_c00a7b3f5a(state) -> None:
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_c00a7b3f5a"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_c00a7b3f5a, unit_e027055a89dc
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_c00a7b3f5a:
        from pcc_npm_zod.units.v4.classic.from_json_schema_3cc29ff9e8.functions import part_1 as unit_e027055a89dc
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_c00a7b3f5a = True
    try:
        value_1 = unit_e027055a89dc.fn____npm_cache_packages_e149b34141797f1bdf_c8d3362603(state)
        return value_1
        return None
    except _Return as returned:
        return returned.value
