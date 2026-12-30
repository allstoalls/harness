# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_npm_zod._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _leave, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_npm_zod import _values as _storage
_linked_fn____npm_cache_packages_e149b34141797f1bdf_dc051ed4b7 = False
def fn____npm_cache_packages_e149b34141797f1bdf_dc051ed4b7(state, local_t2p_l485_5c45851d91_0, local_t2p_l486_cac44bebe9_1, local_t2p_l487_b0a398fc1c_2, local_t2p_l488_78b76163f2_3, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_dc051ed4b7"
    if not _by_value:
        local_t2p_l485_5c45851d91_0 = local_t2p_l485_5c45851d91_0._value if not local_t2p_l485_5c45851d91_0._state else local_t2p_l485_5c45851d91_0.get()
        local_t2p_l486_cac44bebe9_1 = local_t2p_l486_cac44bebe9_1._value if not local_t2p_l486_cac44bebe9_1._state else local_t2p_l486_cac44bebe9_1.get()
        local_t2p_l488_78b76163f2_3 = local_t2p_l488_78b76163f2_3._value if not local_t2p_l488_78b76163f2_3._state else local_t2p_l488_78b76163f2_3.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_dc051ed4b7, unit_4e5bc0a3c5c9, unit_51fda80c043a
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_dc051ed4b7:
        from pcc_npm_zod.units.v4.core.json_schema_processors_4f9652e92f.functions import part_2 as unit_4e5bc0a3c5c9
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_dc051ed4b7 = True
    try:
        value_5 = local_t2p_l488_78b76163f2_3
        value_6 = _Cell(value_5)
        value_7 = local_t2p_l485_5c45851d91_0
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l486_cac44bebe9_1
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l488_78b76163f2_3
        value_12 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_11, 0.0, True)
        value_13 = local_t2p_l488_78b76163f2_3
        value_14 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_13, 1.0, True)
        value_15 = unit_4e5bc0a3c5c9.fn____npm_cache_packages_e149b34141797f1bdf_aa46fb8218(state, value_6, value_8, value_10, value_12, value_14, True)
        return value_15
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_a554b8804d = False
def fn____npm_cache_packages_e149b34141797f1bdf_a554b8804d(state, local_t2p_l812_8be75d12a9_0, local_t2p_l813_c80be2be52_1, local_t2p_l814_96e50a172b_2, local_t2p_l815_2b5c5f8886_3, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_a554b8804d"
    if not _by_value:
        local_t2p_l812_8be75d12a9_0 = local_t2p_l812_8be75d12a9_0._value if not local_t2p_l812_8be75d12a9_0._state else local_t2p_l812_8be75d12a9_0.get()
        local_t2p_l813_c80be2be52_1 = local_t2p_l813_c80be2be52_1._value if not local_t2p_l813_c80be2be52_1._state else local_t2p_l813_c80be2be52_1.get()
        local_t2p_l815_2b5c5f8886_3 = local_t2p_l815_2b5c5f8886_3._value if not local_t2p_l815_2b5c5f8886_3._state else local_t2p_l815_2b5c5f8886_3.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_a554b8804d, unit_2e1e15b8e991, unit_51fda80c043a
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_a554b8804d:
        from pcc_npm_zod.units.v4.core.json_schema_processors_4f9652e92f.functions import part_6 as unit_2e1e15b8e991
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_a554b8804d = True
    try:
        value_5 = local_t2p_l815_2b5c5f8886_3
        value_6 = _Cell(value_5)
        value_7 = local_t2p_l812_8be75d12a9_0
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l813_c80be2be52_1
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l815_2b5c5f8886_3
        value_12 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_11, 0.0, True)
        value_13 = local_t2p_l815_2b5c5f8886_3
        value_14 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_13, 1.0, True)
        value_15 = local_t2p_l815_2b5c5f8886_3
        value_16 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_15, 2.0, True)
        value_17 = local_t2p_l815_2b5c5f8886_3
        value_18 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_17, 3.0, True)
        value_19 = unit_2e1e15b8e991.fn____npm_cache_packages_e149b34141797f1bdf_fa446714de(state, value_6, value_8, value_10, value_12, value_14, value_16, value_18, True)
        return value_19
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_aa2bdc4a36 = False
def fn____npm_cache_packages_e149b34141797f1bdf_aa2bdc4a36(state, local_t2p_l826_eb84f48600_0, local_t2p_l827_cb9fe9de61_1, local_t2p_l828_23cbb029ff_2, local_t2p_l829_99e41982d7_3, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_aa2bdc4a36"
    if not _by_value:
        local_t2p_l826_eb84f48600_0 = local_t2p_l826_eb84f48600_0._value if not local_t2p_l826_eb84f48600_0._state else local_t2p_l826_eb84f48600_0.get()
        local_t2p_l827_cb9fe9de61_1 = local_t2p_l827_cb9fe9de61_1._value if not local_t2p_l827_cb9fe9de61_1._state else local_t2p_l827_cb9fe9de61_1.get()
        local_t2p_l829_99e41982d7_3 = local_t2p_l829_99e41982d7_3._value if not local_t2p_l829_99e41982d7_3._state else local_t2p_l829_99e41982d7_3.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_aa2bdc4a36, unit_51fda80c043a, unit_c1e6fe15c088
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_aa2bdc4a36:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_npm_zod.units.v4.core.json_schema_processors_4f9652e92f.functions import part_1 as unit_c1e6fe15c088
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_aa2bdc4a36 = True
    try:
        value_5 = local_t2p_l829_99e41982d7_3
        value_6 = _Cell(value_5)
        value_7 = local_t2p_l826_eb84f48600_0
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l827_cb9fe9de61_1
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l829_99e41982d7_3
        value_12 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_11, 0.0, True)
        value_13 = _Cell(value_12)
        value_14 = local_t2p_l829_99e41982d7_3
        value_15 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_14, 1.0, True)
        value_16 = _Cell(value_15)
        value_17 = local_t2p_l829_99e41982d7_3
        value_18 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_17, 2.0, True)
        value_19 = local_t2p_l829_99e41982d7_3
        value_20 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_19, 3.0, True)
        value_21 = _Cell(value_20)
        value_22 = unit_c1e6fe15c088.fn____npm_cache_packages_e149b34141797f1bdf_ee7f064bdc(state, value_6, value_8, value_10, value_13, value_16, value_18, value_21, True)
        return value_22
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_979fb7dc2c = False
def fn____npm_cache_packages_e149b34141797f1bdf_979fb7dc2c(state, local_t2p_l886_1e2d09f06c_0, local_t2p_l887_cde8f3ad78_1, local_t2p_l888_2e85d73c00_2, local_t2p_l889_49782b2e23_3, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_979fb7dc2c"
    if not _by_value:
        local_t2p_l886_1e2d09f06c_0 = local_t2p_l886_1e2d09f06c_0._value if not local_t2p_l886_1e2d09f06c_0._state else local_t2p_l886_1e2d09f06c_0.get()
        local_t2p_l887_cde8f3ad78_1 = local_t2p_l887_cde8f3ad78_1._value if not local_t2p_l887_cde8f3ad78_1._state else local_t2p_l887_cde8f3ad78_1.get()
        local_t2p_l889_49782b2e23_3 = local_t2p_l889_49782b2e23_3._value if not local_t2p_l889_49782b2e23_3._state else local_t2p_l889_49782b2e23_3.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_979fb7dc2c, unit_51fda80c043a, unit_f0724bffc3ee
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_979fb7dc2c:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_npm_zod.units.v4.core.json_schema_processors_4f9652e92f.functions import part_a as unit_f0724bffc3ee
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_979fb7dc2c = True
    try:
        value_5 = local_t2p_l889_49782b2e23_3
        value_6 = _Cell(value_5)
        value_7 = local_t2p_l886_1e2d09f06c_0
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l887_cde8f3ad78_1
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l889_49782b2e23_3
        value_12 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_11, 0.0, True)
        value_13 = local_t2p_l889_49782b2e23_3
        value_14 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_13, 1.0, True)
        value_15 = local_t2p_l889_49782b2e23_3
        value_16 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_15, 2.0, True)
        value_17 = local_t2p_l889_49782b2e23_3
        value_18 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_17, 3.0, True)
        value_19 = unit_f0724bffc3ee.fn____npm_cache_packages_e149b34141797f1bdf_7d00ce0416(state, value_6, value_8, value_10, value_12, value_14, value_16, value_18, True)
        return value_19
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_566e5f578f = False
def fn____npm_cache_packages_e149b34141797f1bdf_566e5f578f(state, local_t2p_l1119_a7f4635d43_0, local_t2p_l1120_c39107b961_1, local_t2p_l1121_bb05cbfa67_2, local_t2p_l1122_b3c1f89f72_3, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_566e5f578f"
    if not _by_value:
        local_t2p_l1119_a7f4635d43_0 = local_t2p_l1119_a7f4635d43_0._value if not local_t2p_l1119_a7f4635d43_0._state else local_t2p_l1119_a7f4635d43_0.get()
        local_t2p_l1120_c39107b961_1 = local_t2p_l1120_c39107b961_1._value if not local_t2p_l1120_c39107b961_1._state else local_t2p_l1120_c39107b961_1.get()
        local_t2p_l1122_b3c1f89f72_3 = local_t2p_l1122_b3c1f89f72_3._value if not local_t2p_l1122_b3c1f89f72_3._state else local_t2p_l1122_b3c1f89f72_3.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_566e5f578f, unit_2e1e15b8e991, unit_51fda80c043a
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_566e5f578f:
        from pcc_npm_zod.units.v4.core.json_schema_processors_4f9652e92f.functions import part_6 as unit_2e1e15b8e991
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_566e5f578f = True
    try:
        value_5 = local_t2p_l1122_b3c1f89f72_3
        value_6 = _Cell(value_5)
        value_7 = local_t2p_l1119_a7f4635d43_0
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l1120_c39107b961_1
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l1122_b3c1f89f72_3
        value_12 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_11, 0.0, True)
        value_13 = local_t2p_l1122_b3c1f89f72_3
        value_14 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_13, 1.0, True)
        value_15 = local_t2p_l1122_b3c1f89f72_3
        value_16 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_15, 2.0, True)
        value_17 = local_t2p_l1122_b3c1f89f72_3
        value_18 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_17, 3.0, True)
        value_19 = unit_2e1e15b8e991.fn____npm_cache_packages_e149b34141797f1bdf_033dc44d00(state, value_6, value_8, value_10, value_12, value_14, value_16, value_18, True)
        return value_19
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_6594143d72 = False
def fn____npm_cache_packages_e149b34141797f1bdf_6594143d72(state, local_t2p_l1224_64b0c2da61_0, local_t2p_l1225_5f46dc2204_1, local_t2p_l1226_e7e65226d2_2, local_t2p_l1227_ef2c531b43_3, local_t2p_l1228_8a8582b8d4_4, local_t2p_l1229_d26f282504_5, local_t2p_l1230_61b738fa33_6, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_6594143d72"
    if not _by_value:
        local_t2p_l1227_ef2c531b43_3 = local_t2p_l1227_ef2c531b43_3._value if not local_t2p_l1227_ef2c531b43_3._state else local_t2p_l1227_ef2c531b43_3.get()
        local_t2p_l1228_8a8582b8d4_4 = local_t2p_l1228_8a8582b8d4_4._value if not local_t2p_l1228_8a8582b8d4_4._state else local_t2p_l1228_8a8582b8d4_4.get()
        local_t2p_l1229_d26f282504_5 = local_t2p_l1229_d26f282504_5._value if not local_t2p_l1229_d26f282504_5._state else local_t2p_l1229_d26f282504_5.get()
        local_t2p_l1230_61b738fa33_6 = local_t2p_l1230_61b738fa33_6._value if not local_t2p_l1230_61b738fa33_6._state else local_t2p_l1230_61b738fa33_6.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_6594143d72, unit_1cd8e40752bf, unit_5f1acd6a945c, unit_978244ecfe9e, unit_d79bc5f7d0bd
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_6594143d72:
        from pcc_npm_zod.units.v4.core import to_json_schema_2660ebdc59 as unit_1cd8e40752bf
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_6594143d72 = True
    try:
        value_8 = state.global____npm_cache_packages_e149b34141797f1bdf_9f9ee1bdbc
        value_8 = value_8._value if not value_8._state else value_8.get()
        value_9 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleReadImp_0de124bd2a(state, value_8, "handleUnrepresentable", "handleUnrepresentable", True)
        value_10 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_11 = local_t2p_l1227_ef2c531b43_3
        value_12 = _Cell(value_11)
        value_13 = local_t2p_l1228_8a8582b8d4_4
        value_14 = _Cell(value_13)
        value_15 = local_t2p_l1229_d26f282504_5
        value_16 = _Cell(value_15)
        value_17 = local_t2p_l1230_61b738fa33_6
        value_18 = _Cell(value_17)
        value_19 = "Function types cannot be represented in JSON Schema"
        value_20 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_19,))
        value_21 = _Cell(value_20)
        value_22 = _Vector([value_12, value_14, value_16, value_18, value_21], 5)
        local_t2p_l1231_ab187d4a51_22 = _Cell(value_22)
        value_24 = local_t2p_l1231_ab187d4a51_22
        value_25 = value_24
        value_26 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_9, value_10, value_25, "handleUnrepresentable", True, True)
        value_27 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_27
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_fc876a5b70 = False
def fn____npm_cache_packages_e149b34141797f1bdf_fc876a5b70(state, local_t2p_l1830_6c6df83558_0, local_t2p_l1831_e26e602319_1, local_t2p_l1832_71b22adde8_2, local_t2p_l1833_9d67f16946_3, local_t2p_l1834_3aa752bfd6_4, local_t2p_l1835_90b486be38_5, local_t2p_l1836_728bf8f32b_6, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_fc876a5b70"
    if not _by_value:
        local_t2p_l1833_9d67f16946_3 = local_t2p_l1833_9d67f16946_3._value if not local_t2p_l1833_9d67f16946_3._state else local_t2p_l1833_9d67f16946_3.get()
        local_t2p_l1834_3aa752bfd6_4 = local_t2p_l1834_3aa752bfd6_4._value if not local_t2p_l1834_3aa752bfd6_4._state else local_t2p_l1834_3aa752bfd6_4.get()
        local_t2p_l1835_90b486be38_5 = local_t2p_l1835_90b486be38_5._value if not local_t2p_l1835_90b486be38_5._state else local_t2p_l1835_90b486be38_5.get()
        local_t2p_l1836_728bf8f32b_6 = local_t2p_l1836_728bf8f32b_6._value if not local_t2p_l1836_728bf8f32b_6._state else local_t2p_l1836_728bf8f32b_6.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_fc876a5b70, unit_0ff292b212bb, unit_1cd8e40752bf, unit_4d89f1d7a209, unit_51fda80c043a, unit_5f1acd6a945c, unit_73e301235121, unit_7b3fe7ddb961, unit_8372636341b8, unit_978244ecfe9e, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_c5fed1039dd5, unit_d79bc5f7d0bd, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_fc876a5b70:
        from pcc_npm_zod.units.v4.core import json_schema_processors_4f9652e92f as unit_0ff292b212bb
        from pcc_npm_zod.units.v4.core import to_json_schema_2660ebdc59 as unit_1cd8e40752bf
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_npm_zod.units.v4.core.json_schema_processors_4f9652e92f.functions import part_5 as unit_8372636341b8
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_fc876a5b70 = True
    try:
        value_8 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "def", False, True)
        local_t2p_l1837_6226aaa3da_8 = value_8
        value_10 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "seen", False, True)
        local_t2p_l1838_93c4bf17fb_10 = value_10
        value_12 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "value", False, True)
        local_t2p_l1839_d5e07013e0_12 = value_12
        value_14 = local_t2p_l1837_6226aaa3da_8
        value_15 = local_t2p_l1833_9d67f16946_3
        value_16 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_15, "_zod", True)
        value_17 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_16, "def", True)
        value_18 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_14, value_17, True)
        value_19 = state.global____npm_cache_packages_e149b34141797f1bdf_9f9ee1bdbc
        value_19 = value_19._value if not value_19._state else value_19.get()
        value_20 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleReadImp_0de124bd2a(state, value_19, "processSchema", "processSchema", True)
        value_21 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_22 = local_t2p_l1837_6226aaa3da_8
        value_23 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_22, True)
        value_24 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_23, "innerType", True)
        value_25 = _Cell(value_24)
        value_26 = local_t2p_l1834_3aa752bfd6_4
        value_27 = _Cell(value_26)
        value_28 = local_t2p_l1836_728bf8f32b_6
        value_29 = _Cell(value_28)
        value_30 = _Vector([value_25, value_27, value_29], 3)
        local_t2p_l1840_519ddbc968_30 = _Cell(value_30)
        value_32 = local_t2p_l1840_519ddbc968_30
        value_33 = value_32
        value_34 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_20, value_21, value_33, "processSchema", True, True)
        value_35 = local_t2p_l1838_93c4bf17fb_10
        value_36 = local_t2p_l1834_3aa752bfd6_4
        value_37 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_36, "seen", True)
        local_t2p_l1841_37671b7c6f_37 = value_37
        value_39 = local_t2p_l1841_37671b7c6f_37
        value_40 = "get"
        value_41 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_40,))
        value_42 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_39, value_41, True)
        local_t2p_l1842_ea6b8f385e_42 = value_42
        value_44 = local_t2p_l1841_37671b7c6f_37
        value_45 = local_t2p_l1842_ea6b8f385e_42
        value_46 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_44, value_45, True)
        local_t2p_l1843_a2928fea3d_46 = value_46
        value_48 = local_t2p_l1843_a2928fea3d_46
        value_49 = local_t2p_l1841_37671b7c6f_37
        value_50 = local_t2p_l1842_ea6b8f385e_42
        value_51 = local_t2p_l1833_9d67f16946_3
        value_52 = _Cell(value_51)
        value_53 = _Vector([value_52], 1)
        local_t2p_l1844_94b0f3c920_53 = _Cell(value_53)
        value_55 = local_t2p_l1844_94b0f3c920_53
        value_56 = value_55
        value_57 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_48, value_49, value_50, value_56, True)
        value_58 = value_57
        value_59 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_35, value_58, True)
        value_60 = local_t2p_l1838_93c4bf17fb_10
        value_61 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_60, True)
        local_t2p_l1845_fb27d92f6e_61 = value_61
        value_63 = "ref"
        value_64 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_63,))
        local_t2p_l1846_c34a4e86d0_64 = value_64
        value_66 = local_t2p_l1837_6226aaa3da_8
        value_67 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_66, True)
        value_68 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_67, "innerType", True)
        local_t2p_l1847_695a0eb042_68 = value_68
        value_70 = local_t2p_l1845_fb27d92f6e_61
        value_71 = local_t2p_l1846_c34a4e86d0_64
        value_72 = local_t2p_l1847_695a0eb042_68
        value_73 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSetKeyMode_354490____2404afdcf5(state, value_70, value_71, value_72, True, True)
        value_74 = local_t2p_l1847_695a0eb042_68
        value_75 = value_74
        value_76 = value_75
        value_77 = local_t2p_l1834_3aa752bfd6_4
        value_78 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_77, "io", True)
        value_79 = "input"
        value_80 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_79,))
        value_81 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_78, value_80, True)
        value_82 = not (value_81)
        value_83 = value_82
        value_84 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_83,))
        value_85 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_84, True)
        if value_85:
            value_86 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
            return value_86
        else:
            pass
        value_87 = local_t2p_l1839_d5e07013e0_12
        def value_88():
            def invoke(argument0, argument1, argument2, argument3):
                return unit_8372636341b8.fn____npm_cache_packages_e149b34141797f1bdf_8f56464f21(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
            def clone():
                return value_88()
            return _Function(unit_8372636341b8.fn____npm_cache_packages_e149b34141797f1bdf_8f56464f21, invoke, clone, state._function_code(unit_8372636341b8.fn____npm_cache_packages_e149b34141797f1bdf_8f56464f21), (state, ))
        value_89 = value_88()
        value_90 = unit_73e301235121.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_4417b5a705(state, "___npm_cache_packages_e149b34141797f1bdf7181e56e30667a353ec3e85b0e7585c78692f24071ee73c11dc3b64aa3dba401bcb276dd83e5ec7b8a5179f47df2182316020c088fd484_package_v4_core_json_schema_processors_js:29326", "serializeDefaultValue", 5.0, "function serializeDefaultValue(value, schema, ctx, json, params) {\n    let unrepresentable = false;\n    const serialized = JSON.stringify(value, (_, val) => {\n        if (typeof val !== \"bigint\")\n            return val;\n        unrepresentable = true;\n        return null;\n    });\n    if (!unrepresentable)\n        return JSON.parse(serialized);\n    handleUnrepresentable(schema, ctx, json, params, \"BigInt defaults cannot be represented in JSON Schema\");\n    return UNREPRESENTABLE_DEFAULT;\n}", True, True, value_89, True)
        value_91 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_92 = local_t2p_l1837_6226aaa3da_8
        value_93 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_92, True)
        value_94 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_93, "defaultValue", True)
        value_95 = _Cell(value_94)
        value_96 = local_t2p_l1833_9d67f16946_3
        value_97 = _Cell(value_96)
        value_98 = local_t2p_l1834_3aa752bfd6_4
        value_99 = _Cell(value_98)
        value_100 = local_t2p_l1835_90b486be38_5
        value_101 = _Cell(value_100)
        value_102 = local_t2p_l1836_728bf8f32b_6
        value_103 = _Cell(value_102)
        value_104 = _Vector([value_95, value_97, value_99, value_101, value_103], 5)
        local_t2p_l1848_9e43fe2c72_104 = _Cell(value_104)
        value_106 = local_t2p_l1848_9e43fe2c72_104
        value_107 = value_106
        value_108 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_90, value_91, value_107, "serializeDefaultValue", True, True)
        value_109 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_87, value_108, True)
        value_110 = local_t2p_l1839_d5e07013e0_12
        value_111 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_110, True)
        value_112 = state.global____npm_cache_packages_e149b34141797f1bdf_a07d1cc710
        value_112 = value_112._value if not value_112._state else value_112.get()
        value_113 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_112, "UNREPRESENTABLE_DEFAULT", True)
        value_114 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_111, value_113, True)
        value_115 = not (value_114)
        value_116 = value_115
        value_117 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_116,))
        value_118 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_117, True)
        if value_118:
            value_119 = local_t2p_l1835_90b486be38_5
            local_t2p_l1849_0bfb7e6490_119 = value_119
            value_121 = "_prefault"
            value_122 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_121,))
            local_t2p_l1850_2aec6ece6e_122 = value_122
            value_124 = local_t2p_l1839_d5e07013e0_12
            value_125 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_124, True)
            local_t2p_l1851_a3abf82a2e_125 = value_125
            value_127 = local_t2p_l1849_0bfb7e6490_119
            value_128 = local_t2p_l1850_2aec6ece6e_122
            value_129 = local_t2p_l1851_a3abf82a2e_125
            value_130 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSetKeyMode_354490____2404afdcf5(state, value_127, value_128, value_129, True, True)
            value_131 = local_t2p_l1851_a3abf82a2e_125
            value_132 = value_131
            value_133 = value_132
        else:
            pass
        value_134 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_134
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_8a7b406e47 = False
def fn____npm_cache_packages_e149b34141797f1bdf_8a7b406e47(state, local_t2p_l1852_16a853ecf2_0, local_t2p_l1853_8f5ffdd6e7_1, local_t2p_l1854_9627dafb4c_2, local_t2p_l1855_109a78123b_3, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_8a7b406e47"
    if not _by_value:
        local_t2p_l1852_16a853ecf2_0 = local_t2p_l1852_16a853ecf2_0._value if not local_t2p_l1852_16a853ecf2_0._state else local_t2p_l1852_16a853ecf2_0.get()
        local_t2p_l1853_8f5ffdd6e7_1 = local_t2p_l1853_8f5ffdd6e7_1._value if not local_t2p_l1853_8f5ffdd6e7_1._state else local_t2p_l1853_8f5ffdd6e7_1.get()
        local_t2p_l1855_109a78123b_3 = local_t2p_l1855_109a78123b_3._value if not local_t2p_l1855_109a78123b_3._state else local_t2p_l1855_109a78123b_3.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_8a7b406e47, unit_51fda80c043a
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_8a7b406e47:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_8a7b406e47 = True
    try:
        value_5 = local_t2p_l1855_109a78123b_3
        value_6 = _Cell(value_5)
        value_7 = local_t2p_l1852_16a853ecf2_0
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l1853_8f5ffdd6e7_1
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l1855_109a78123b_3
        value_12 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_11, 0.0, True)
        value_13 = local_t2p_l1855_109a78123b_3
        value_14 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_13, 1.0, True)
        value_15 = local_t2p_l1855_109a78123b_3
        value_16 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_15, 2.0, True)
        value_17 = local_t2p_l1855_109a78123b_3
        value_18 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_17, 3.0, True)
        value_19 = fn____npm_cache_packages_e149b34141797f1bdf_fc876a5b70(state, value_6, value_8, value_10, value_12, value_14, value_16, value_18, True)
        return value_19
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_af5d5e2bda = False
def fn____npm_cache_packages_e149b34141797f1bdf_af5d5e2bda(state, local_t2p_l1956_42b7cc1990_0, local_t2p_l1957_1d4b5b89c9_1, local_t2p_l1958_64a041347a_2, local_t2p_l1959_956617fd9c_3, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_af5d5e2bda"
    if not _by_value:
        local_t2p_l1956_42b7cc1990_0 = local_t2p_l1956_42b7cc1990_0._value if not local_t2p_l1956_42b7cc1990_0._state else local_t2p_l1956_42b7cc1990_0.get()
        local_t2p_l1957_1d4b5b89c9_1 = local_t2p_l1957_1d4b5b89c9_1._value if not local_t2p_l1957_1d4b5b89c9_1._state else local_t2p_l1957_1d4b5b89c9_1.get()
        local_t2p_l1959_956617fd9c_3 = local_t2p_l1959_956617fd9c_3._value if not local_t2p_l1959_956617fd9c_3._state else local_t2p_l1959_956617fd9c_3.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_af5d5e2bda, unit_51fda80c043a, unit_717b5e283005
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_af5d5e2bda:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_npm_zod.units.v4.core.json_schema_processors_4f9652e92f.functions import part_9 as unit_717b5e283005
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_af5d5e2bda = True
    try:
        value_5 = local_t2p_l1959_956617fd9c_3
        value_6 = _Cell(value_5)
        value_7 = local_t2p_l1956_42b7cc1990_0
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l1957_1d4b5b89c9_1
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l1959_956617fd9c_3
        value_12 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_11, 0.0, True)
        value_13 = local_t2p_l1959_956617fd9c_3
        value_14 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_13, 1.0, True)
        value_15 = local_t2p_l1959_956617fd9c_3
        value_16 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_15, 2.0, True)
        value_17 = _Cell(value_16)
        value_18 = local_t2p_l1959_956617fd9c_3
        value_19 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_18, 3.0, True)
        value_20 = unit_717b5e283005.fn____npm_cache_packages_e149b34141797f1bdf_e5591fd7df(state, value_6, value_8, value_10, value_12, value_14, value_17, value_19, True)
        return value_20
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_3050b5f21b = False
def fn____npm_cache_packages_e149b34141797f1bdf_3050b5f21b(state, local_t2p_l1960_1baf76544d_0, local_t2p_l1961_2b72974e14_1, local_t2p_l1962_a090753d35_2, local_t2p_l1963_76f0b6ca26_3, local_t2p_l1964_7d83f17a53_4, local_t2p_l1965_cec1d26e1f_5, local_t2p_l1966_03eb18d02c_6, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_3050b5f21b"
    if not _by_value:
        local_t2p_l1963_76f0b6ca26_3 = local_t2p_l1963_76f0b6ca26_3._value if not local_t2p_l1963_76f0b6ca26_3._state else local_t2p_l1963_76f0b6ca26_3.get()
        local_t2p_l1964_7d83f17a53_4 = local_t2p_l1964_7d83f17a53_4._value if not local_t2p_l1964_7d83f17a53_4._state else local_t2p_l1964_7d83f17a53_4.get()
        local_t2p_l1966_03eb18d02c_6 = local_t2p_l1966_03eb18d02c_6._value if not local_t2p_l1966_03eb18d02c_6._state else local_t2p_l1966_03eb18d02c_6.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_3050b5f21b, unit_1cd8e40752bf, unit_4d89f1d7a209, unit_51fda80c043a, unit_5f1acd6a945c, unit_7b3fe7ddb961, unit_978244ecfe9e, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_d79bc5f7d0bd, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_3050b5f21b:
        from pcc_npm_zod.units.v4.core import to_json_schema_2660ebdc59 as unit_1cd8e40752bf
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_3050b5f21b = True
    try:
        value_8 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "def", False, True)
        local_t2p_l1967_f4d726422e_8 = value_8
        value_10 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "seen", False, True)
        local_t2p_l1968_aa7fe8e065_10 = value_10
        value_12 = local_t2p_l1967_f4d726422e_8
        value_13 = local_t2p_l1963_76f0b6ca26_3
        value_14 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_13, "_zod", True)
        value_15 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_14, "def", True)
        value_16 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_12, value_15, True)
        value_17 = state.global____npm_cache_packages_e149b34141797f1bdf_9f9ee1bdbc
        value_17 = value_17._value if not value_17._state else value_17.get()
        value_18 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleReadImp_0de124bd2a(state, value_17, "processSchema", "processSchema", True)
        value_19 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_20 = local_t2p_l1967_f4d726422e_8
        value_21 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_20, True)
        value_22 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_21, "innerType", True)
        value_23 = _Cell(value_22)
        value_24 = local_t2p_l1964_7d83f17a53_4
        value_25 = _Cell(value_24)
        value_26 = local_t2p_l1966_03eb18d02c_6
        value_27 = _Cell(value_26)
        value_28 = _Vector([value_23, value_25, value_27], 3)
        local_t2p_l1969_f58017f353_28 = _Cell(value_28)
        value_30 = local_t2p_l1969_f58017f353_28
        value_31 = value_30
        value_32 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_18, value_19, value_31, "processSchema", True, True)
        value_33 = local_t2p_l1968_aa7fe8e065_10
        value_34 = local_t2p_l1964_7d83f17a53_4
        value_35 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_34, "seen", True)
        local_t2p_l1970_b71adb3bff_35 = value_35
        value_37 = local_t2p_l1970_b71adb3bff_35
        value_38 = "get"
        value_39 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_38,))
        value_40 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_37, value_39, True)
        local_t2p_l1971_717629dd55_40 = value_40
        value_42 = local_t2p_l1970_b71adb3bff_35
        value_43 = local_t2p_l1971_717629dd55_40
        value_44 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_42, value_43, True)
        local_t2p_l1972_777f13de07_44 = value_44
        value_46 = local_t2p_l1972_777f13de07_44
        value_47 = local_t2p_l1970_b71adb3bff_35
        value_48 = local_t2p_l1971_717629dd55_40
        value_49 = local_t2p_l1963_76f0b6ca26_3
        value_50 = _Cell(value_49)
        value_51 = _Vector([value_50], 1)
        local_t2p_l1973_2f094d1985_51 = _Cell(value_51)
        value_53 = local_t2p_l1973_2f094d1985_51
        value_54 = value_53
        value_55 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_46, value_47, value_48, value_54, True)
        value_56 = value_55
        value_57 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_33, value_56, True)
        value_58 = local_t2p_l1968_aa7fe8e065_10
        value_59 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_58, True)
        local_t2p_l1974_d7cbbe605a_59 = value_59
        value_61 = "ref"
        value_62 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_61,))
        local_t2p_l1975_bfdb10d27a_62 = value_62
        value_64 = local_t2p_l1967_f4d726422e_8
        value_65 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_64, True)
        value_66 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_65, "innerType", True)
        local_t2p_l1976_c970d5e38d_66 = value_66
        value_68 = local_t2p_l1974_d7cbbe605a_59
        value_69 = local_t2p_l1975_bfdb10d27a_62
        value_70 = local_t2p_l1976_c970d5e38d_66
        value_71 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSetKeyMode_354490____2404afdcf5(state, value_68, value_69, value_70, True, True)
        value_72 = local_t2p_l1976_c970d5e38d_66
        value_73 = value_72
        value_74 = value_73
        value_75 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_75
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_649cd69b58 = False
def fn____npm_cache_packages_e149b34141797f1bdf_649cd69b58(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_649cd69b58"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_649cd69b58, unit_0ff292b212bb
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_649cd69b58:
        from pcc_npm_zod.units.v4.core import json_schema_processors_4f9652e92f as unit_0ff292b212bb
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_649cd69b58 = True
    _leaf_result = None
    value_1 = state.global____npm_cache_packages_e149b34141797f1bdf_13fbdc3310
    value_1 = value_1._value if not value_1._state else value_1.get()
    _leaf_result = value_1
    return _leaf_result

_linked_fn____npm_cache_packages_e149b34141797f1bdf_ad02425329 = False
def fn____npm_cache_packages_e149b34141797f1bdf_ad02425329(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_ad02425329"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_ad02425329, unit_0ff292b212bb
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_ad02425329:
        from pcc_npm_zod.units.v4.core import json_schema_processors_4f9652e92f as unit_0ff292b212bb
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_ad02425329 = True
    _leaf_result = None
    value_1 = state.global____npm_cache_packages_e149b34141797f1bdf_93c8251f4c
    value_1 = value_1._value if not value_1._state else value_1.get()
    _leaf_result = value_1
    return _leaf_result

_linked_fn____npm_cache_packages_e149b34141797f1bdf_41ca77349f = False
def fn____npm_cache_packages_e149b34141797f1bdf_41ca77349f(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_41ca77349f"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_41ca77349f, unit_0ff292b212bb
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_41ca77349f:
        from pcc_npm_zod.units.v4.core import json_schema_processors_4f9652e92f as unit_0ff292b212bb
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_41ca77349f = True
    _leaf_result = None
    value_1 = state.global____npm_cache_packages_e149b34141797f1bdf_8931c9b308
    value_1 = value_1._value if not value_1._state else value_1.get()
    _leaf_result = value_1
    return _leaf_result

_linked_fn____npm_cache_packages_e149b34141797f1bdf_ad65748211 = False
def fn____npm_cache_packages_e149b34141797f1bdf_ad65748211(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_ad65748211"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_ad65748211, unit_0ff292b212bb
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_ad65748211:
        from pcc_npm_zod.units.v4.core import json_schema_processors_4f9652e92f as unit_0ff292b212bb
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_ad65748211 = True
    _leaf_result = None
    value_1 = state.global____npm_cache_packages_e149b34141797f1bdf_4dff3b774a
    value_1 = value_1._value if not value_1._state else value_1.get()
    _leaf_result = value_1
    return _leaf_result

_linked_fn____npm_cache_packages_e149b34141797f1bdf_fff667f529 = False
def fn____npm_cache_packages_e149b34141797f1bdf_fff667f529(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_fff667f529"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_fff667f529, unit_0ff292b212bb
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_fff667f529:
        from pcc_npm_zod.units.v4.core import json_schema_processors_4f9652e92f as unit_0ff292b212bb
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_fff667f529 = True
    _leaf_result = None
    value_1 = state.global____npm_cache_packages_e149b34141797f1bdf_d78d0e4f7c
    value_1 = value_1._value if not value_1._state else value_1.get()
    _leaf_result = value_1
    return _leaf_result

_linked_fn____npm_cache_packages_e149b34141797f1bdf_743bc2f290 = False
def fn____npm_cache_packages_e149b34141797f1bdf_743bc2f290(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_743bc2f290"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_743bc2f290, unit_0ff292b212bb
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_743bc2f290:
        from pcc_npm_zod.units.v4.core import json_schema_processors_4f9652e92f as unit_0ff292b212bb
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_743bc2f290 = True
    _leaf_result = None
    value_1 = state.global____npm_cache_packages_e149b34141797f1bdf_be22314b3e
    value_1 = value_1._value if not value_1._state else value_1.get()
    _leaf_result = value_1
    return _leaf_result

_linked_fn____npm_cache_packages_e149b34141797f1bdf_559c915299 = False
def fn____npm_cache_packages_e149b34141797f1bdf_559c915299(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_559c915299"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_559c915299, unit_0ff292b212bb
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_559c915299:
        from pcc_npm_zod.units.v4.core import json_schema_processors_4f9652e92f as unit_0ff292b212bb
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_559c915299 = True
    _leaf_result = None
    value_1 = state.global____npm_cache_packages_e149b34141797f1bdf_ad4a60cd2d
    value_1 = value_1._value if not value_1._state else value_1.get()
    _leaf_result = value_1
    return _leaf_result

_linked_fn____npm_cache_packages_e149b34141797f1bdf_6a0d58d805 = False
def fn____npm_cache_packages_e149b34141797f1bdf_6a0d58d805(state, local_t2p_l2002_46b133a14b_0, local_t2p_l2003_7af383778a_1, local_t2p_l2004_c38ca3cb0f_2, local_t2p_l2005_5e6587bdf0_3, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_6a0d58d805"
    if not _by_value:
        local_t2p_l2002_46b133a14b_0 = local_t2p_l2002_46b133a14b_0._value if not local_t2p_l2002_46b133a14b_0._state else local_t2p_l2002_46b133a14b_0.get()
        local_t2p_l2003_7af383778a_1 = local_t2p_l2003_7af383778a_1._value if not local_t2p_l2003_7af383778a_1._state else local_t2p_l2003_7af383778a_1.get()
        local_t2p_l2005_5e6587bdf0_3 = local_t2p_l2005_5e6587bdf0_3._value if not local_t2p_l2005_5e6587bdf0_3._state else local_t2p_l2005_5e6587bdf0_3.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_6a0d58d805, unit_51fda80c043a, unit_d20b8c3527a4
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_6a0d58d805:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_npm_zod.units.v4.core.json_schema_processors_4f9652e92f.functions import part_8 as unit_d20b8c3527a4
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_6a0d58d805 = True
    try:
        value_5 = local_t2p_l2003_7af383778a_1
        value_6 = _Cell(value_5)
        value_7 = local_t2p_l2005_5e6587bdf0_3
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l2002_46b133a14b_0
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l2005_5e6587bdf0_3
        value_12 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_11, 0.0, True)
        value_13 = local_t2p_l2005_5e6587bdf0_3
        value_14 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_13, 1.0, True)
        value_15 = unit_d20b8c3527a4.fn____npm_cache_packages_e149b34141797f1bdf_db5bee61f8(state, value_6, value_8, value_10, value_12, value_14, True)
        return value_15
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_d10c24e599 = False
def fn____npm_cache_packages_e149b34141797f1bdf_d10c24e599(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_d10c24e599"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_d10c24e599, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_d10c24e599:
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_d10c24e599 = True
    try:
        value_1 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "nullableProcessor", False, True)
        return value_1
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_fa85b9871e = False
def fn____npm_cache_packages_e149b34141797f1bdf_fa85b9871e(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_fa85b9871e"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_fa85b9871e, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_fa85b9871e:
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_fa85b9871e = True
    try:
        value_1 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "defaultProcessor", False, True)
        return value_1
        return None
    except _Return as returned:
        return returned.value
