# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_npm_zod._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _leave, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_npm_zod import _values as _storage
_linked_fn____npm_cache_packages_e149b34141797f1bdf_974076d845 = False
def fn____npm_cache_packages_e149b34141797f1bdf_974076d845(state, local_t2p_l216_8c17a7d239_0, local_t2p_l217_b4ca42f6f8_1, local_t2p_l218_d0778f7314_2, local_t2p_l219_02df5149c4_3, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_974076d845"
    if not _by_value:
        local_t2p_l216_8c17a7d239_0 = local_t2p_l216_8c17a7d239_0._value if not local_t2p_l216_8c17a7d239_0._state else local_t2p_l216_8c17a7d239_0.get()
        local_t2p_l217_b4ca42f6f8_1 = local_t2p_l217_b4ca42f6f8_1._value if not local_t2p_l217_b4ca42f6f8_1._state else local_t2p_l217_b4ca42f6f8_1.get()
        local_t2p_l218_d0778f7314_2 = local_t2p_l218_d0778f7314_2._value if not local_t2p_l218_d0778f7314_2._state else local_t2p_l218_d0778f7314_2.get()
        local_t2p_l219_02df5149c4_3 = local_t2p_l219_02df5149c4_3._value if not local_t2p_l219_02df5149c4_3._state else local_t2p_l219_02df5149c4_3.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_974076d845, unit_4c9a89de43eb
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_974076d845:
        from pcc_npm_zod.units.v4.core.errors_9b5c07b2a9.functions import part_4 as unit_4c9a89de43eb
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_974076d845 = True
    try:
        value_5 = local_t2p_l219_02df5149c4_3
        value_6 = _Cell(value_5)
        value_7 = local_t2p_l216_8c17a7d239_0
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l217_b4ca42f6f8_1
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l218_d0778f7314_2
        value_12 = unit_4c9a89de43eb.fn____npm_cache_packages_e149b34141797f1bdf_d12b13bf43(state, value_6, value_8, value_10, value_11, True)
        return value_12
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_596055cfa1 = False
def fn____npm_cache_packages_e149b34141797f1bdf_596055cfa1(state, local_t2p_l306_e215249c92_0, local_t2p_l307_165bfd6498_1, local_t2p_l308_3e54626ab3_2, local_t2p_l309_1a90556cb8_3, local_t2p_l310_3975a271aa_4, local_t2p_l311_53ad2dc0e0_5, local_t2p_l312_ab6f8b126c_6, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_596055cfa1"
    if not _by_value:
        local_t2p_l306_e215249c92_0 = local_t2p_l306_e215249c92_0._value if not local_t2p_l306_e215249c92_0._state else local_t2p_l306_e215249c92_0.get()
        local_t2p_l307_165bfd6498_1 = local_t2p_l307_165bfd6498_1._value if not local_t2p_l307_165bfd6498_1._state else local_t2p_l307_165bfd6498_1.get()
        local_t2p_l308_3e54626ab3_2 = local_t2p_l308_3e54626ab3_2._value if not local_t2p_l308_3e54626ab3_2._state else local_t2p_l308_3e54626ab3_2.get()
        local_t2p_l312_ab6f8b126c_6 = local_t2p_l312_ab6f8b126c_6._value if not local_t2p_l312_ab6f8b126c_6._state else local_t2p_l312_ab6f8b126c_6.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_596055cfa1, unit_232313f05355, unit_51fda80c043a, unit_7b3fe7ddb961, unit_978244ecfe9e, unit_a28d0c353178, unit_a3f5c78ce292, unit_d79bc5f7d0bd, unit_eb829ee37b31
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_596055cfa1:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_596055cfa1 = True
    try:
        value_8 = local_t2p_l306_e215249c92_0
        value_9 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_8, True)
        value_10 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_11 = unit_232313f05355.fn_t2p_rt_core_ts_jsObjectNew_21134____b62172c965(state)
        local_t2p_l313_f74b5ddcdd_11 = value_11
        value_13 = local_t2p_l313_f74b5ddcdd_11
        value_14 = local_t2p_l312_ab6f8b126c_6
        value_15 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_13, "issues", value_14, True)
        value_16 = local_t2p_l313_f74b5ddcdd_11
        value_17 = value_16
        value_18 = _Cell(value_17)
        value_19 = _Vector([], 0)
        local_t2p_l314_1c638b37ab_19 = _Cell(value_19)
        value_21 = local_t2p_l314_1c638b37ab_19
        value_22 = local_t2p_l307_165bfd6498_1
        value_23 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsSpreadInto_290131____204991c9a2(state, value_21, value_22, True)
        value_24 = local_t2p_l314_1c638b37ab_19
        value_25 = local_t2p_l308_3e54626ab3_2
        value_26 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_25, "path", True)
        value_27 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsSpreadInto_290131____204991c9a2(state, value_24, value_26, True)
        value_28 = local_t2p_l314_1c638b37ab_19
        value_29 = value_28
        value_30 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArrayNew_64670____2ea65cc3ef(state, value_29, True)
        value_31 = _Cell(value_30)
        value_32 = _Vector([value_18, value_31], 2)
        local_t2p_l315_124c45f2b1_32 = _Cell(value_32)
        value_34 = local_t2p_l315_124c45f2b1_32
        value_35 = value_34
        value_36 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_9, value_10, value_35, "processError", True, True)
        return value_36
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_4397b2274e = False
def fn____npm_cache_packages_e149b34141797f1bdf_4397b2274e(state, local_t2p_l498_469f77a78e_0, local_t2p_l499_e1383f4d52_1, local_t2p_l500_93817ce5d7_2, local_t2p_l501_1fb8749e80_3, local_t2p_l502_99e128b1e4_4, local_t2p_l503_ed16e6bea3_5, local_t2p_l504_6040cb87d3_6, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_4397b2274e"
    if not _by_value:
        local_t2p_l498_469f77a78e_0 = local_t2p_l498_469f77a78e_0._value if not local_t2p_l498_469f77a78e_0._state else local_t2p_l498_469f77a78e_0.get()
        local_t2p_l499_e1383f4d52_1 = local_t2p_l499_e1383f4d52_1._value if not local_t2p_l499_e1383f4d52_1._state else local_t2p_l499_e1383f4d52_1.get()
        local_t2p_l500_93817ce5d7_2 = local_t2p_l500_93817ce5d7_2._value if not local_t2p_l500_93817ce5d7_2._state else local_t2p_l500_93817ce5d7_2.get()
        local_t2p_l501_1fb8749e80_3 = local_t2p_l501_1fb8749e80_3._value if not local_t2p_l501_1fb8749e80_3._state else local_t2p_l501_1fb8749e80_3.get()
        local_t2p_l502_99e128b1e4_4 = local_t2p_l502_99e128b1e4_4._value if not local_t2p_l502_99e128b1e4_4._state else local_t2p_l502_99e128b1e4_4.get()
        local_t2p_l504_6040cb87d3_6 = local_t2p_l504_6040cb87d3_6._value if not local_t2p_l504_6040cb87d3_6._state else local_t2p_l504_6040cb87d3_6.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_4397b2274e, unit_51fda80c043a, unit_fd95ee7caf64
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_4397b2274e:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_npm_zod.units.v4.core.errors_9b5c07b2a9.functions import part_0 as unit_fd95ee7caf64
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_4397b2274e = True
    try:
        value_8 = local_t2p_l498_469f77a78e_0
        value_9 = local_t2p_l499_e1383f4d52_1
        value_10 = local_t2p_l500_93817ce5d7_2
        value_11 = local_t2p_l504_6040cb87d3_6
        value_12 = _Cell(value_11)
        value_13 = local_t2p_l501_1fb8749e80_3
        value_14 = _Cell(value_13)
        value_15 = local_t2p_l502_99e128b1e4_4
        value_16 = _Cell(value_15)
        value_17 = local_t2p_l504_6040cb87d3_6
        value_18 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_17, 0.0, True)
        value_19 = local_t2p_l504_6040cb87d3_6
        value_20 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_19, 1.0, True)
        value_21 = unit_fd95ee7caf64.fn____npm_cache_packages_e149b34141797f1bdf_f4fbc640ff(state, value_8, value_9, value_10, value_12, value_14, value_16, value_18, value_20, True)
        return value_21
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_1c2decb952 = False
def fn____npm_cache_packages_e149b34141797f1bdf_1c2decb952(state, local_t2p_l513_e75f8ec5d5_0, local_t2p_l514_a1b60fd3d9_1, local_t2p_l515_5a7553e71f_2, local_t2p_l516_ae30b01bc5_3, local_t2p_l517_0d317d136f_4, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_1c2decb952"
    if not _by_value:
        local_t2p_l516_ae30b01bc5_3 = local_t2p_l516_ae30b01bc5_3._value if not local_t2p_l516_ae30b01bc5_3._state else local_t2p_l516_ae30b01bc5_3.get()
        local_t2p_l517_0d317d136f_4 = local_t2p_l517_0d317d136f_4._value if not local_t2p_l517_0d317d136f_4._state else local_t2p_l517_0d317d136f_4.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_1c2decb952, unit_51fda80c043a, unit_978244ecfe9e, unit_a3f5c78ce292
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_1c2decb952:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_1c2decb952 = True
    try:
        value_6 = local_t2p_l516_ae30b01bc5_3
        value_7 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_6, "path", True)
        local_t2p_l518_0660c091ee_7 = value_7
        value_9 = local_t2p_l518_0660c091ee_7
        value_10 = value_9.tag
        value_11 = value_10 == 0
        value_12 = value_11
        if not value_11:
            value_13 = local_t2p_l518_0660c091ee_7
            value_14 = value_13.tag
            value_15 = value_14 == 1
            value_12 = value_15
        if value_12:
            value_17 = _Vector([], 0)
            local_t2p_l519_8cffd8b1b1_17 = _Cell(value_17)
            value_19 = local_t2p_l519_8cffd8b1b1_17
            value_20 = value_19
            value_21 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArrayNew_64670____2ea65cc3ef(state, value_20, True)
            value_16 = value_21
        else:
            value_22 = local_t2p_l518_0660c091ee_7
            value_16 = value_22
        value_23 = value_16
        value_24 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_23, "length", True)
        value_25 = local_t2p_l517_0d317d136f_4
        value_26 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_25, "path", True)
        local_t2p_l520_24a0ed1c81_26 = value_26
        value_28 = local_t2p_l520_24a0ed1c81_26
        value_29 = value_28.tag
        value_30 = value_29 == 0
        value_31 = value_30
        if not value_30:
            value_32 = local_t2p_l520_24a0ed1c81_26
            value_33 = value_32.tag
            value_34 = value_33 == 1
            value_31 = value_34
        if value_31:
            value_36 = _Vector([], 0)
            local_t2p_l521_fb7dbd9e24_36 = _Cell(value_36)
            value_38 = local_t2p_l521_fb7dbd9e24_36
            value_39 = value_38
            value_40 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArrayNew_64670____2ea65cc3ef(state, value_39, True)
            value_35 = value_40
        else:
            value_41 = local_t2p_l520_24a0ed1c81_26
            value_35 = value_41
        value_42 = value_35
        value_43 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_42, "length", True)
        value_44 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsSubtract_370274____164f16eac9(state, value_24, value_43, True)
        return value_44
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_05a98bb788 = False
def fn____npm_cache_packages_e149b34141797f1bdf_05a98bb788(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_05a98bb788"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_05a98bb788, unit_3ba0cc875d5f, unit_73e301235121
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_05a98bb788:
        from pcc_npm_zod.units.v4.core.errors_9b5c07b2a9.functions import part_e as unit_3ba0cc875d5f
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_05a98bb788 = True
    try:
        def value_1():
            def invoke(argument0, argument1, argument2, argument3):
                return unit_3ba0cc875d5f.fn____npm_cache_packages_e149b34141797f1bdf_bb1fcfe739(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
            def clone():
                return value_1()
            return _Function(unit_3ba0cc875d5f.fn____npm_cache_packages_e149b34141797f1bdf_bb1fcfe739, invoke, clone, state._function_code(unit_3ba0cc875d5f.fn____npm_cache_packages_e149b34141797f1bdf_bb1fcfe739), (state, ))
        value_2 = value_1()
        value_3 = unit_73e301235121.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_4417b5a705(state, "___npm_cache_packages_e149b34141797f1bdf7181e56e30667a353ec3e85b0e7585c78692f24071ee73c11dc3b64aa3dba401bcb276dd83e5ec7b8a5179f47df2182316020c088fd484_package_v4_core_errors_js:9851", "toDotPath", 1.0, "function toDotPath(_path) {\n    const segs = [];\n    const path = _path.map((seg) => (typeof seg === \"object\" ? seg.key : seg));\n    for (const seg of path) {\n        if (typeof seg === \"number\")\n            segs.push(`[${seg}]`);\n        else if (typeof seg === \"symbol\")\n            segs.push(`[${JSON.stringify(String(seg))}]`);\n        else if (/[^\\w$]/.test(seg))\n            segs.push(`[${JSON.stringify(seg)}]`);\n        else {\n            if (segs.length)\n                segs.push(\".\");\n            segs.push(seg);\n        }\n    }\n    return segs.join(\"\");\n}", True, True, value_2, True)
        return value_3
        return None
    except _Return as returned:
        return returned.value
