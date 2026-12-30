# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_npm_zod._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _leave, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_npm_zod import _values as _storage
_linked_fn____npm_cache_packages_e149b34141797f1bdf_86fb929a04 = False
def fn____npm_cache_packages_e149b34141797f1bdf_86fb929a04(state, local_t2p_l444_0c7325cf67_0, local_t2p_l445_8af2c7bced_1, local_t2p_l446_a340583acc_2, local_t2p_l447_55e12650b7_3, local_t2p_l448_5962b1b3fa_4, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_86fb929a04"
    if not _by_value:
        local_t2p_l447_55e12650b7_3 = local_t2p_l447_55e12650b7_3._value if not local_t2p_l447_55e12650b7_3._state else local_t2p_l447_55e12650b7_3.get()
        local_t2p_l448_5962b1b3fa_4 = local_t2p_l448_5962b1b3fa_4._value if not local_t2p_l448_5962b1b3fa_4._state else local_t2p_l448_5962b1b3fa_4.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_86fb929a04, unit_232313f05355, unit_27fa1200fdb8, unit_51fda80c043a, unit_5f1acd6a945c, unit_73e301235121, unit_7b3fe7ddb961, unit_ac2a4879f67a, unit_d79bc5f7d0bd
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_86fb929a04:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_npm_zod.units.v4.core import util_ddfb7f8cc2 as unit_27fa1200fdb8
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_86fb929a04 = True
    try:
        value_6 = local_t2p_l447_55e12650b7_3
        value_7 = unit_232313f05355.fn_t2p_rt_core_ts_jsObjectNew_21134____b62172c965(state)
        local_t2p_l449_a4336b834a_7 = value_7
        value_9 = local_t2p_l449_a4336b834a_7
        value_10 = "boolean"
        value_11 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_10,))
        value_12 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_9, "type", value_11, True)
        value_13 = local_t2p_l449_a4336b834a_7
        value_14 = True
        value_15 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_14,))
        value_16 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_13, "coerce", value_15, True)
        value_17 = local_t2p_l449_a4336b834a_7
        value_18 = state.global____npm_cache_packages_e149b34141797f1bdf_c2a4b062bd
        value_18 = value_18._value if not value_18._state else value_18.get()
        value_19 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleGetName_7e1a8f3bbb(state, value_18, True)
        local_t2p_l450_ac16e4845a_19 = value_19
        value_21 = local_t2p_l450_ac16e4845a_19
        value_22 = "normalizeParams"
        value_23 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_22,))
        value_24 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_21, value_23, True)
        local_t2p_l451_be64301109_24 = value_24
        value_26 = local_t2p_l450_ac16e4845a_19
        value_27 = local_t2p_l451_be64301109_24
        value_28 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_26, value_27, True)
        local_t2p_l452_bb5b1c697e_28 = value_28
        value_30 = local_t2p_l452_bb5b1c697e_28
        value_31 = local_t2p_l450_ac16e4845a_19
        value_32 = local_t2p_l451_be64301109_24
        value_33 = local_t2p_l448_5962b1b3fa_4
        value_34 = _Cell(value_33)
        value_35 = _Vector([value_34], 1)
        local_t2p_l453_89415d9cf4_35 = _Cell(value_35)
        value_37 = local_t2p_l453_89415d9cf4_35
        value_38 = value_37
        value_39 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_30, value_31, value_32, value_38, True)
        value_40 = value_39
        value_41 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsCopyDataProperties_3963_61de14c367(state, value_17, value_40, True)
        value_42 = local_t2p_l449_a4336b834a_7
        value_43 = value_42
        value_44 = _Cell(value_43)
        value_45 = _Vector([value_44], 1)
        local_t2p_l454_5c168e2a85_45 = _Cell(value_45)
        value_47 = local_t2p_l454_5c168e2a85_45
        value_48 = value_47
        value_49 = unit_73e301235121.fn_t2p_rt_core_ts_jsConstruct_93262____3fd04064d5(state, value_6, value_48, True)
        return value_49
        value_50 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_50
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_7ab8ac6c35 = False
def fn____npm_cache_packages_e149b34141797f1bdf_7ab8ac6c35(state, local_t2p_l1309_270e541cf8_0, local_t2p_l1310_3613d8cd44_1, local_t2p_l1311_97e8d11cca_2, local_t2p_l1312_27ee713011_3, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_7ab8ac6c35"
    if not _by_value:
        local_t2p_l1309_270e541cf8_0 = local_t2p_l1309_270e541cf8_0._value if not local_t2p_l1309_270e541cf8_0._state else local_t2p_l1309_270e541cf8_0.get()
        local_t2p_l1310_3613d8cd44_1 = local_t2p_l1310_3613d8cd44_1._value if not local_t2p_l1310_3613d8cd44_1._state else local_t2p_l1310_3613d8cd44_1.get()
        local_t2p_l1312_27ee713011_3 = local_t2p_l1312_27ee713011_3._value if not local_t2p_l1312_27ee713011_3._state else local_t2p_l1312_27ee713011_3.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_7ab8ac6c35, unit_51fda80c043a, unit_c5833279ab71
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_7ab8ac6c35:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_npm_zod.units.v4.core.api_34f12ea972.functions import part_2 as unit_c5833279ab71
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_7ab8ac6c35 = True
    try:
        value_5 = local_t2p_l1310_3613d8cd44_1
        value_6 = _Cell(value_5)
        value_7 = local_t2p_l1312_27ee713011_3
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l1309_270e541cf8_0
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l1312_27ee713011_3
        value_12 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_11, 0.0, True)
        value_13 = local_t2p_l1312_27ee713011_3
        value_14 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_13, 1.0, True)
        value_15 = unit_c5833279ab71.fn____npm_cache_packages_e149b34141797f1bdf_b79a9e420c(state, value_6, value_8, value_10, value_12, value_14, True)
        return value_15
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_988793f27c = False
def fn____npm_cache_packages_e149b34141797f1bdf_988793f27c(state, local_t2p_l1400_13202c67ed_0, local_t2p_l1401_297f19986d_1, local_t2p_l1402_bacab908d2_2, local_t2p_l1403_a9d081a42f_3, local_t2p_l1404_188807efad_4, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_988793f27c"
    if not _by_value:
        local_t2p_l1400_13202c67ed_0 = local_t2p_l1400_13202c67ed_0._value if not local_t2p_l1400_13202c67ed_0._state else local_t2p_l1400_13202c67ed_0.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_988793f27c, unit_27fa1200fdb8, unit_51fda80c043a, unit_5f1acd6a945c, unit_7b3fe7ddb961, unit_978244ecfe9e, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_c5fed1039dd5, unit_d79bc5f7d0bd, unit_eb829ee37b31
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_988793f27c:
        from pcc_npm_zod.units.v4.core import util_ddfb7f8cc2 as unit_27fa1200fdb8
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_988793f27c = True
    try:
        value_6 = local_t2p_l1400_13202c67ed_0
        value_7 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsTypeof_133334____fcc7812e26(state, value_6, True)
        value_8 = value_7
        value_9 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_8,))
        value_10 = "function"
        value_11 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_10,))
        value_12 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_9, value_11, True)
        value_13 = value_12
        value_14 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_13,))
        value_15 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_14, True)
        if value_15:
            value_17 = local_t2p_l1400_13202c67ed_0
            value_18 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
            value_19 = _Vector([], 0)
            local_t2p_l1405_b7bec9590d_19 = _Cell(value_19)
            value_21 = local_t2p_l1405_b7bec9590d_19
            value_22 = value_21
            value_23 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_17, value_18, value_22, "defaultValue", True, True)
            value_16 = value_23
        else:
            value_24 = state.global____npm_cache_packages_e149b34141797f1bdf_c2a4b062bd
            value_24 = value_24._value if not value_24._state else value_24.get()
            value_25 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleGetName_7e1a8f3bbb(state, value_24, True)
            local_t2p_l1406_76b3f97177_25 = value_25
            value_27 = local_t2p_l1406_76b3f97177_25
            value_28 = "shallowClone"
            value_29 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_28,))
            value_30 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_27, value_29, True)
            local_t2p_l1407_8ae3dcc2cb_30 = value_30
            value_32 = local_t2p_l1406_76b3f97177_25
            value_33 = local_t2p_l1407_8ae3dcc2cb_30
            value_34 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_32, value_33, True)
            local_t2p_l1408_9f7670c680_34 = value_34
            value_36 = local_t2p_l1408_9f7670c680_34
            value_37 = local_t2p_l1406_76b3f97177_25
            value_38 = local_t2p_l1407_8ae3dcc2cb_30
            value_39 = local_t2p_l1400_13202c67ed_0
            value_40 = _Cell(value_39)
            value_41 = _Vector([value_40], 1)
            local_t2p_l1409_8ad94046d1_41 = _Cell(value_41)
            value_43 = local_t2p_l1409_8ad94046d1_41
            value_44 = value_43
            value_45 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_36, value_37, value_38, value_44, True)
            value_46 = value_45
            value_16 = value_46
        return value_16
        value_47 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_47
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_1ac1db9813 = False
def fn____npm_cache_packages_e149b34141797f1bdf_1ac1db9813(state, local_t2p_l1499_42784488eb_0, local_t2p_l1500_256fbf4309_1, local_t2p_l1501_29f929da22_2, local_t2p_l1502_4282b984c5_3, local_t2p_l1503_c15165fe78_4, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_1ac1db9813"
    if not _by_value:
        local_t2p_l1499_42784488eb_0 = local_t2p_l1499_42784488eb_0._value if not local_t2p_l1499_42784488eb_0._state else local_t2p_l1499_42784488eb_0.get()
        local_t2p_l1500_256fbf4309_1 = local_t2p_l1500_256fbf4309_1._value if not local_t2p_l1500_256fbf4309_1._state else local_t2p_l1500_256fbf4309_1.get()
        local_t2p_l1501_29f929da22_2 = local_t2p_l1501_29f929da22_2._value if not local_t2p_l1501_29f929da22_2._state else local_t2p_l1501_29f929da22_2.get()
        local_t2p_l1503_c15165fe78_4 = local_t2p_l1503_c15165fe78_4._value if not local_t2p_l1503_c15165fe78_4._state else local_t2p_l1503_c15165fe78_4.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_1ac1db9813, unit_51fda80c043a, unit_5f2b0be46afa
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_1ac1db9813:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_npm_zod.units.v4.core.api_34f12ea972.functions import part_7 as unit_5f2b0be46afa
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_1ac1db9813 = True
    try:
        value_6 = local_t2p_l1499_42784488eb_0
        value_7 = local_t2p_l1503_c15165fe78_4
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l1500_256fbf4309_1
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l1501_29f929da22_2
        value_12 = _Cell(value_11)
        value_13 = local_t2p_l1503_c15165fe78_4
        value_14 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_13, 0.0, True)
        value_15 = unit_5f2b0be46afa.fn____npm_cache_packages_e149b34141797f1bdf_55ffe31859(state, value_6, value_8, value_10, value_12, value_14, True)
        return value_15
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_859c822810 = False
def fn____npm_cache_packages_e149b34141797f1bdf_859c822810(state, local_t2p_l1536_d8bb7059b9_0, local_t2p_l1537_806582c30e_1, local_t2p_l1538_ad9b9c5e2f_2, local_t2p_l1539_13f4ece946_3, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_859c822810"
    if not _by_value:
        local_t2p_l1536_d8bb7059b9_0 = local_t2p_l1536_d8bb7059b9_0._value if not local_t2p_l1536_d8bb7059b9_0._state else local_t2p_l1536_d8bb7059b9_0.get()
        local_t2p_l1537_806582c30e_1 = local_t2p_l1537_806582c30e_1._value if not local_t2p_l1537_806582c30e_1._state else local_t2p_l1537_806582c30e_1.get()
        local_t2p_l1539_13f4ece946_3 = local_t2p_l1539_13f4ece946_3._value if not local_t2p_l1539_13f4ece946_3._state else local_t2p_l1539_13f4ece946_3.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_859c822810, unit_c5833279ab71
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_859c822810:
        from pcc_npm_zod.units.v4.core.api_34f12ea972.functions import part_2 as unit_c5833279ab71
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_859c822810 = True
    try:
        value_5 = local_t2p_l1539_13f4ece946_3
        value_6 = _Cell(value_5)
        value_7 = local_t2p_l1536_d8bb7059b9_0
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l1537_806582c30e_1
        value_10 = _Cell(value_9)
        value_11 = unit_c5833279ab71.fn____npm_cache_packages_e149b34141797f1bdf_ec4805aa1a(state, value_6, value_8, value_10)
        return value_11
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_4fac1ae3eb = False
def fn____npm_cache_packages_e149b34141797f1bdf_4fac1ae3eb(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_4fac1ae3eb"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_4fac1ae3eb, unit_73e301235121, unit_d970826ea183
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_4fac1ae3eb:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_npm_zod.units.v4.core.api_34f12ea972.functions import part_9 as unit_d970826ea183
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_4fac1ae3eb = True
    try:
        def value_1():
            def invoke(argument0, argument1, argument2, argument3):
                return unit_d970826ea183.fn____npm_cache_packages_e149b34141797f1bdf_97cc17fe69(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
            def clone():
                return value_1()
            return _Function(unit_d970826ea183.fn____npm_cache_packages_e149b34141797f1bdf_97cc17fe69, invoke, clone, state._function_code(unit_d970826ea183.fn____npm_cache_packages_e149b34141797f1bdf_97cc17fe69), (state, ))
        value_2 = value_1()
        value_3 = unit_73e301235121.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_4417b5a705(state, "___npm_cache_packages_e149b34141797f1bdf7181e56e30667a353ec3e85b0e7585c78692f24071ee73c11dc3b64aa3dba401bcb276dd83e5ec7b8a5179f47df2182316020c088fd484_package_v4_core_api_js:3314", "_cuid2", 2.0, "function _cuid2(Class, params) {\n    return new Class({\n        type: \"string\",\n        format: \"cuid2\",\n        check: \"string_format\",\n        abort: false,\n        ...util.normalizeParams(params),\n    });\n}", True, True, value_2, True)
        return value_3
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_c76392b6cb = False
def fn____npm_cache_packages_e149b34141797f1bdf_c76392b6cb(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_c76392b6cb"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_c76392b6cb, unit_75a29e424bc1
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_c76392b6cb:
        from pcc_npm_zod.units.v4.core import api_34f12ea972 as unit_75a29e424bc1
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_c76392b6cb = True
    _leaf_result = None
    value_1 = state.global____npm_cache_packages_e149b34141797f1bdf_936ac8f559
    value_1 = value_1._value if not value_1._state else value_1.get()
    _leaf_result = value_1
    return _leaf_result

_linked_fn____npm_cache_packages_e149b34141797f1bdf_1bd01a0a20 = False
def fn____npm_cache_packages_e149b34141797f1bdf_1bd01a0a20(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_1bd01a0a20"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_1bd01a0a20, unit_73e301235121, unit_f45ac231a06c
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_1bd01a0a20:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_npm_zod.units.v4.core.api_34f12ea972.functions import part_d as unit_f45ac231a06c
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_1bd01a0a20 = True
    try:
        def value_1():
            def invoke(argument0, argument1, argument2, argument3):
                return unit_f45ac231a06c.fn____npm_cache_packages_e149b34141797f1bdf_165fe054e7(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
            def clone():
                return value_1()
            return _Function(unit_f45ac231a06c.fn____npm_cache_packages_e149b34141797f1bdf_165fe054e7, invoke, clone, state._function_code(unit_f45ac231a06c.fn____npm_cache_packages_e149b34141797f1bdf_165fe054e7), (state, ))
        value_2 = value_1()
        value_3 = unit_73e301235121.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_4417b5a705(state, "___npm_cache_packages_e149b34141797f1bdf7181e56e30667a353ec3e85b0e7585c78692f24071ee73c11dc3b64aa3dba401bcb276dd83e5ec7b8a5179f47df2182316020c088fd484_package_v4_core_api_js:10574", "_uint64", 2.0, "function _uint64(Class, params) {\n    return new Class({\n        type: \"bigint\",\n        check: \"bigint_format\",\n        abort: false,\n        format: \"uint64\",\n        ...util.normalizeParams(params),\n    });\n}", True, True, value_2, True)
        return value_3
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_ed7c36716e = False
def fn____npm_cache_packages_e149b34141797f1bdf_ed7c36716e(state, local_t2p_l1811_fc8bc43709_0, local_t2p_l1812_08ddfd15f3_1, local_t2p_l1813_869e7240c7_2, local_t2p_l1814_a6b4e07565_3, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_ed7c36716e"
    if not _by_value:
        local_t2p_l1811_fc8bc43709_0 = local_t2p_l1811_fc8bc43709_0._value if not local_t2p_l1811_fc8bc43709_0._state else local_t2p_l1811_fc8bc43709_0.get()
        local_t2p_l1812_08ddfd15f3_1 = local_t2p_l1812_08ddfd15f3_1._value if not local_t2p_l1812_08ddfd15f3_1._state else local_t2p_l1812_08ddfd15f3_1.get()
        local_t2p_l1814_a6b4e07565_3 = local_t2p_l1814_a6b4e07565_3._value if not local_t2p_l1814_a6b4e07565_3._state else local_t2p_l1814_a6b4e07565_3.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_ed7c36716e, unit_51fda80c043a, unit_997d38d68e54
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_ed7c36716e:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_npm_zod.units.v4.core.api_34f12ea972.functions import part_c as unit_997d38d68e54
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_ed7c36716e = True
    try:
        value_5 = local_t2p_l1812_08ddfd15f3_1
        value_6 = _Cell(value_5)
        value_7 = local_t2p_l1814_a6b4e07565_3
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l1811_fc8bc43709_0
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l1814_a6b4e07565_3
        value_12 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_11, 0.0, True)
        value_13 = local_t2p_l1814_a6b4e07565_3
        value_14 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_13, 1.0, True)
        value_15 = unit_997d38d68e54.fn____npm_cache_packages_e149b34141797f1bdf_e65ef5bf34(state, value_6, value_8, value_10, value_12, value_14, True)
        return value_15
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_5f48e6c56d = False
def fn____npm_cache_packages_e149b34141797f1bdf_5f48e6c56d(state, local_t2p_l1831_e26e602319_0, local_t2p_l1832_71b22adde8_1, local_t2p_l1833_9d67f16946_2, local_t2p_l1834_3aa752bfd6_3, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_5f48e6c56d"
    if not _by_value:
        local_t2p_l1831_e26e602319_0 = local_t2p_l1831_e26e602319_0._value if not local_t2p_l1831_e26e602319_0._state else local_t2p_l1831_e26e602319_0.get()
        local_t2p_l1832_71b22adde8_1 = local_t2p_l1832_71b22adde8_1._value if not local_t2p_l1832_71b22adde8_1._state else local_t2p_l1832_71b22adde8_1.get()
        local_t2p_l1834_3aa752bfd6_3 = local_t2p_l1834_3aa752bfd6_3._value if not local_t2p_l1834_3aa752bfd6_3._state else local_t2p_l1834_3aa752bfd6_3.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_5f48e6c56d, unit_51fda80c043a, unit_c28a3c58d23a
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_5f48e6c56d:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_npm_zod.units.v4.core.api_34f12ea972.functions import part_a as unit_c28a3c58d23a
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_5f48e6c56d = True
    try:
        value_5 = local_t2p_l1832_71b22adde8_1
        value_6 = _Cell(value_5)
        value_7 = local_t2p_l1834_3aa752bfd6_3
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l1831_e26e602319_0
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l1834_3aa752bfd6_3
        value_12 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_11, 0.0, True)
        value_13 = local_t2p_l1834_3aa752bfd6_3
        value_14 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_13, 1.0, True)
        value_15 = unit_c28a3c58d23a.fn____npm_cache_packages_e149b34141797f1bdf_bfe7f2bd01(state, value_6, value_8, value_10, value_12, value_14, True)
        return value_15
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_e773ef7556 = False
def fn____npm_cache_packages_e149b34141797f1bdf_e773ef7556(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_e773ef7556"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_e773ef7556, unit_135e0e8c269b, unit_73e301235121
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_e773ef7556:
        from pcc_npm_zod.units.v4.core.api_34f12ea972.functions import part_b as unit_135e0e8c269b
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_e773ef7556 = True
    try:
        def value_1():
            def invoke(argument0, argument1, argument2, argument3):
                return unit_135e0e8c269b.fn____npm_cache_packages_e149b34141797f1bdf_96893b427d(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
            def clone():
                return value_1()
            return _Function(unit_135e0e8c269b.fn____npm_cache_packages_e149b34141797f1bdf_96893b427d, invoke, clone, state._function_code(unit_135e0e8c269b.fn____npm_cache_packages_e149b34141797f1bdf_96893b427d), (state, ))
        value_2 = value_1()
        value_3 = unit_73e301235121.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_4417b5a705(state, "___npm_cache_packages_e149b34141797f1bdf7181e56e30667a353ec3e85b0e7585c78692f24071ee73c11dc3b64aa3dba401bcb276dd83e5ec7b8a5179f47df2182316020c088fd484_package_v4_core_api_js:14622", "_maxLength", 2.0, "function _maxLength(maximum, params) {\n    const ch = new checks.$ZodCheckMaxLength({\n        check: \"max_length\",\n        ...util.normalizeParams(params),\n        maximum,\n    });\n    return ch;\n}", True, True, value_2, True)
        return value_3
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_58c764b6c4 = False
def fn____npm_cache_packages_e149b34141797f1bdf_58c764b6c4(state, local_t2p_l1883_7eedaf20ca_0, local_t2p_l1884_e2935acd67_1, local_t2p_l1885_76ecdb8310_2, local_t2p_l1886_7ac3c057ab_3, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_58c764b6c4"
    if not _by_value:
        local_t2p_l1883_7eedaf20ca_0 = local_t2p_l1883_7eedaf20ca_0._value if not local_t2p_l1883_7eedaf20ca_0._state else local_t2p_l1883_7eedaf20ca_0.get()
        local_t2p_l1884_e2935acd67_1 = local_t2p_l1884_e2935acd67_1._value if not local_t2p_l1884_e2935acd67_1._state else local_t2p_l1884_e2935acd67_1.get()
        local_t2p_l1886_7ac3c057ab_3 = local_t2p_l1886_7ac3c057ab_3._value if not local_t2p_l1886_7ac3c057ab_3._state else local_t2p_l1886_7ac3c057ab_3.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_58c764b6c4, unit_51fda80c043a, unit_d58cc8437eec
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_58c764b6c4:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_npm_zod.units.v4.core.api_34f12ea972.functions import part_1 as unit_d58cc8437eec
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_58c764b6c4 = True
    try:
        value_5 = local_t2p_l1884_e2935acd67_1
        value_6 = _Cell(value_5)
        value_7 = local_t2p_l1886_7ac3c057ab_3
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l1883_7eedaf20ca_0
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l1886_7ac3c057ab_3
        value_12 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_11, 0.0, True)
        value_13 = local_t2p_l1886_7ac3c057ab_3
        value_14 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_13, 1.0, True)
        value_15 = unit_d58cc8437eec.fn____npm_cache_packages_e149b34141797f1bdf_681213b30b(state, value_6, value_8, value_10, value_12, value_14, True)
        return value_15
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_fd8db6044b = False
def fn____npm_cache_packages_e149b34141797f1bdf_fd8db6044b(state, local_t2p_l1887_e8d24eeff2_0, local_t2p_l1888_4a70e2bfc5_1, local_t2p_l1889_15e4a43fb1_2, local_t2p_l1890_ed09ee3299_3, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_fd8db6044b"
    if not _by_value:
        local_t2p_l1887_e8d24eeff2_0 = local_t2p_l1887_e8d24eeff2_0._value if not local_t2p_l1887_e8d24eeff2_0._state else local_t2p_l1887_e8d24eeff2_0.get()
        local_t2p_l1888_4a70e2bfc5_1 = local_t2p_l1888_4a70e2bfc5_1._value if not local_t2p_l1888_4a70e2bfc5_1._state else local_t2p_l1888_4a70e2bfc5_1.get()
        local_t2p_l1890_ed09ee3299_3 = local_t2p_l1890_ed09ee3299_3._value if not local_t2p_l1890_ed09ee3299_3._state else local_t2p_l1890_ed09ee3299_3.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_fd8db6044b, unit_51fda80c043a, unit_c67d7eb9eeb9
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_fd8db6044b:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_npm_zod.units.v4.core.api_34f12ea972.functions import part_f as unit_c67d7eb9eeb9
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_fd8db6044b = True
    try:
        value_5 = local_t2p_l1888_4a70e2bfc5_1
        value_6 = _Cell(value_5)
        value_7 = local_t2p_l1890_ed09ee3299_3
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l1887_e8d24eeff2_0
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l1890_ed09ee3299_3
        value_12 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_11, 0.0, True)
        value_13 = local_t2p_l1890_ed09ee3299_3
        value_14 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_13, 1.0, True)
        value_15 = unit_c67d7eb9eeb9.fn____npm_cache_packages_e149b34141797f1bdf_982901b013(state, value_6, value_8, value_10, value_12, value_14, True)
        return value_15
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_fa2bdc4a57 = False
def fn____npm_cache_packages_e149b34141797f1bdf_fa2bdc4a57(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_fa2bdc4a57"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_fa2bdc4a57, unit_5f2b0be46afa, unit_73e301235121
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_fa2bdc4a57:
        from pcc_npm_zod.units.v4.core.api_34f12ea972.functions import part_7 as unit_5f2b0be46afa
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_fa2bdc4a57 = True
    try:
        def value_1():
            def invoke(argument0, argument1, argument2, argument3):
                return unit_5f2b0be46afa.fn____npm_cache_packages_e149b34141797f1bdf_1a887c953d(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
            def clone():
                return value_1()
            return _Function(unit_5f2b0be46afa.fn____npm_cache_packages_e149b34141797f1bdf_1a887c953d, invoke, clone, state._function_code(unit_5f2b0be46afa.fn____npm_cache_packages_e149b34141797f1bdf_1a887c953d), (state, ))
        value_2 = value_1()
        value_3 = unit_73e301235121.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_4417b5a705(state, "___npm_cache_packages_e149b34141797f1bdf7181e56e30667a353ec3e85b0e7585c78692f24071ee73c11dc3b64aa3dba401bcb276dd83e5ec7b8a5179f47df2182316020c088fd484_package_v4_core_api_js:16889", "_properties", 2.0, "function _properties(shape, params) {\n    return new checks.$ZodCheckProperties({\n        check: \"properties\",\n        shape,\n        ...util.normalizeParams(params),\n    });\n}", True, True, value_2, True)
        return value_3
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_0d4fd872a8 = False
def fn____npm_cache_packages_e149b34141797f1bdf_0d4fd872a8(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_0d4fd872a8"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_0d4fd872a8, unit_73e301235121, unit_d83b3a878cfc
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_0d4fd872a8:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_npm_zod.units.v4.core.api_34f12ea972.functions import part_6 as unit_d83b3a878cfc
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_0d4fd872a8 = True
    try:
        def value_1():
            def invoke(argument0, argument1, argument2, argument3):
                return unit_d83b3a878cfc.fn____npm_cache_packages_e149b34141797f1bdf_012004f35d(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
            def clone():
                return value_1()
            return _Function(unit_d83b3a878cfc.fn____npm_cache_packages_e149b34141797f1bdf_012004f35d, invoke, clone, state._function_code(unit_d83b3a878cfc.fn____npm_cache_packages_e149b34141797f1bdf_012004f35d), (state, ))
        value_2 = value_1()
        value_3 = unit_73e301235121.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_4417b5a705(state, "___npm_cache_packages_e149b34141797f1bdf7181e56e30667a353ec3e85b0e7585c78692f24071ee73c11dc3b64aa3dba401bcb276dd83e5ec7b8a5179f47df2182316020c088fd484_package_v4_core_api_js:18070", "_array", 3.0, "function _array(Class, element, params) {\n    return new Class({\n        type: \"array\",\n        element,\n        // get element() {\n        //   return element;\n        // },\n        ...util.normalizeParams(params),\n    });\n}", True, True, value_2, True)
        return value_3
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_f2da7047ac = False
def fn____npm_cache_packages_e149b34141797f1bdf_f2da7047ac(state, local_t2p_l2019_15fb981a03_0, local_t2p_l2020_a4e788f130_1, local_t2p_l2021_6c11494aa6_2, local_t2p_l2022_abd7266ad3_3, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_f2da7047ac"
    if not _by_value:
        local_t2p_l2019_15fb981a03_0 = local_t2p_l2019_15fb981a03_0._value if not local_t2p_l2019_15fb981a03_0._state else local_t2p_l2019_15fb981a03_0.get()
        local_t2p_l2020_a4e788f130_1 = local_t2p_l2020_a4e788f130_1._value if not local_t2p_l2020_a4e788f130_1._state else local_t2p_l2020_a4e788f130_1.get()
        local_t2p_l2022_abd7266ad3_3 = local_t2p_l2022_abd7266ad3_3._value if not local_t2p_l2022_abd7266ad3_3._state else local_t2p_l2022_abd7266ad3_3.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_f2da7047ac, unit_51fda80c043a, unit_997d38d68e54
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_f2da7047ac:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_npm_zod.units.v4.core.api_34f12ea972.functions import part_c as unit_997d38d68e54
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_f2da7047ac = True
    try:
        value_5 = local_t2p_l2020_a4e788f130_1
        value_6 = _Cell(value_5)
        value_7 = local_t2p_l2022_abd7266ad3_3
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l2019_15fb981a03_0
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l2022_abd7266ad3_3
        value_12 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_11, 0.0, True)
        value_13 = local_t2p_l2022_abd7266ad3_3
        value_14 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_13, 1.0, True)
        value_15 = unit_997d38d68e54.fn____npm_cache_packages_e149b34141797f1bdf_1e828b71fb(state, value_6, value_8, value_10, value_12, value_14, True)
        return value_15
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_9bbce1585b = False
def fn____npm_cache_packages_e149b34141797f1bdf_9bbce1585b(state, local_t2p_l2031_33834f0902_0, local_t2p_l2032_92ed1c5f80_1, local_t2p_l2033_b77441ff6e_2, local_t2p_l2034_c298b8b38f_3, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_9bbce1585b"
    if not _by_value:
        local_t2p_l2031_33834f0902_0 = local_t2p_l2031_33834f0902_0._value if not local_t2p_l2031_33834f0902_0._state else local_t2p_l2031_33834f0902_0.get()
        local_t2p_l2032_92ed1c5f80_1 = local_t2p_l2032_92ed1c5f80_1._value if not local_t2p_l2032_92ed1c5f80_1._state else local_t2p_l2032_92ed1c5f80_1.get()
        local_t2p_l2034_c298b8b38f_3 = local_t2p_l2034_c298b8b38f_3._value if not local_t2p_l2034_c298b8b38f_3._state else local_t2p_l2034_c298b8b38f_3.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_9bbce1585b, unit_51fda80c043a, unit_997d38d68e54
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_9bbce1585b:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_npm_zod.units.v4.core.api_34f12ea972.functions import part_c as unit_997d38d68e54
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_9bbce1585b = True
    try:
        value_5 = local_t2p_l2032_92ed1c5f80_1
        value_6 = _Cell(value_5)
        value_7 = local_t2p_l2034_c298b8b38f_3
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l2031_33834f0902_0
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l2034_c298b8b38f_3
        value_12 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_11, 0.0, True)
        value_13 = local_t2p_l2034_c298b8b38f_3
        value_14 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_13, 1.0, True)
        value_15 = unit_997d38d68e54.fn____npm_cache_packages_e149b34141797f1bdf_91d250958a(state, value_6, value_8, value_10, value_12, value_14, True)
        return value_15
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_a970885e71 = False
def fn____npm_cache_packages_e149b34141797f1bdf_a970885e71(state, local_t2p_l2055_903339b70d_0, local_t2p_l2056_5152425bb9_1, local_t2p_l2057_144e9cf091_2, local_t2p_l2058_19d22b17ee_3, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_a970885e71"
    if not _by_value:
        local_t2p_l2055_903339b70d_0 = local_t2p_l2055_903339b70d_0._value if not local_t2p_l2055_903339b70d_0._state else local_t2p_l2055_903339b70d_0.get()
        local_t2p_l2056_5152425bb9_1 = local_t2p_l2056_5152425bb9_1._value if not local_t2p_l2056_5152425bb9_1._state else local_t2p_l2056_5152425bb9_1.get()
        local_t2p_l2058_19d22b17ee_3 = local_t2p_l2058_19d22b17ee_3._value if not local_t2p_l2058_19d22b17ee_3._state else local_t2p_l2058_19d22b17ee_3.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_a970885e71, unit_51fda80c043a, unit_d83b3a878cfc
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_a970885e71:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_npm_zod.units.v4.core.api_34f12ea972.functions import part_6 as unit_d83b3a878cfc
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_a970885e71 = True
    try:
        value_5 = local_t2p_l2056_5152425bb9_1
        value_6 = _Cell(value_5)
        value_7 = local_t2p_l2058_19d22b17ee_3
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l2055_903339b70d_0
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l2058_19d22b17ee_3
        value_12 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_11, 0.0, True)
        value_13 = local_t2p_l2058_19d22b17ee_3
        value_14 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_13, 1.0, True)
        value_15 = unit_d83b3a878cfc.fn____npm_cache_packages_e149b34141797f1bdf_43ed566cc6(state, value_6, value_8, value_10, value_12, value_14, True)
        return value_15
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_6c79e19e25 = False
def fn____npm_cache_packages_e149b34141797f1bdf_6c79e19e25(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_6c79e19e25"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_6c79e19e25, unit_73e301235121, unit_d83b3a878cfc
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_6c79e19e25:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_npm_zod.units.v4.core.api_34f12ea972.functions import part_6 as unit_d83b3a878cfc
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_6c79e19e25 = True
    try:
        def value_1():
            def invoke(argument0, argument1, argument2, argument3):
                return unit_d83b3a878cfc.fn____npm_cache_packages_e149b34141797f1bdf_4c70375fcf(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
            def clone():
                return value_1()
            return _Function(unit_d83b3a878cfc.fn____npm_cache_packages_e149b34141797f1bdf_4c70375fcf, invoke, clone, state._function_code(unit_d83b3a878cfc.fn____npm_cache_packages_e149b34141797f1bdf_4c70375fcf), (state, ))
        value_2 = value_1()
        value_3 = unit_73e301235121.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_4417b5a705(state, "___npm_cache_packages_e149b34141797f1bdf7181e56e30667a353ec3e85b0e7585c78692f24071ee73c11dc3b64aa3dba401bcb276dd83e5ec7b8a5179f47df2182316020c088fd484_package_v4_core_api_js:25929", "meta", 1.0, "function meta(metadata) {\n    const ch = new checks.$ZodCheck({ check: \"meta\" });\n    ch._zod.onattach = [\n        (inst) => {\n            const existing = registries.globalRegistry.get(inst) ?? {};\n            registries.globalRegistry.add(inst, { ...existing, ...metadata });\n        },\n    ];\n    ch._zod.check = () => { }; // no-op check\n    return ch;\n}", True, True, value_2, True)
        return value_3
        return None
    except _Return as returned:
        return returned.value
