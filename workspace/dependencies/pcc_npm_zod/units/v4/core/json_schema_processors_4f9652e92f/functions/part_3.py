# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_npm_zod._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _leave, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_npm_zod import _values as _storage
_linked_fn____npm_cache_packages_e149b34141797f1bdf_0d74416e33 = False
def fn____npm_cache_packages_e149b34141797f1bdf_0d74416e33(state) -> None:
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_0d74416e33"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_0d74416e33, unit_0ff292b212bb, unit_5f1acd6a945c, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_0d74416e33:
        from pcc_npm_zod.units.v4.core import json_schema_processors_4f9652e92f as unit_0ff292b212bb
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_0d74416e33 = True
    try:
        value_1 = state.global____npm_cache_packages_e149b34141797f1bdf_c7617a175f
        value_1 = value_1._value if not value_1._state else value_1.get()
        value_2 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleSetEntry_2655___ad1e06fb20(state, value_1, True)
        value_3 = state.global____npm_cache_packages_e149b34141797f1bdf_c7617a175f
        value_3 = value_3._value if not value_3._state else value_3.get()
        value_4 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleLink_10_6092b55bac(state, value_3, True)
        value_5 = state.global____npm_cache_packages_e149b34141797f1bdf_c7617a175f
        value_5 = value_5._value if not value_5._state else value_5.get()
        value_6 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleStart_14678____e20f16cd43(state, value_5, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_df0fd954ed = False
def fn____npm_cache_packages_e149b34141797f1bdf_df0fd954ed(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_df0fd954ed"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_df0fd954ed, unit_1cd8e40752bf
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_df0fd954ed:
        from pcc_npm_zod.units.v4.core import to_json_schema_2660ebdc59 as unit_1cd8e40752bf
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_df0fd954ed = True
    _leaf_result = None
    value_1 = state.global____npm_cache_packages_e149b34141797f1bdf_9f9ee1bdbc
    value_1 = value_1._value if not value_1._state else value_1.get()
    _leaf_result = value_1
    return _leaf_result

_linked_fn____npm_cache_packages_e149b34141797f1bdf_d9f323e2fd = False
def fn____npm_cache_packages_e149b34141797f1bdf_d9f323e2fd(state, local_t2p_l552_26016538c9_0, local_t2p_l553_2a47907632_1, local_t2p_l554_0f472eb6b2_2, local_t2p_l555_dfdcbc3755_3, local_t2p_l556_15b400df29_4, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_d9f323e2fd"
    if not _by_value:
        local_t2p_l555_dfdcbc3755_3 = local_t2p_l555_dfdcbc3755_3._value if not local_t2p_l555_dfdcbc3755_3._state else local_t2p_l555_dfdcbc3755_3.get()
        local_t2p_l556_15b400df29_4 = local_t2p_l556_15b400df29_4._value if not local_t2p_l556_15b400df29_4._state else local_t2p_l556_15b400df29_4.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_d9f323e2fd, unit_0ff292b212bb, unit_978244ecfe9e, unit_a3f5c78ce292, unit_d79bc5f7d0bd, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_d9f323e2fd:
        from pcc_npm_zod.units.v4.core import json_schema_processors_4f9652e92f as unit_0ff292b212bb
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_d9f323e2fd = True
    try:
        value_6 = state.global____npm_cache_packages_e149b34141797f1bdf_853fab6c17
        value_6 = value_6._value if not value_6._state else value_6.get()
        value_7 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_6, "narrowMax", True)
        value_8 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_9 = local_t2p_l555_dfdcbc3755_3
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l556_15b400df29_4
        value_12 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_11, "inclusive", True)
        value_13 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_12, True)
        if value_13:
            value_15 = "maximum"
            value_16 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_15,))
            value_14 = value_16
        else:
            value_17 = "exclusiveMaximum"
            value_18 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_17,))
            value_14 = value_18
        value_19 = _Cell(value_14)
        value_20 = local_t2p_l556_15b400df29_4
        value_21 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_20, "value", True)
        value_22 = _Cell(value_21)
        value_23 = _Vector([value_10, value_19, value_22], 3)
        local_t2p_l557_e2803761bd_23 = _Cell(value_23)
        value_25 = local_t2p_l557_e2803761bd_23
        value_26 = value_25
        value_27 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_7, value_8, value_26, "narrowMax", True, True)
        return value_27
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_790d983bbb = False
def fn____npm_cache_packages_e149b34141797f1bdf_790d983bbb(state, local_t2p_l1268_099379b84d_0, local_t2p_l1269_3d3f5a42c0_1, local_t2p_l1270_8ea8a6f395_2, local_t2p_l1271_b9456dd8da_3, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_790d983bbb"
    if not _by_value:
        local_t2p_l1268_099379b84d_0 = local_t2p_l1268_099379b84d_0._value if not local_t2p_l1268_099379b84d_0._state else local_t2p_l1268_099379b84d_0.get()
        local_t2p_l1269_3d3f5a42c0_1 = local_t2p_l1269_3d3f5a42c0_1._value if not local_t2p_l1269_3d3f5a42c0_1._state else local_t2p_l1269_3d3f5a42c0_1.get()
        local_t2p_l1271_b9456dd8da_3 = local_t2p_l1271_b9456dd8da_3._value if not local_t2p_l1271_b9456dd8da_3._state else local_t2p_l1271_b9456dd8da_3.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_790d983bbb, unit_51fda80c043a, unit_e3a01217c215
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_790d983bbb:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_npm_zod.units.v4.core.json_schema_processors_4f9652e92f.functions import part_f as unit_e3a01217c215
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_790d983bbb = True
    try:
        value_5 = local_t2p_l1271_b9456dd8da_3
        value_6 = _Cell(value_5)
        value_7 = local_t2p_l1268_099379b84d_0
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l1269_3d3f5a42c0_1
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l1271_b9456dd8da_3
        value_12 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_11, 0.0, True)
        value_13 = local_t2p_l1271_b9456dd8da_3
        value_14 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_13, 1.0, True)
        value_15 = local_t2p_l1271_b9456dd8da_3
        value_16 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_15, 2.0, True)
        value_17 = local_t2p_l1271_b9456dd8da_3
        value_18 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_17, 3.0, True)
        value_19 = unit_e3a01217c215.fn____npm_cache_packages_e149b34141797f1bdf_038857edd4(state, value_6, value_8, value_10, value_12, value_14, value_16, value_18, True)
        return value_19
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_6c76d8b27e = False
def fn____npm_cache_packages_e149b34141797f1bdf_6c76d8b27e(state, local_t2p_l1484_3f2dd37de8_0, local_t2p_l1485_573a8904c7_1, local_t2p_l1486_be99b795f5_2, local_t2p_l1487_b1015d86fd_3, local_t2p_l1488_22110936e9_4, local_t2p_l1489_0387b22330_5, local_t2p_l1490_39ba8a5477_6, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_6c76d8b27e"
    if not _by_value:
        local_t2p_l1487_b1015d86fd_3 = local_t2p_l1487_b1015d86fd_3._value if not local_t2p_l1487_b1015d86fd_3._state else local_t2p_l1487_b1015d86fd_3.get()
        local_t2p_l1488_22110936e9_4 = local_t2p_l1488_22110936e9_4._value if not local_t2p_l1488_22110936e9_4._state else local_t2p_l1488_22110936e9_4.get()
        local_t2p_l1489_0387b22330_5 = local_t2p_l1489_0387b22330_5._value if not local_t2p_l1489_0387b22330_5._state else local_t2p_l1489_0387b22330_5.get()
        local_t2p_l1490_39ba8a5477_6 = local_t2p_l1490_39ba8a5477_6._value if not local_t2p_l1490_39ba8a5477_6._state else local_t2p_l1490_39ba8a5477_6.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_6c76d8b27e, unit_1cd8e40752bf, unit_232313f05355, unit_2e1e15b8e991, unit_3d0c4d3b503e, unit_4d89f1d7a209, unit_51fda80c043a, unit_5f1acd6a945c, unit_73e301235121, unit_78b5434cbb1f, unit_7b3fe7ddb961, unit_8bbb157562b1, unit_978244ecfe9e, unit_9cf40e83cb9a, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_b4c1e60142c7, unit_c5fed1039dd5, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f27a6b9cd6f7, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_6c76d8b27e:
        from pcc_npm_zod.units.v4.core import to_json_schema_2660ebdc59 as unit_1cd8e40752bf
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_npm_zod.units.v4.core.json_schema_processors_4f9652e92f.functions import part_6 as unit_2e1e15b8e991
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_npm_zod.units.v4.core.json_schema_processors_4f9652e92f.functions import part_7 as unit_78b5434cbb1f
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_npm_zod.units.v4.core.json_schema_processors_4f9652e92f.functions import part_b as unit_b4c1e60142c7
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_6c76d8b27e = True
    try:
        value_8 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "json", False, True)
        local_t2p_l1491_dd7adf9f24_8 = value_8
        value_10 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "def", False, True)
        local_t2p_l1492_348720cefc_10 = value_10
        value_12 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "prefixPath", False, True)
        local_t2p_l1493_3e03d262cd_12 = value_12
        value_14 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "restPath", False, True)
        local_t2p_l1494_94e871ed7a_14 = value_14
        value_16 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "prefixItems", False, True)
        local_t2p_l1495_4f1b626b35_16 = value_16
        value_18 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "rest", False, True)
        local_t2p_l1496_8947c97303_18 = value_18
        value_20 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "minItems", True, True)
        local_t2p_l1497_9cb091352b_20 = value_20
        value_22 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "maxItems", False, True)
        local_t2p_l1498_b2674d39a4_22 = value_22
        value_24 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "isClosed", False, True)
        local_t2p_l1499_42784488eb_24 = value_24
        value_26 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "minimum", False, True)
        local_t2p_l1500_256fbf4309_26 = value_26
        value_28 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "maximum", False, True)
        local_t2p_l1501_29f929da22_28 = value_28
        value_30 = local_t2p_l1491_dd7adf9f24_8
        value_31 = local_t2p_l1489_0387b22330_5
        value_32 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_30, value_31, True)
        value_33 = local_t2p_l1492_348720cefc_10
        value_34 = local_t2p_l1487_b1015d86fd_3
        value_35 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_34, "_zod", True)
        value_36 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_35, "def", True)
        value_37 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_33, value_36, True)
        value_38 = local_t2p_l1491_dd7adf9f24_8
        value_39 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_38, True)
        local_t2p_l1502_4282b984c5_39 = value_39
        value_41 = "type"
        value_42 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_41,))
        local_t2p_l1503_c15165fe78_42 = value_42
        value_44 = "array"
        value_45 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_44,))
        local_t2p_l1504_5bcf5dec1c_45 = value_45
        value_47 = local_t2p_l1502_4282b984c5_39
        value_48 = local_t2p_l1503_c15165fe78_42
        value_49 = local_t2p_l1504_5bcf5dec1c_45
        value_50 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSetKeyMode_354490____2404afdcf5(state, value_47, value_48, value_49, True, True)
        value_51 = local_t2p_l1504_5bcf5dec1c_45
        value_52 = value_51
        value_53 = value_52
        value_54 = local_t2p_l1493_3e03d262cd_12
        value_55 = local_t2p_l1488_22110936e9_4
        value_56 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_55, "target", True)
        value_57 = "draft-2020-12"
        value_58 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_57,))
        value_59 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_56, value_58, True)
        value_60 = value_59
        value_61 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_60,))
        value_62 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_61, True)
        if value_62:
            value_64 = "prefixItems"
            value_65 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_64,))
            value_63 = value_65
        else:
            value_66 = "items"
            value_67 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_66,))
            value_63 = value_67
        value_68 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_54, value_63, True)
        value_69 = local_t2p_l1494_94e871ed7a_14
        value_70 = local_t2p_l1488_22110936e9_4
        value_71 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_70, "target", True)
        value_72 = "draft-2020-12"
        value_73 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_72,))
        value_74 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_71, value_73, True)
        value_75 = value_74
        value_76 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_75,))
        value_77 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_76, True)
        if value_77:
            value_79 = "items"
            value_80 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_79,))
            value_78 = value_80
        else:
            value_81 = local_t2p_l1488_22110936e9_4
            value_82 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_81, "target", True)
            value_83 = "openapi-3.0"
            value_84 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_83,))
            value_85 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_82, value_84, True)
            value_86 = value_85
            value_87 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_86,))
            value_88 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_87, True)
            if value_88:
                value_90 = "items"
                value_91 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_90,))
                value_89 = value_91
            else:
                value_92 = "additionalItems"
                value_93 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_92,))
                value_89 = value_93
            value_78 = value_89
        value_94 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_69, value_78, True)
        value_95 = local_t2p_l1495_4f1b626b35_16
        value_96 = local_t2p_l1492_348720cefc_10
        value_97 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_96, True)
        value_98 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_97, "items", True)
        local_t2p_l1505_d5ef840ef8_98 = value_98
        value_100 = local_t2p_l1505_d5ef840ef8_98
        value_101 = "map"
        value_102 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_101,))
        value_103 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_100, value_102, True)
        local_t2p_l1506_64be332e84_103 = value_103
        value_105 = local_t2p_l1505_d5ef840ef8_98
        value_106 = local_t2p_l1506_64be332e84_103
        value_107 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_105, value_106, True)
        local_t2p_l1507_9728d5a870_107 = value_107
        value_109 = local_t2p_l1507_9728d5a870_107
        value_110 = local_t2p_l1505_d5ef840ef8_98
        value_111 = local_t2p_l1506_64be332e84_103
        value_112 = local_t2p_l1488_22110936e9_4
        value_113 = _Cell(value_112)
        value_114 = local_t2p_l1490_39ba8a5477_6
        value_115 = _Cell(value_114)
        value_116 = local_t2p_l1493_3e03d262cd_12
        value_117 = _Cell(value_116)
        def value_118(capture0, capture1, capture2):
            def invoke(argument3, argument4, argument5, argument6):
                return unit_2e1e15b8e991.fn____npm_cache_packages_e149b34141797f1bdf_818892bf4c(state, capture0, capture1, capture2, _Cell(argument3), _Cell(argument4), _Cell(argument5), _Cell(argument6))
            def clone():
                value_119 = capture0._value if not capture0._state else capture0.get()
                value_120 = _storage._copy_e18b50ad06c684(value_119, True)
                value_121 = _Cell(value_120)
                value_122 = capture1._value if not capture1._state else capture1.get()
                value_123 = _storage._copy_e18b50ad06c684(value_122, True)
                value_124 = _Cell(value_123)
                value_125 = capture2._value if not capture2._state else capture2.get()
                value_126 = _Cell(value_125)
                return value_118(value_121, value_124, value_126)
            return _Function(unit_2e1e15b8e991.fn____npm_cache_packages_e149b34141797f1bdf_818892bf4c, invoke, clone, state._function_code(unit_2e1e15b8e991.fn____npm_cache_packages_e149b34141797f1bdf_818892bf4c), (state, capture0, capture1, capture2,))
        value_127 = value_118(value_113, value_115, value_117)
        value_128 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, "", 2.0, "(x, i) => processSchema(x, ctx, {\n        ...params,\n        path: [...params.path, prefixPath, i],\n    })", False, True, value_127, True)
        value_129 = _Cell(value_128)
        value_130 = _Vector([value_129], 1)
        local_t2p_l1508_b6b480bde9_130 = _Cell(value_130)
        value_132 = local_t2p_l1508_b6b480bde9_130
        value_133 = value_132
        value_134 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_109, value_110, value_111, value_133, True)
        value_135 = value_134
        value_136 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_95, value_135, True)
        value_137 = local_t2p_l1496_8947c97303_18
        value_138 = local_t2p_l1492_348720cefc_10
        value_139 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_138, True)
        value_140 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_139, "rest", True)
        value_141 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_140, True)
        if value_141:
            value_143 = state.global____npm_cache_packages_e149b34141797f1bdf_9f9ee1bdbc
            value_143 = value_143._value if not value_143._state else value_143.get()
            value_144 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleReadImp_0de124bd2a(state, value_143, "processSchema", "processSchema", True)
            value_145 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
            value_146 = local_t2p_l1492_348720cefc_10
            value_147 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_146, True)
            value_148 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_147, "rest", True)
            value_149 = _Cell(value_148)
            value_150 = local_t2p_l1488_22110936e9_4
            value_151 = _Cell(value_150)
            value_152 = unit_232313f05355.fn_t2p_rt_core_ts_jsObjectNew_21134____b62172c965(state)
            local_t2p_l1509_b53483743d_152 = value_152
            value_154 = local_t2p_l1509_b53483743d_152
            value_155 = local_t2p_l1490_39ba8a5477_6
            value_156 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsCopyDataProperties_3963_61de14c367(state, value_154, value_155, True)
            value_157 = local_t2p_l1509_b53483743d_152
            value_158 = _Vector([], 0)
            local_t2p_l1510_6138a3bfe8_158 = _Cell(value_158)
            value_160 = local_t2p_l1510_6138a3bfe8_158
            value_161 = local_t2p_l1490_39ba8a5477_6
            value_162 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_161, "path", True)
            value_163 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsSpreadInto_290131____204991c9a2(state, value_160, value_162, True)
            value_164 = local_t2p_l1510_6138a3bfe8_158._value if not local_t2p_l1510_6138a3bfe8_158._state else local_t2p_l1510_6138a3bfe8_158.get()
            value_165 = local_t2p_l1494_94e871ed7a_14
            value_166 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_165, True)
            value_167 = value_164.capacity
            try:
                value_164.cells.append(_Cell(value_166))
                value_168 = len(value_164.cells)
                value_164.capacity = value_167 if value_168 <= value_167 else max(value_168, max(1, value_167 * 2))
                if value_164.capacity != value_167:
                    value_164.owner = object()
            except (MemoryError, OverflowError):
                raise PortableFault(1, None)
            value_169 = local_t2p_l1510_6138a3bfe8_158
            value_170 = local_t2p_l1488_22110936e9_4
            value_171 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_170, "target", True)
            value_172 = "openapi-3.0"
            value_173 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_172,))
            value_174 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_171, value_173, True)
            value_175 = value_174
            value_176 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_175,))
            value_177 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_176, True)
            if value_177:
                value_179 = local_t2p_l1492_348720cefc_10
                value_180 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_179, True)
                value_181 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_180, "items", True)
                value_182 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_181, "length", True)
                value_183 = _Cell(value_182)
                value_184 = _Vector([value_183], 1)
                local_t2p_l1511_ccf4a2c3c8_184 = _Cell(value_184)
                value_186 = local_t2p_l1511_ccf4a2c3c8_184
                value_187 = value_186
                value_188 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArrayNew_64670____2ea65cc3ef(state, value_187, True)
                value_178 = value_188
            else:
                value_189 = _Vector([], 0)
                local_t2p_l1512_9bdb08a4b7_189 = _Cell(value_189)
                value_191 = local_t2p_l1512_9bdb08a4b7_189
                value_192 = value_191
                value_193 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArrayNew_64670____2ea65cc3ef(state, value_192, True)
                value_178 = value_193
            value_194 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsSpreadInto_290131____204991c9a2(state, value_169, value_178, True)
            value_195 = local_t2p_l1510_6138a3bfe8_158
            value_196 = value_195
            value_197 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArrayNew_64670____2ea65cc3ef(state, value_196, True)
            value_198 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_157, "path", value_197, True)
            value_199 = local_t2p_l1509_b53483743d_152
            value_200 = value_199
            value_201 = _Cell(value_200)
            value_202 = _Vector([value_149, value_151, value_201], 3)
            local_t2p_l1513_dfad8940a9_202 = _Cell(value_202)
            value_204 = local_t2p_l1513_dfad8940a9_202
            value_205 = value_204
            value_206 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_144, value_145, value_205, "processSchema", True, True)
            value_142 = value_206
        else:
            value_207 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_1
            value_142 = value_207
        value_208 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_137, value_142, True)
        value_209 = local_t2p_l1497_9cb091352b_20
        value_210 = local_t2p_l1492_348720cefc_10
        value_211 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_210, True)
        value_212 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_211, "items", True)
        value_213 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_212, "length", True)
        value_214 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_209, value_213, True)
        while True:
            value_215 = local_t2p_l1497_9cb091352b_20
            value_216 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_215, True)
            value_217 = 0.0
            value_218 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_217,))
            value_219 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsRelational_371362____bcab9ade95(state, value_216, value_218, "Gt", True)
            value_220 = value_219
            value_221 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_220,))
            value_222 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_221, True)
            value_223 = value_222
            if not value_223:
                break
            try:
                value_224 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "item", False, True)
                local_t2p_l1514_fb6db232c5_224 = value_224
                value_226 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "optional", False, True)
                local_t2p_l1515_03dadc0f6a_226 = value_226
                value_228 = local_t2p_l1514_fb6db232c5_224
                value_229 = local_t2p_l1492_348720cefc_10
                value_230 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_229, True)
                value_231 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_230, "items", True)
                value_232 = local_t2p_l1497_9cb091352b_20
                value_233 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_232, True)
                value_234 = 1.0
                value_235 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_234,))
                value_236 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsSubtract_370274____164f16eac9(state, value_233, value_235, True)
                value_237 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsGetKey_358758____d3e7ff3efc(state, value_231, value_236, True)
                value_238 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_228, value_237, True)
                value_239 = local_t2p_l1515_03dadc0f6a_226
                value_240 = local_t2p_l1488_22110936e9_4
                value_241 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_240, "io", True)
                value_242 = "input"
                value_243 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_242,))
                value_244 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_241, value_243, True)
                value_245 = value_244
                value_246 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_245,))
                value_247 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_246, True)
                if value_247:
                    def value_249():
                        def invoke(argument0, argument1, argument2, argument3):
                            return unit_b4c1e60142c7.fn____npm_cache_packages_e149b34141797f1bdf_bd6fe2e23d(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                        def clone():
                            return value_249()
                        return _Function(unit_b4c1e60142c7.fn____npm_cache_packages_e149b34141797f1bdf_bd6fe2e23d, invoke, clone, state._function_code(unit_b4c1e60142c7.fn____npm_cache_packages_e149b34141797f1bdf_bd6fe2e23d), (state, ))
                    value_250 = value_249()
                    value_251 = unit_73e301235121.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_4417b5a705(state, "___npm_cache_packages_e149b34141797f1bdf7181e56e30667a353ec3e85b0e7585c78692f24071ee73c11dc3b64aa3dba401bcb276dd83e5ec7b8a5179f47df2182316020c088fd484_package_v4_core_json_schema_processors_js:15374", "inputOptin", 1.0, "function inputOptin(schema) {\n    const def = schema._zod.def;\n    if (def.type === \"pipe\" && def.in._zod.traits.has(\"$ZodTransform\")) {\n        return inputOptin(def.out);\n    }\n    if (def.type === \"catch\") {\n        return inputOptin(def.innerType);\n    }\n    return schema._zod.optin;\n}", True, True, value_250, True)
                    value_252 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                    value_253 = local_t2p_l1514_fb6db232c5_224
                    value_254 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_253, True)
                    value_255 = _Cell(value_254)
                    value_256 = _Vector([value_255], 1)
                    local_t2p_l1516_06f61a9aa2_256 = _Cell(value_256)
                    value_258 = local_t2p_l1516_06f61a9aa2_256
                    value_259 = value_258
                    value_260 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_251, value_252, value_259, "inputOptin", True, True)
                    value_261 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "undefined", True, True)
                    value_262 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_260, value_261, True)
                    value_263 = not (value_262)
                    value_264 = value_263
                    value_265 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_264,))
                    value_248 = value_265
                else:
                    value_266 = local_t2p_l1514_fb6db232c5_224
                    value_267 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_266, True)
                    value_268 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_267, "_zod", True)
                    value_269 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_268, "optout", True)
                    value_270 = "optional"
                    value_271 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_270,))
                    value_272 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_269, value_271, True)
                    value_273 = value_272
                    value_274 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_273,))
                    value_248 = value_274
                value_275 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_239, value_248, True)
                value_276 = local_t2p_l1515_03dadc0f6a_226
                value_277 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_276, True)
                value_278 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_277, True)
                value_279 = not (value_278)
                value_280 = value_279
                value_281 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_280,))
                value_282 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_281, True)
                if value_282:
                    raise _Break()
                else:
                    pass
                value_283 = local_t2p_l1497_9cb091352b_20
                value_284 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_283, "minItems", True)
                value_285 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsToNumeric_156369____e775d3e885(state, value_284, True)
                local_t2p_l1517_e1e7112b94_285 = value_285
                value_287 = local_t2p_l1517_e1e7112b94_285
                value_288 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsNumericStep_157564____6ce8b6abcb(state, value_287, -1.0, True)
                local_t2p_l1518_a18278d261_288 = value_288
                value_290 = local_t2p_l1497_9cb091352b_20
                value_291 = local_t2p_l1518_a18278d261_288
                value_292 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_290, value_291, True)
                value_293 = local_t2p_l1517_e1e7112b94_285
                value_294 = value_293
            except _Continue:
                pass
            except _Break:
                break
            try:
                pass
            except _Continue:
                continue
            except _Break:
                break
        value_295 = local_t2p_l1498_b2674d39a4_22
        value_296 = local_t2p_l1492_348720cefc_10
        value_297 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_296, True)
        value_298 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_297, "items", True)
        value_299 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_298, "length", True)
        value_300 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_295, value_299, True)
        value_301 = local_t2p_l1499_42784488eb_24
        value_302 = local_t2p_l1492_348720cefc_10
        value_303 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_302, True)
        value_304 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_303, "rest", True)
        value_305 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_304, True)
        value_306 = not (value_305)
        value_307 = value_306
        value_308 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_307,))
        value_309 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_301, value_308, True)
        value_310 = local_t2p_l1488_22110936e9_4
        value_311 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_310, "target", True)
        value_312 = "draft-2020-12"
        value_313 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_312,))
        value_314 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_311, value_313, True)
        value_315 = value_314
        value_316 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_315,))
        value_317 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_316, True)
        if value_317:
            value_318 = local_t2p_l1491_dd7adf9f24_8
            value_319 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_318, True)
            local_t2p_l1519_3a6d5b8c39_319 = value_319
            value_321 = "prefixItems"
            value_322 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_321,))
            local_t2p_l1520_c39725d8eb_322 = value_322
            value_324 = local_t2p_l1495_4f1b626b35_16
            value_325 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_324, True)
            local_t2p_l1521_01997123cb_325 = value_325
            value_327 = local_t2p_l1519_3a6d5b8c39_319
            value_328 = local_t2p_l1520_c39725d8eb_322
            value_329 = local_t2p_l1521_01997123cb_325
            value_330 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSetKeyMode_354490____2404afdcf5(state, value_327, value_328, value_329, True, True)
            value_331 = local_t2p_l1521_01997123cb_325
            value_332 = value_331
            value_333 = value_332
            value_334 = local_t2p_l1499_42784488eb_24
            value_335 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_334, True)
            value_336 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_335, True)
            if value_336:
                value_337 = local_t2p_l1491_dd7adf9f24_8
                value_338 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_337, True)
                local_t2p_l1522_212f692a1a_338 = value_338
                value_340 = "items"
                value_341 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_340,))
                local_t2p_l1523_60ece38d42_341 = value_341
                value_343 = False
                value_344 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_343,))
                local_t2p_l1524_0d5aecad37_344 = value_344
                value_346 = local_t2p_l1522_212f692a1a_338
                value_347 = local_t2p_l1523_60ece38d42_341
                value_348 = local_t2p_l1524_0d5aecad37_344
                value_349 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSetKeyMode_354490____2404afdcf5(state, value_346, value_347, value_348, True, True)
                value_350 = local_t2p_l1524_0d5aecad37_344
                value_351 = value_350
                value_352 = value_351
            else:
                value_353 = local_t2p_l1496_8947c97303_18
                value_354 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_353, True)
                value_355 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_354, True)
                if value_355:
                    value_356 = local_t2p_l1491_dd7adf9f24_8
                    value_357 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_356, True)
                    local_t2p_l1525_6ce5f32d6a_357 = value_357
                    value_359 = "items"
                    value_360 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_359,))
                    local_t2p_l1526_ae5860fdbb_360 = value_360
                    value_362 = local_t2p_l1496_8947c97303_18
                    value_363 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_362, True)
                    local_t2p_l1527_b5c3df7bb0_363 = value_363
                    value_365 = local_t2p_l1525_6ce5f32d6a_357
                    value_366 = local_t2p_l1526_ae5860fdbb_360
                    value_367 = local_t2p_l1527_b5c3df7bb0_363
                    value_368 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSetKeyMode_354490____2404afdcf5(state, value_365, value_366, value_367, True, True)
                    value_369 = local_t2p_l1527_b5c3df7bb0_363
                    value_370 = value_369
                    value_371 = value_370
                else:
                    pass
            value_372 = local_t2p_l1497_9cb091352b_20
            value_373 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_372, True)
            value_374 = 0.0
            value_375 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_374,))
            value_376 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsRelational_371362____bcab9ade95(state, value_373, value_375, "Gt", True)
            value_377 = value_376
            value_378 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_377,))
            value_379 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_378, True)
            if value_379:
                value_380 = local_t2p_l1491_dd7adf9f24_8
                value_381 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_380, True)
                local_t2p_l1528_573427bb05_381 = value_381
                value_383 = "minItems"
                value_384 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_383,))
                local_t2p_l1529_2cdfe32e2a_384 = value_384
                value_386 = local_t2p_l1497_9cb091352b_20
                value_387 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_386, True)
                local_t2p_l1530_bff00b1b89_387 = value_387
                value_389 = local_t2p_l1528_573427bb05_381
                value_390 = local_t2p_l1529_2cdfe32e2a_384
                value_391 = local_t2p_l1530_bff00b1b89_387
                value_392 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSetKeyMode_354490____2404afdcf5(state, value_389, value_390, value_391, True, True)
                value_393 = local_t2p_l1530_bff00b1b89_387
                value_394 = value_393
                value_395 = value_394
            else:
                pass
            value_396 = local_t2p_l1499_42784488eb_24
            value_397 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_396, True)
            value_398 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_397, True)
            if value_398:
                value_399 = local_t2p_l1491_dd7adf9f24_8
                value_400 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_399, True)
                local_t2p_l1531_b5bcb4915c_400 = value_400
                value_402 = "maxItems"
                value_403 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_402,))
                local_t2p_l1532_3de3f6f628_403 = value_403
                value_405 = local_t2p_l1498_b2674d39a4_22
                value_406 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_405, True)
                local_t2p_l1533_4e7cc570f9_406 = value_406
                value_408 = local_t2p_l1531_b5bcb4915c_400
                value_409 = local_t2p_l1532_3de3f6f628_403
                value_410 = local_t2p_l1533_4e7cc570f9_406
                value_411 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSetKeyMode_354490____2404afdcf5(state, value_408, value_409, value_410, True, True)
                value_412 = local_t2p_l1533_4e7cc570f9_406
                value_413 = value_412
                value_414 = value_413
            else:
                pass
        else:
            value_415 = local_t2p_l1488_22110936e9_4
            value_416 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_415, "target", True)
            value_417 = "openapi-3.0"
            value_418 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_417,))
            value_419 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_416, value_418, True)
            value_420 = value_419
            value_421 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_420,))
            value_422 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_421, True)
            if value_422:
                value_423 = local_t2p_l1491_dd7adf9f24_8
                value_424 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_423, True)
                local_t2p_l1534_2f0126af09_424 = value_424
                value_426 = "items"
                value_427 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_426,))
                local_t2p_l1535_5856fc5108_427 = value_427
                value_429 = unit_232313f05355.fn_t2p_rt_core_ts_jsObjectNew_21134____b62172c965(state)
                local_t2p_l1536_d8bb7059b9_429 = value_429
                value_431 = local_t2p_l1536_d8bb7059b9_429
                value_432 = local_t2p_l1495_4f1b626b35_16
                value_433 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_432, True)
                value_434 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_431, "anyOf", value_433, True)
                value_435 = local_t2p_l1536_d8bb7059b9_429
                value_436 = value_435
                local_t2p_l1537_806582c30e_436 = value_436
                value_438 = local_t2p_l1534_2f0126af09_424
                value_439 = local_t2p_l1535_5856fc5108_427
                value_440 = local_t2p_l1537_806582c30e_436
                value_441 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSetKeyMode_354490____2404afdcf5(state, value_438, value_439, value_440, True, True)
                value_442 = local_t2p_l1537_806582c30e_436
                value_443 = value_442
                value_444 = value_443
                value_445 = local_t2p_l1496_8947c97303_18
                value_446 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_445, True)
                value_447 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_446, True)
                if value_447:
                    value_448 = local_t2p_l1491_dd7adf9f24_8
                    value_449 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_448, True)
                    value_450 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_449, "items", True)
                    value_451 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_450, "anyOf", True)
                    local_t2p_l1538_ad9b9c5e2f_451 = value_451
                    value_453 = local_t2p_l1538_ad9b9c5e2f_451
                    value_454 = "push"
                    value_455 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_454,))
                    value_456 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_453, value_455, True)
                    local_t2p_l1539_13f4ece946_456 = value_456
                    value_458 = local_t2p_l1538_ad9b9c5e2f_451
                    value_459 = local_t2p_l1539_13f4ece946_456
                    value_460 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_458, value_459, True)
                    local_t2p_l1540_6320537a83_460 = value_460
                    value_462 = local_t2p_l1540_6320537a83_460
                    value_463 = local_t2p_l1538_ad9b9c5e2f_451
                    value_464 = local_t2p_l1539_13f4ece946_456
                    value_465 = local_t2p_l1496_8947c97303_18
                    value_466 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_465, True)
                    value_467 = _Cell(value_466)
                    value_468 = _Vector([value_467], 1)
                    local_t2p_l1541_ba1e5be0e1_468 = _Cell(value_468)
                    value_470 = local_t2p_l1541_ba1e5be0e1_468
                    value_471 = value_470
                    value_472 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_462, value_463, value_464, value_471, True)
                    value_473 = value_472
                else:
                    pass
                value_474 = local_t2p_l1497_9cb091352b_20
                value_475 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_474, True)
                value_476 = 0.0
                value_477 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_476,))
                value_478 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsRelational_371362____bcab9ade95(state, value_475, value_477, "Gt", True)
                value_479 = value_478
                value_480 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_479,))
                value_481 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_480, True)
                if value_481:
                    value_482 = local_t2p_l1491_dd7adf9f24_8
                    value_483 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_482, True)
                    local_t2p_l1542_f50184dca6_483 = value_483
                    value_485 = "minItems"
                    value_486 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_485,))
                    local_t2p_l1543_5841177602_486 = value_486
                    value_488 = local_t2p_l1497_9cb091352b_20
                    value_489 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_488, True)
                    local_t2p_l1544_fd520a9449_489 = value_489
                    value_491 = local_t2p_l1542_f50184dca6_483
                    value_492 = local_t2p_l1543_5841177602_486
                    value_493 = local_t2p_l1544_fd520a9449_489
                    value_494 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSetKeyMode_354490____2404afdcf5(state, value_491, value_492, value_493, True, True)
                    value_495 = local_t2p_l1544_fd520a9449_489
                    value_496 = value_495
                    value_497 = value_496
                else:
                    pass
                value_498 = local_t2p_l1499_42784488eb_24
                value_499 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_498, True)
                value_500 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_499, True)
                if value_500:
                    value_501 = local_t2p_l1491_dd7adf9f24_8
                    value_502 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_501, True)
                    local_t2p_l1545_5900c977cb_502 = value_502
                    value_504 = "maxItems"
                    value_505 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_504,))
                    local_t2p_l1546_4e29da307b_505 = value_505
                    value_507 = local_t2p_l1498_b2674d39a4_22
                    value_508 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_507, True)
                    local_t2p_l1547_fc82b9e6d7_508 = value_508
                    value_510 = local_t2p_l1545_5900c977cb_502
                    value_511 = local_t2p_l1546_4e29da307b_505
                    value_512 = local_t2p_l1547_fc82b9e6d7_508
                    value_513 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSetKeyMode_354490____2404afdcf5(state, value_510, value_511, value_512, True, True)
                    value_514 = local_t2p_l1547_fc82b9e6d7_508
                    value_515 = value_514
                    value_516 = value_515
                else:
                    pass
            else:
                value_517 = local_t2p_l1491_dd7adf9f24_8
                value_518 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_517, True)
                local_t2p_l1548_6a253081ef_518 = value_518
                value_520 = "items"
                value_521 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_520,))
                local_t2p_l1549_3e30524fd5_521 = value_521
                value_523 = local_t2p_l1495_4f1b626b35_16
                value_524 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_523, True)
                local_t2p_l1550_3ce6083f5f_524 = value_524
                value_526 = local_t2p_l1548_6a253081ef_518
                value_527 = local_t2p_l1549_3e30524fd5_521
                value_528 = local_t2p_l1550_3ce6083f5f_524
                value_529 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSetKeyMode_354490____2404afdcf5(state, value_526, value_527, value_528, True, True)
                value_530 = local_t2p_l1550_3ce6083f5f_524
                value_531 = value_530
                value_532 = value_531
                value_533 = local_t2p_l1499_42784488eb_24
                value_534 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_533, True)
                value_535 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_534, True)
                if value_535:
                    value_536 = local_t2p_l1491_dd7adf9f24_8
                    value_537 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_536, True)
                    local_t2p_l1551_ca47dee3aa_537 = value_537
                    value_539 = "additionalItems"
                    value_540 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_539,))
                    local_t2p_l1552_aea2c7e525_540 = value_540
                    value_542 = False
                    value_543 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_542,))
                    local_t2p_l1553_65593a3de1_543 = value_543
                    value_545 = local_t2p_l1551_ca47dee3aa_537
                    value_546 = local_t2p_l1552_aea2c7e525_540
                    value_547 = local_t2p_l1553_65593a3de1_543
                    value_548 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSetKeyMode_354490____2404afdcf5(state, value_545, value_546, value_547, True, True)
                    value_549 = local_t2p_l1553_65593a3de1_543
                    value_550 = value_549
                    value_551 = value_550
                else:
                    value_552 = local_t2p_l1496_8947c97303_18
                    value_553 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_552, True)
                    value_554 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_553, True)
                    if value_554:
                        value_555 = local_t2p_l1491_dd7adf9f24_8
                        value_556 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_555, True)
                        local_t2p_l1554_cf2f9aaa97_556 = value_556
                        value_558 = "additionalItems"
                        value_559 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_558,))
                        local_t2p_l1555_c640b6518d_559 = value_559
                        value_561 = local_t2p_l1496_8947c97303_18
                        value_562 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_561, True)
                        local_t2p_l1556_7a531d00b9_562 = value_562
                        value_564 = local_t2p_l1554_cf2f9aaa97_556
                        value_565 = local_t2p_l1555_c640b6518d_559
                        value_566 = local_t2p_l1556_7a531d00b9_562
                        value_567 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSetKeyMode_354490____2404afdcf5(state, value_564, value_565, value_566, True, True)
                        value_568 = local_t2p_l1556_7a531d00b9_562
                        value_569 = value_568
                        value_570 = value_569
                    else:
                        pass
                value_571 = local_t2p_l1497_9cb091352b_20
                value_572 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_571, True)
                value_573 = 0.0
                value_574 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_573,))
                value_575 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsRelational_371362____bcab9ade95(state, value_572, value_574, "Gt", True)
                value_576 = value_575
                value_577 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_576,))
                value_578 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_577, True)
                if value_578:
                    value_579 = local_t2p_l1491_dd7adf9f24_8
                    value_580 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_579, True)
                    local_t2p_l1557_d39b357e03_580 = value_580
                    value_582 = "minItems"
                    value_583 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_582,))
                    local_t2p_l1558_54aa10e485_583 = value_583
                    value_585 = local_t2p_l1497_9cb091352b_20
                    value_586 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_585, True)
                    local_t2p_l1559_4bd30f882e_586 = value_586
                    value_588 = local_t2p_l1557_d39b357e03_580
                    value_589 = local_t2p_l1558_54aa10e485_583
                    value_590 = local_t2p_l1559_4bd30f882e_586
                    value_591 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSetKeyMode_354490____2404afdcf5(state, value_588, value_589, value_590, True, True)
                    value_592 = local_t2p_l1559_4bd30f882e_586
                    value_593 = value_592
                    value_594 = value_593
                else:
                    pass
                value_595 = local_t2p_l1499_42784488eb_24
                value_596 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_595, True)
                value_597 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_596, True)
                if value_597:
                    value_598 = local_t2p_l1491_dd7adf9f24_8
                    value_599 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_598, True)
                    local_t2p_l1560_43509ccb20_599 = value_599
                    value_601 = "maxItems"
                    value_602 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_601,))
                    local_t2p_l1561_edcb7472f4_602 = value_602
                    value_604 = local_t2p_l1498_b2674d39a4_22
                    value_605 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_604, True)
                    local_t2p_l1562_371ed14b4b_605 = value_605
                    value_607 = local_t2p_l1560_43509ccb20_599
                    value_608 = local_t2p_l1561_edcb7472f4_602
                    value_609 = local_t2p_l1562_371ed14b4b_605
                    value_610 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSetKeyMode_354490____2404afdcf5(state, value_607, value_608, value_609, True, True)
                    value_611 = local_t2p_l1562_371ed14b4b_605
                    value_612 = value_611
                    value_613 = value_612
                else:
                    pass
        def value_614():
            def invoke(argument0, argument1, argument2, argument3):
                return unit_78b5434cbb1f.fn____npm_cache_packages_e149b34141797f1bdf_31ef8f9a40(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
            def clone():
                return value_614()
            return _Function(unit_78b5434cbb1f.fn____npm_cache_packages_e149b34141797f1bdf_31ef8f9a40, invoke, clone, state._function_code(unit_78b5434cbb1f.fn____npm_cache_packages_e149b34141797f1bdf_31ef8f9a40), (state, ))
        value_615 = value_614()
        value_616 = unit_73e301235121.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_4417b5a705(state, "___npm_cache_packages_e149b34141797f1bdf7181e56e30667a353ec3e85b0e7585c78692f24071ee73c11dc3b64aa3dba401bcb276dd83e5ec7b8a5179f47df2182316020c088fd484_package_v4_core_json_schema_processors_js:2786", "aggregateChecks", 1.0, "function aggregateChecks(schema) {\n    const agg = {};\n    const def = schema._zod.def;\n    // a format schema is its own first check, same rule as $ZodType init\n    const list = schema._zod.traits.has(\"$ZodCheck\")\n        ? [schema, ...(def.checks ?? [])]\n        : (def.checks ?? []);\n    for (const ch of list)\n        contributors[ch._zod.def.check]?.(agg, ch._zod.def);\n    // reconcile with the bag so third-party onattach contributions still land; first-party residue is never tighter than the fold, so merging it back is idempotent for one and additive for the other\n    const bag = schema._zod.bag;\n    if (bag.minimum !== undefined)\n        narrowMin(agg, \"minimum\", bag.minimum);\n    if (bag.exclusiveMinimum !== undefined)\n        narrowMin(agg, \"exclusiveMinimum\", bag.exclusiveMinimum);\n    if (bag.maximum !== undefined)\n        narrowMax(agg, \"maximum\", bag.maximum);\n    if (bag.exclusiveMaximum !== undefined)\n        narrowMax(agg, \"exclusiveMaximum\", bag.exclusiveMaximum);\n    if (bag.multipleOf !== undefined)\n        addDivisor(agg, bag.multipleOf);\n    if (bag.format !== undefined) {\n        agg.format ?? (agg.format = bag.format);\n        if (bag.format.includes(\"int\"))\n            agg.isInt = true;\n    }\n    if (bag.mime)\n        intersectMime(agg, bag.mime);\n    for (const pattern of bag.patterns ?? [])\n        addPattern(agg, pattern);\n    return agg;\n}", True, True, value_615, True)
        value_617 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_618 = local_t2p_l1487_b1015d86fd_3
        value_619 = _Cell(value_618)
        value_620 = _Vector([value_619], 1)
        local_t2p_l1563_0b31a137e5_620 = _Cell(value_620)
        value_622 = local_t2p_l1563_0b31a137e5_620
        value_623 = value_622
        value_624 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_616, value_617, value_623, "aggregateChecks", True, True)
        value_625 = unit_73e301235121.fn_t2p_rt_core_ts_jsDestructurable_400083___7dbb4cf19b(state, value_624, True)
        local_t2p_l1564_e5776ec7dd_625 = value_625
        value_627 = local_t2p_l1500_256fbf4309_26
        value_628 = local_t2p_l1564_e5776ec7dd_625
        value_629 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_628, "minimum", True)
        value_630 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_627, value_629, True)
        value_631 = local_t2p_l1501_29f929da22_28
        value_632 = local_t2p_l1564_e5776ec7dd_625
        value_633 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_632, "maximum", True)
        value_634 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_631, value_633, True)
        value_635 = local_t2p_l1500_256fbf4309_26
        value_636 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_635, True)
        value_637 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsTypeof_133334____fcc7812e26(state, value_636, True)
        value_638 = value_637
        value_639 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_638,))
        value_640 = "number"
        value_641 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_640,))
        value_642 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_639, value_641, True)
        value_643 = value_642
        value_644 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_643,))
        value_645 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_644, True)
        if value_645:
            value_646 = local_t2p_l1491_dd7adf9f24_8
            value_647 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_646, True)
            local_t2p_l1565_1c867710b4_647 = value_647
            value_649 = "minItems"
            value_650 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_649,))
            local_t2p_l1566_95039040d1_650 = value_650
            value_652 = local_t2p_l1500_256fbf4309_26
            value_653 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_652, True)
            local_t2p_l1567_78e24b75a8_653 = value_653
            value_655 = local_t2p_l1565_1c867710b4_647
            value_656 = local_t2p_l1566_95039040d1_650
            value_657 = local_t2p_l1567_78e24b75a8_653
            value_658 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSetKeyMode_354490____2404afdcf5(state, value_655, value_656, value_657, True, True)
            value_659 = local_t2p_l1567_78e24b75a8_653
            value_660 = value_659
            value_661 = value_660
        else:
            pass
        value_662 = local_t2p_l1501_29f929da22_28
        value_663 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_662, True)
        value_664 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsTypeof_133334____fcc7812e26(state, value_663, True)
        value_665 = value_664
        value_666 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_665,))
        value_667 = "number"
        value_668 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_667,))
        value_669 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_666, value_668, True)
        value_670 = value_669
        value_671 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_670,))
        value_672 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_671, True)
        if value_672:
            value_673 = local_t2p_l1491_dd7adf9f24_8
            value_674 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_673, True)
            local_t2p_l1568_1f96886123_674 = value_674
            value_676 = "maxItems"
            value_677 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_676,))
            local_t2p_l1569_796877d639_677 = value_677
            value_679 = local_t2p_l1501_29f929da22_28
            value_680 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_679, True)
            local_t2p_l1570_7c3e50e5c3_680 = value_680
            value_682 = local_t2p_l1568_1f96886123_674
            value_683 = local_t2p_l1569_796877d639_677
            value_684 = local_t2p_l1570_7c3e50e5c3_680
            value_685 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSetKeyMode_354490____2404afdcf5(state, value_682, value_683, value_684, True, True)
            value_686 = local_t2p_l1570_7c3e50e5c3_680
            value_687 = value_686
            value_688 = value_687
        else:
            pass
        value_689 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_689
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_eaa76b9981 = False
def fn____npm_cache_packages_e149b34141797f1bdf_eaa76b9981(state, local_t2p_l1612_1332455529_0, local_t2p_l1613_74a1aac59d_1, local_t2p_l1614_dc3e676bc8_2, local_t2p_l1615_5019fb7d16_3, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_eaa76b9981"
    if not _by_value:
        local_t2p_l1615_5019fb7d16_3 = local_t2p_l1615_5019fb7d16_3._value if not local_t2p_l1615_5019fb7d16_3._state else local_t2p_l1615_5019fb7d16_3.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_eaa76b9981, unit_c5fed1039dd5, unit_d79bc5f7d0bd, unit_eb829ee37b31
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_eaa76b9981:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_eaa76b9981 = True
    try:
        value_5 = local_t2p_l1615_5019fb7d16_3
        value_6 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsTypeof_133334____fcc7812e26(state, value_5, True)
        value_7 = value_6
        value_8 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_7,))
        value_9 = "number"
        value_10 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_9,))
        value_11 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_8, value_10, True)
        value_12 = value_11
        value_13 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_12,))
        return value_13
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_8e65415169 = False
def fn____npm_cache_packages_e149b34141797f1bdf_8e65415169(state, local_t2p_l1826_6cd1953177_0, local_t2p_l1827_f7662526a7_1, local_t2p_l1828_cf725f22ef_2, local_t2p_l1829_2c9532b21a_3, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_8e65415169"
    if not _by_value:
        local_t2p_l1826_6cd1953177_0 = local_t2p_l1826_6cd1953177_0._value if not local_t2p_l1826_6cd1953177_0._state else local_t2p_l1826_6cd1953177_0.get()
        local_t2p_l1827_f7662526a7_1 = local_t2p_l1827_f7662526a7_1._value if not local_t2p_l1827_f7662526a7_1._state else local_t2p_l1827_f7662526a7_1.get()
        local_t2p_l1829_2c9532b21a_3 = local_t2p_l1829_2c9532b21a_3._value if not local_t2p_l1829_2c9532b21a_3._state else local_t2p_l1829_2c9532b21a_3.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_8e65415169, unit_51fda80c043a, unit_f0724bffc3ee
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_8e65415169:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_npm_zod.units.v4.core.json_schema_processors_4f9652e92f.functions import part_a as unit_f0724bffc3ee
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_8e65415169 = True
    try:
        value_5 = local_t2p_l1829_2c9532b21a_3
        value_6 = _Cell(value_5)
        value_7 = local_t2p_l1826_6cd1953177_0
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l1827_f7662526a7_1
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l1829_2c9532b21a_3
        value_12 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_11, 0.0, True)
        value_13 = local_t2p_l1829_2c9532b21a_3
        value_14 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_13, 1.0, True)
        value_15 = local_t2p_l1829_2c9532b21a_3
        value_16 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_15, 2.0, True)
        value_17 = local_t2p_l1829_2c9532b21a_3
        value_18 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_17, 3.0, True)
        value_19 = unit_f0724bffc3ee.fn____npm_cache_packages_e149b34141797f1bdf_09b7858ca8(state, value_6, value_8, value_10, value_12, value_14, value_16, value_18, True)
        return value_19
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_d093b434dc = False
def fn____npm_cache_packages_e149b34141797f1bdf_d093b434dc(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_d093b434dc"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_d093b434dc, unit_0ff292b212bb
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_d093b434dc:
        from pcc_npm_zod.units.v4.core import json_schema_processors_4f9652e92f as unit_0ff292b212bb
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_d093b434dc = True
    _leaf_result = None
    value_1 = state.global____npm_cache_packages_e149b34141797f1bdf_37ab14420b
    value_1 = value_1._value if not value_1._state else value_1.get()
    _leaf_result = value_1
    return _leaf_result

_linked_fn____npm_cache_packages_e149b34141797f1bdf_0573c3a8cb = False
def fn____npm_cache_packages_e149b34141797f1bdf_0573c3a8cb(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_0573c3a8cb"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_0573c3a8cb, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_0573c3a8cb:
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_0573c3a8cb = True
    try:
        value_1 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "enumProcessor", False, True)
        return value_1
        return None
    except _Return as returned:
        return returned.value
