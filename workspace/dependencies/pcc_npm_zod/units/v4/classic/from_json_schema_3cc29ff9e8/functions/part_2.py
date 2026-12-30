# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_npm_zod._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _leave, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_npm_zod import _values as _storage
_linked_fn____npm_cache_packages_e149b34141797f1bdf_3832258368 = False
def fn____npm_cache_packages_e149b34141797f1bdf_3832258368(state, local_t2p_l1371_3aa010e72e_0, local_t2p_l1372_b4130465be_1, local_t2p_l1373_3dd7f02064_2, local_t2p_l1374_66dc219c2c_3, local_t2p_l1375_ec670c2adc_4, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_3832258368"
    if not _by_value:
        local_t2p_l1371_3aa010e72e_0 = local_t2p_l1371_3aa010e72e_0._value if not local_t2p_l1371_3aa010e72e_0._state else local_t2p_l1371_3aa010e72e_0.get()
        local_t2p_l1372_b4130465be_1 = local_t2p_l1372_b4130465be_1._value if not local_t2p_l1372_b4130465be_1._state else local_t2p_l1372_b4130465be_1.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_3832258368, unit_51fda80c043a, unit_73e301235121, unit_7b3fe7ddb961, unit_978244ecfe9e, unit_9cf40e83cb9a, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_d79bc5f7d0bd
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_3832258368:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_3832258368 = True
    try:
        value_6 = local_t2p_l1371_3aa010e72e_0
        value_7 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_6, "refs", True)
        local_t2p_l1376_1843ceeb01_7 = value_7
        value_9 = local_t2p_l1376_1843ceeb01_7
        value_10 = "has"
        value_11 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_10,))
        value_12 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_9, value_11, True)
        local_t2p_l1377_36a11e78b3_12 = value_12
        value_14 = local_t2p_l1376_1843ceeb01_7
        value_15 = local_t2p_l1377_36a11e78b3_12
        value_16 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_14, value_15, True)
        local_t2p_l1378_074fdf6454_16 = value_16
        value_18 = local_t2p_l1378_074fdf6454_16
        value_19 = local_t2p_l1376_1843ceeb01_7
        value_20 = local_t2p_l1377_36a11e78b3_12
        value_21 = local_t2p_l1372_b4130465be_1
        value_22 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_21, True)
        value_23 = _Cell(value_22)
        value_24 = _Vector([value_23], 1)
        local_t2p_l1379_4a04cc4616_24 = _Cell(value_24)
        value_26 = local_t2p_l1379_4a04cc4616_24
        value_27 = value_26
        value_28 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_18, value_19, value_20, value_27, True)
        value_29 = value_28
        value_30 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_29, True)
        value_31 = not (value_30)
        value_32 = value_31
        value_33 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_32,))
        value_34 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_33, True)
        if value_34:
            value_35 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "Error", True, True)
            value_36 = "Circular reference not resolved: "
            value_37 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_36,))
            value_38 = local_t2p_l1372_b4130465be_1
            value_39 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_38, True)
            value_40 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTemplateText_160751____a35373537a(state, value_39, True)
            value_41 = ""
            value_42 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_41,))
            value_43 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_40, value_42, True)
            value_44 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_37, value_43, True)
            value_45 = _Cell(value_44)
            value_46 = _Vector([value_45], 1)
            local_t2p_l1380_0cf11bbdad_46 = _Cell(value_46)
            value_48 = local_t2p_l1380_0cf11bbdad_46
            value_49 = value_48
            value_50 = unit_73e301235121.fn_t2p_rt_core_ts_jsConstruct_93262____3fd04064d5(state, value_35, value_49, True)
            raise _Thrown("_exception_e18b50ad06c684", value_50, True)
        else:
            pass
        value_51 = local_t2p_l1371_3aa010e72e_0
        value_52 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_51, "refs", True)
        local_t2p_l1381_01a430b33d_52 = value_52
        value_54 = local_t2p_l1381_01a430b33d_52
        value_55 = "get"
        value_56 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_55,))
        value_57 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_54, value_56, True)
        local_t2p_l1382_39d7107cdb_57 = value_57
        value_59 = local_t2p_l1381_01a430b33d_52
        value_60 = local_t2p_l1382_39d7107cdb_57
        value_61 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_59, value_60, True)
        local_t2p_l1383_af411e62a2_61 = value_61
        value_63 = local_t2p_l1383_af411e62a2_61
        value_64 = local_t2p_l1381_01a430b33d_52
        value_65 = local_t2p_l1382_39d7107cdb_57
        value_66 = local_t2p_l1372_b4130465be_1
        value_67 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_66, True)
        value_68 = _Cell(value_67)
        value_69 = _Vector([value_68], 1)
        local_t2p_l1384_fdd4fd397e_69 = _Cell(value_69)
        value_71 = local_t2p_l1384_fdd4fd397e_69
        value_72 = value_71
        value_73 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_63, value_64, value_65, value_72, True)
        value_74 = value_73
        raise _Return(value_74)
        value_75 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        raise _Return(value_75)
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_deb8ae4ec3 = False
def fn____npm_cache_packages_e149b34141797f1bdf_deb8ae4ec3(state, local_t2p_l1391_81777cf70c_0, local_t2p_l1392_2607ed0ebc_1, local_t2p_l1393_f40d76a80a_2, local_t2p_l1394_5457be2611_3, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_deb8ae4ec3"
    if not _by_value:
        local_t2p_l1391_81777cf70c_0 = local_t2p_l1391_81777cf70c_0._value if not local_t2p_l1391_81777cf70c_0._state else local_t2p_l1391_81777cf70c_0.get()
        local_t2p_l1392_2607ed0ebc_1 = local_t2p_l1392_2607ed0ebc_1._value if not local_t2p_l1392_2607ed0ebc_1._state else local_t2p_l1392_2607ed0ebc_1.get()
        local_t2p_l1394_5457be2611_3 = local_t2p_l1394_5457be2611_3._value if not local_t2p_l1394_5457be2611_3._state else local_t2p_l1394_5457be2611_3.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_deb8ae4ec3, unit_025fc604b542, unit_51fda80c043a
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_deb8ae4ec3:
        from pcc_npm_zod.units.v4.classic.from_json_schema_3cc29ff9e8.functions import part_5 as unit_025fc604b542
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_deb8ae4ec3 = True
    try:
        value_5 = local_t2p_l1392_2607ed0ebc_1
        value_6 = _Cell(value_5)
        value_7 = local_t2p_l1394_5457be2611_3
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l1391_81777cf70c_0
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l1394_5457be2611_3
        value_12 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_11, 0.0, True)
        value_13 = local_t2p_l1394_5457be2611_3
        value_14 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_13, 1.0, True)
        value_15 = unit_025fc604b542.fn____npm_cache_packages_e149b34141797f1bdf_c84eec18ec(state, value_6, value_8, value_10, value_12, value_14, True)
        return value_15
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_9b9f080582 = False
def fn____npm_cache_packages_e149b34141797f1bdf_9b9f080582(state, local_t2p_l1411_4909ad9f3c_0, local_t2p_l1412_ae748a23bd_1, local_t2p_l1413_db7f8324f5_2, local_t2p_l1414_bb53569d08_3, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_9b9f080582"
    if not _by_value:
        local_t2p_l1411_4909ad9f3c_0 = local_t2p_l1411_4909ad9f3c_0._value if not local_t2p_l1411_4909ad9f3c_0._state else local_t2p_l1411_4909ad9f3c_0.get()
        local_t2p_l1412_ae748a23bd_1 = local_t2p_l1412_ae748a23bd_1._value if not local_t2p_l1412_ae748a23bd_1._state else local_t2p_l1412_ae748a23bd_1.get()
        local_t2p_l1414_bb53569d08_3 = local_t2p_l1414_bb53569d08_3._value if not local_t2p_l1414_bb53569d08_3._state else local_t2p_l1414_bb53569d08_3.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_9b9f080582, unit_51fda80c043a, unit_a0145784101d
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_9b9f080582:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_npm_zod.units.v4.classic.from_json_schema_3cc29ff9e8.functions import part_3 as unit_a0145784101d
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_9b9f080582 = True
    try:
        value_5 = local_t2p_l1414_bb53569d08_3
        value_6 = _Cell(value_5)
        value_7 = local_t2p_l1411_4909ad9f3c_0
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l1412_ae748a23bd_1
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l1414_bb53569d08_3
        value_12 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_11, 0.0, True)
        value_13 = unit_a0145784101d.fn____npm_cache_packages_e149b34141797f1bdf_8a65d0b9c8(state, value_6, value_8, value_10, value_12, True)
        return value_13
        return None
    except _Return as returned:
        return returned.value
