# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_npm_zod._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _leave, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_npm_zod import _values as _storage
def fn____npm_cache_packages_e149b34141797f1bdf_443e3340cf(state) -> None:
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_443e3340cf"
    try:
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_8e316b0d1c = False
def fn____npm_cache_packages_e149b34141797f1bdf_8e316b0d1c(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_8e316b0d1c"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_8e316b0d1c, unit_00eb3e0eb282, unit_068874f43ec3, unit_0ff292b212bb, unit_1d9518e42f7b, unit_2b3d16df7014, unit_3fe9f79533a7, unit_4e69d8882927, unit_6b5c5ea96b87, unit_7c32103ba8d2, unit_7d3140b805aa, unit_9afd73769868, unit_d91a9847a795, unit_dbadecc550b7
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_8e316b0d1c:
        from pcc_npm_zod.units.v4.classic import schemas_9c70400467 as unit_00eb3e0eb282
        from pcc_npm_zod.units.v4.classic import coerce_adfbb9c342 as unit_068874f43ec3
        from pcc_npm_zod.units.v4.core import json_schema_processors_4f9652e92f as unit_0ff292b212bb
        from pcc_npm_zod.units.v4.classic import compat_159ef84add as unit_1d9518e42f7b
        from pcc_npm_zod.units.v4.classic import from_json_schema_3cc29ff9e8 as unit_2b3d16df7014
        from pcc_npm_zod.units.v4.classic import iso_464b8f7965 as unit_3fe9f79533a7
        from pcc_npm_zod.units.v4.locales import index_d4b8b20f21 as unit_4e69d8882927
        from pcc_npm_zod.units.v4.core import index_0c60495e46 as unit_6b5c5ea96b87
        from pcc_npm_zod.units.v4.classic import parse_22b990672e as unit_7c32103ba8d2
        from pcc_npm_zod.units.v4.classic import in_out_7ca2d06aee as unit_7d3140b805aa
        from pcc_npm_zod.units.v4.classic import checks_5618dc4382 as unit_9afd73769868
        from pcc_npm_zod.units.v4.classic import errors_597d1f3f0f as unit_d91a9847a795
        from pcc_npm_zod.units.v4.classic import deep_partial_69b4c43ddb as unit_dbadecc550b7
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_8e316b0d1c = True
    try:
        value_1 = state.global____npm_cache_packages_e149b34141797f1bdf_add16e8266
        value_1 = value_1._value if not value_1._state else value_1.get()
        value_2 = _Cell(value_1)
        value_3 = state.global____npm_cache_packages_e149b34141797f1bdf_e2436104be
        value_3 = value_3._value if not value_3._state else value_3.get()
        value_4 = _Cell(value_3)
        value_5 = state.global____npm_cache_packages_e149b34141797f1bdf_39709d3d23
        value_5 = value_5._value if not value_5._state else value_5.get()
        value_6 = _Cell(value_5)
        value_7 = state.global____npm_cache_packages_e149b34141797f1bdf_8d48d6f1ae
        value_7 = value_7._value if not value_7._state else value_7.get()
        value_8 = _Cell(value_7)
        value_9 = state.global____npm_cache_packages_e149b34141797f1bdf_86da4499d0
        value_9 = value_9._value if not value_9._state else value_9.get()
        value_10 = _Cell(value_9)
        value_11 = state.global____npm_cache_packages_e149b34141797f1bdf_ed023918ed
        value_11 = value_11._value if not value_11._state else value_11.get()
        value_12 = _Cell(value_11)
        value_13 = state.global____npm_cache_packages_e149b34141797f1bdf_add16e8266
        value_13 = value_13._value if not value_13._state else value_13.get()
        value_14 = _Cell(value_13)
        value_15 = state.global____npm_cache_packages_e149b34141797f1bdf_c7617a175f
        value_15 = value_15._value if not value_15._state else value_15.get()
        value_16 = _Cell(value_15)
        value_17 = state.global____npm_cache_packages_e149b34141797f1bdf_9049425792
        value_17 = value_17._value if not value_17._state else value_17.get()
        value_18 = _Cell(value_17)
        value_19 = state.global____npm_cache_packages_e149b34141797f1bdf_588880bf78
        value_19 = value_19._value if not value_19._state else value_19.get()
        value_20 = _Cell(value_19)
        value_21 = state.global____npm_cache_packages_e149b34141797f1bdf_81bcc91b58
        value_21 = value_21._value if not value_21._state else value_21.get()
        value_22 = _Cell(value_21)
        value_23 = state.global____npm_cache_packages_e149b34141797f1bdf_d293eddad6
        value_23 = value_23._value if not value_23._state else value_23.get()
        value_24 = _Cell(value_23)
        value_25 = state.global____npm_cache_packages_e149b34141797f1bdf_77a01348fb
        value_25 = value_25._value if not value_25._state else value_25.get()
        value_26 = _Cell(value_25)
        value_27 = state.global____npm_cache_packages_e149b34141797f1bdf_77a01348fb
        value_27 = value_27._value if not value_27._state else value_27.get()
        value_28 = _Cell(value_27)
        value_29 = state.global____npm_cache_packages_e149b34141797f1bdf_dda787972c
        value_29 = value_29._value if not value_29._state else value_29.get()
        value_30 = _Cell(value_29)
        value_31 = _Vector([value_2, value_4, value_6, value_8, value_10, value_12, value_14, value_16, value_18, value_20, value_22, value_24, value_26, value_28, value_30], 15)
        local_t2p_l1_135d58562b_31 = _Cell(value_31)
        value_33 = local_t2p_l1_135d58562b_31
        return value_33
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_dff8cf58e8 = False
def fn____npm_cache_packages_e149b34141797f1bdf_dff8cf58e8(state) -> None:
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_dff8cf58e8"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_dff8cf58e8, unit_5f1acd6a945c, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_dff8cf58e8:
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_dff8cf58e8 = True
    try:
        value_1 = state.global____npm_cache_packages_e149b34141797f1bdf_1597e3a31d
        value_1 = value_1._value if not value_1._state else value_1.get()
        value_2 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleSetEntry_2655___ad1e06fb20(state, value_1, True)
        value_3 = state.global____npm_cache_packages_e149b34141797f1bdf_1597e3a31d
        value_3 = value_3._value if not value_3._state else value_3.get()
        value_4 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleLink_10_6092b55bac(state, value_3, True)
        value_5 = state.global____npm_cache_packages_e149b34141797f1bdf_1597e3a31d
        value_5 = value_5._value if not value_5._state else value_5.get()
        value_6 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleStart_14678____e20f16cd43(state, value_5, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_7eff5bdf35 = False
def fn____npm_cache_packages_e149b34141797f1bdf_7eff5bdf35(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_7eff5bdf35"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_7eff5bdf35, unit_5f1acd6a945c
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_7eff5bdf35:
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_7eff5bdf35 = True
    try:
        def value_1():
            def invoke():
                return fn____npm_cache_packages_e149b34141797f1bdf_75bee06038(state)
            def clone():
                return value_1()
            return _Function(fn____npm_cache_packages_e149b34141797f1bdf_75bee06038, invoke, clone, state._function_code(fn____npm_cache_packages_e149b34141797f1bdf_75bee06038), (state, ))
        value_2 = value_1()
        value_3 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleNamespa_fe9f61f099(state, "core", value_2, True)
        value_4 = _Cell(value_3)
        def value_5():
            def invoke():
                return fn____npm_cache_packages_e149b34141797f1bdf_8629ce1cc2(state)
            def clone():
                return value_5()
            return _Function(fn____npm_cache_packages_e149b34141797f1bdf_8629ce1cc2, invoke, clone, state._function_code(fn____npm_cache_packages_e149b34141797f1bdf_8629ce1cc2), (state, ))
        value_6 = value_5()
        value_7 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleStarExp_dd0b2e1d67(state, value_6, True)
        value_8 = _Cell(value_7)
        def value_9():
            def invoke():
                return fn____npm_cache_packages_e149b34141797f1bdf_cfeffeeb83(state)
            def clone():
                return value_9()
            return _Function(fn____npm_cache_packages_e149b34141797f1bdf_cfeffeeb83, invoke, clone, state._function_code(fn____npm_cache_packages_e149b34141797f1bdf_cfeffeeb83), (state, ))
        value_10 = value_9()
        value_11 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleStarExp_dd0b2e1d67(state, value_10, True)
        value_12 = _Cell(value_11)
        def value_13():
            def invoke():
                return fn____npm_cache_packages_e149b34141797f1bdf_147c81424d(state)
            def clone():
                return value_13()
            return _Function(fn____npm_cache_packages_e149b34141797f1bdf_147c81424d, invoke, clone, state._function_code(fn____npm_cache_packages_e149b34141797f1bdf_147c81424d), (state, ))
        value_14 = value_13()
        value_15 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleStarExp_dd0b2e1d67(state, value_14, True)
        value_16 = _Cell(value_15)
        def value_17():
            def invoke():
                return fn____npm_cache_packages_e149b34141797f1bdf_451130051d(state)
            def clone():
                return value_17()
            return _Function(fn____npm_cache_packages_e149b34141797f1bdf_451130051d, invoke, clone, state._function_code(fn____npm_cache_packages_e149b34141797f1bdf_451130051d), (state, ))
        value_18 = value_17()
        value_19 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleStarExp_dd0b2e1d67(state, value_18, True)
        value_20 = _Cell(value_19)
        def value_21():
            def invoke():
                return fn____npm_cache_packages_e149b34141797f1bdf_1a9202ddea(state)
            def clone():
                return value_21()
            return _Function(fn____npm_cache_packages_e149b34141797f1bdf_1a9202ddea, invoke, clone, state._function_code(fn____npm_cache_packages_e149b34141797f1bdf_1a9202ddea), (state, ))
        value_22 = value_21()
        value_23 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleStarExp_dd0b2e1d67(state, value_22, True)
        value_24 = _Cell(value_23)
        def value_25():
            def invoke():
                return fn____npm_cache_packages_e149b34141797f1bdf_75bee06038(state)
            def clone():
                return value_25()
            return _Function(fn____npm_cache_packages_e149b34141797f1bdf_75bee06038, invoke, clone, state._function_code(fn____npm_cache_packages_e149b34141797f1bdf_75bee06038), (state, ))
        value_26 = value_25()
        value_27 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleIndirec_2dea440c3b(state, "globalRegistry", "globalRegistry", "../core/index.js", value_26, True)
        value_28 = _Cell(value_27)
        def value_29():
            def invoke():
                return fn____npm_cache_packages_e149b34141797f1bdf_75bee06038(state)
            def clone():
                return value_29()
            return _Function(fn____npm_cache_packages_e149b34141797f1bdf_75bee06038, invoke, clone, state._function_code(fn____npm_cache_packages_e149b34141797f1bdf_75bee06038), (state, ))
        value_30 = value_29()
        value_31 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleIndirec_2dea440c3b(state, "registry", "registry", "../core/index.js", value_30, True)
        value_32 = _Cell(value_31)
        def value_33():
            def invoke():
                return fn____npm_cache_packages_e149b34141797f1bdf_75bee06038(state)
            def clone():
                return value_33()
            return _Function(fn____npm_cache_packages_e149b34141797f1bdf_75bee06038, invoke, clone, state._function_code(fn____npm_cache_packages_e149b34141797f1bdf_75bee06038), (state, ))
        value_34 = value_33()
        value_35 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleIndirec_2dea440c3b(state, "config", "config", "../core/index.js", value_34, True)
        value_36 = _Cell(value_35)
        def value_37():
            def invoke():
                return fn____npm_cache_packages_e149b34141797f1bdf_75bee06038(state)
            def clone():
                return value_37()
            return _Function(fn____npm_cache_packages_e149b34141797f1bdf_75bee06038, invoke, clone, state._function_code(fn____npm_cache_packages_e149b34141797f1bdf_75bee06038), (state, ))
        value_38 = value_37()
        value_39 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleIndirec_2dea440c3b(state, "memoizer", "memoizer", "../core/index.js", value_38, True)
        value_40 = _Cell(value_39)
        def value_41():
            def invoke():
                return fn____npm_cache_packages_e149b34141797f1bdf_75bee06038(state)
            def clone():
                return value_41()
            return _Function(fn____npm_cache_packages_e149b34141797f1bdf_75bee06038, invoke, clone, state._function_code(fn____npm_cache_packages_e149b34141797f1bdf_75bee06038), (state, ))
        value_42 = value_41()
        value_43 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleIndirec_2dea440c3b(state, "$output", "$output", "../core/index.js", value_42, True)
        value_44 = _Cell(value_43)
        def value_45():
            def invoke():
                return fn____npm_cache_packages_e149b34141797f1bdf_75bee06038(state)
            def clone():
                return value_45()
            return _Function(fn____npm_cache_packages_e149b34141797f1bdf_75bee06038, invoke, clone, state._function_code(fn____npm_cache_packages_e149b34141797f1bdf_75bee06038), (state, ))
        value_46 = value_45()
        value_47 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleIndirec_2dea440c3b(state, "$input", "$input", "../core/index.js", value_46, True)
        value_48 = _Cell(value_47)
        def value_49():
            def invoke():
                return fn____npm_cache_packages_e149b34141797f1bdf_75bee06038(state)
            def clone():
                return value_49()
            return _Function(fn____npm_cache_packages_e149b34141797f1bdf_75bee06038, invoke, clone, state._function_code(fn____npm_cache_packages_e149b34141797f1bdf_75bee06038), (state, ))
        value_50 = value_49()
        value_51 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleIndirec_2dea440c3b(state, "$brand", "$brand", "../core/index.js", value_50, True)
        value_52 = _Cell(value_51)
        def value_53():
            def invoke():
                return fn____npm_cache_packages_e149b34141797f1bdf_75bee06038(state)
            def clone():
                return value_53()
            return _Function(fn____npm_cache_packages_e149b34141797f1bdf_75bee06038, invoke, clone, state._function_code(fn____npm_cache_packages_e149b34141797f1bdf_75bee06038), (state, ))
        value_54 = value_53()
        value_55 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleIndirec_2dea440c3b(state, "clone", "clone", "../core/index.js", value_54, True)
        value_56 = _Cell(value_55)
        def value_57():
            def invoke():
                return fn____npm_cache_packages_e149b34141797f1bdf_75bee06038(state)
            def clone():
                return value_57()
            return _Function(fn____npm_cache_packages_e149b34141797f1bdf_75bee06038, invoke, clone, state._function_code(fn____npm_cache_packages_e149b34141797f1bdf_75bee06038), (state, ))
        value_58 = value_57()
        value_59 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleIndirec_2dea440c3b(state, "regexes", "regexes", "../core/index.js", value_58, True)
        value_60 = _Cell(value_59)
        def value_61():
            def invoke():
                return fn____npm_cache_packages_e149b34141797f1bdf_75bee06038(state)
            def clone():
                return value_61()
            return _Function(fn____npm_cache_packages_e149b34141797f1bdf_75bee06038, invoke, clone, state._function_code(fn____npm_cache_packages_e149b34141797f1bdf_75bee06038), (state, ))
        value_62 = value_61()
        value_63 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleIndirec_2dea440c3b(state, "treeifyError", "treeifyError", "../core/index.js", value_62, True)
        value_64 = _Cell(value_63)
        def value_65():
            def invoke():
                return fn____npm_cache_packages_e149b34141797f1bdf_75bee06038(state)
            def clone():
                return value_65()
            return _Function(fn____npm_cache_packages_e149b34141797f1bdf_75bee06038, invoke, clone, state._function_code(fn____npm_cache_packages_e149b34141797f1bdf_75bee06038), (state, ))
        value_66 = value_65()
        value_67 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleIndirec_2dea440c3b(state, "prettifyError", "prettifyError", "../core/index.js", value_66, True)
        value_68 = _Cell(value_67)
        def value_69():
            def invoke():
                return fn____npm_cache_packages_e149b34141797f1bdf_75bee06038(state)
            def clone():
                return value_69()
            return _Function(fn____npm_cache_packages_e149b34141797f1bdf_75bee06038, invoke, clone, state._function_code(fn____npm_cache_packages_e149b34141797f1bdf_75bee06038), (state, ))
        value_70 = value_69()
        value_71 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleIndirec_2dea440c3b(state, "formatError", "formatError", "../core/index.js", value_70, True)
        value_72 = _Cell(value_71)
        def value_73():
            def invoke():
                return fn____npm_cache_packages_e149b34141797f1bdf_75bee06038(state)
            def clone():
                return value_73()
            return _Function(fn____npm_cache_packages_e149b34141797f1bdf_75bee06038, invoke, clone, state._function_code(fn____npm_cache_packages_e149b34141797f1bdf_75bee06038), (state, ))
        value_74 = value_73()
        value_75 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleIndirec_2dea440c3b(state, "flattenError", "flattenError", "../core/index.js", value_74, True)
        value_76 = _Cell(value_75)
        def value_77():
            def invoke():
                return fn____npm_cache_packages_e149b34141797f1bdf_75bee06038(state)
            def clone():
                return value_77()
            return _Function(fn____npm_cache_packages_e149b34141797f1bdf_75bee06038, invoke, clone, state._function_code(fn____npm_cache_packages_e149b34141797f1bdf_75bee06038), (state, ))
        value_78 = value_77()
        value_79 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleIndirec_2dea440c3b(state, "TimePrecision", "TimePrecision", "../core/index.js", value_78, True)
        value_80 = _Cell(value_79)
        def value_81():
            def invoke():
                return fn____npm_cache_packages_e149b34141797f1bdf_75bee06038(state)
            def clone():
                return value_81()
            return _Function(fn____npm_cache_packages_e149b34141797f1bdf_75bee06038, invoke, clone, state._function_code(fn____npm_cache_packages_e149b34141797f1bdf_75bee06038), (state, ))
        value_82 = value_81()
        value_83 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleIndirec_2dea440c3b(state, "util", "util", "../core/index.js", value_82, True)
        value_84 = _Cell(value_83)
        def value_85():
            def invoke():
                return fn____npm_cache_packages_e149b34141797f1bdf_75bee06038(state)
            def clone():
                return value_85()
            return _Function(fn____npm_cache_packages_e149b34141797f1bdf_75bee06038, invoke, clone, state._function_code(fn____npm_cache_packages_e149b34141797f1bdf_75bee06038), (state, ))
        value_86 = value_85()
        value_87 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleIndirec_2dea440c3b(state, "NEVER", "NEVER", "../core/index.js", value_86, True)
        value_88 = _Cell(value_87)
        def value_89():
            def invoke():
                return fn____npm_cache_packages_e149b34141797f1bdf_75bee06038(state)
            def clone():
                return value_89()
            return _Function(fn____npm_cache_packages_e149b34141797f1bdf_75bee06038, invoke, clone, state._function_code(fn____npm_cache_packages_e149b34141797f1bdf_75bee06038), (state, ))
        value_90 = value_89()
        value_91 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleIndirec_2dea440c3b(state, "INVALID", "INVALID", "../core/index.js", value_90, True)
        value_92 = _Cell(value_91)
        def value_93():
            def invoke():
                return fn____npm_cache_packages_e149b34141797f1bdf_75bee06038(state)
            def clone():
                return value_93()
            return _Function(fn____npm_cache_packages_e149b34141797f1bdf_75bee06038, invoke, clone, state._function_code(fn____npm_cache_packages_e149b34141797f1bdf_75bee06038), (state, ))
        value_94 = value_93()
        value_95 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleIndirec_2dea440c3b(state, "toZod", "toZod", "../core/index.js", value_94, True)
        value_96 = _Cell(value_95)
        def value_97():
            def invoke():
                return fn____npm_cache_packages_e149b34141797f1bdf_75bee06038(state)
            def clone():
                return value_97()
            return _Function(fn____npm_cache_packages_e149b34141797f1bdf_75bee06038, invoke, clone, state._function_code(fn____npm_cache_packages_e149b34141797f1bdf_75bee06038), (state, ))
        value_98 = value_97()
        value_99 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleIndirec_2dea440c3b(state, "compile", "compile", "../core/index.js", value_98, True)
        value_100 = _Cell(value_99)
        def value_101():
            def invoke():
                return fn____npm_cache_packages_e149b34141797f1bdf_75bee06038(state)
            def clone():
                return value_101()
            return _Function(fn____npm_cache_packages_e149b34141797f1bdf_75bee06038, invoke, clone, state._function_code(fn____npm_cache_packages_e149b34141797f1bdf_75bee06038), (state, ))
        value_102 = value_101()
        value_103 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleIndirec_2dea440c3b(state, "withParser", "withParser", "../core/index.js", value_102, True)
        value_104 = _Cell(value_103)
        def value_105():
            def invoke():
                return fn____npm_cache_packages_e149b34141797f1bdf_75bee06038(state)
            def clone():
                return value_105()
            return _Function(fn____npm_cache_packages_e149b34141797f1bdf_75bee06038, invoke, clone, state._function_code(fn____npm_cache_packages_e149b34141797f1bdf_75bee06038), (state, ))
        value_106 = value_105()
        value_107 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleIndirec_2dea440c3b(state, "ZodCompileAsyncError", "ZodCompileAsyncError", "../core/index.js", value_106, True)
        value_108 = _Cell(value_107)
        def value_109():
            def invoke():
                return fn____npm_cache_packages_e149b34141797f1bdf_75bee06038(state)
            def clone():
                return value_109()
            return _Function(fn____npm_cache_packages_e149b34141797f1bdf_75bee06038, invoke, clone, state._function_code(fn____npm_cache_packages_e149b34141797f1bdf_75bee06038), (state, ))
        value_110 = value_109()
        value_111 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleIndirec_2dea440c3b(state, "ZodCompileUnsupportedError", "ZodCompileUnsupportedError", "../core/index.js", value_110, True)
        value_112 = _Cell(value_111)
        def value_113():
            def invoke():
                return fn____npm_cache_packages_e149b34141797f1bdf_75bee06038(state)
            def clone():
                return value_113()
            return _Function(fn____npm_cache_packages_e149b34141797f1bdf_75bee06038, invoke, clone, state._function_code(fn____npm_cache_packages_e149b34141797f1bdf_75bee06038), (state, ))
        value_114 = value_113()
        value_115 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleIndirec_2dea440c3b(state, "getDiscriminatedOption", "getDiscriminatedOption", "../core/index.js", value_114, True)
        value_116 = _Cell(value_115)
        def value_117():
            def invoke():
                return fn____npm_cache_packages_e149b34141797f1bdf_b40f4aaeae(state)
            def clone():
                return value_117()
            return _Function(fn____npm_cache_packages_e149b34141797f1bdf_b40f4aaeae, invoke, clone, state._function_code(fn____npm_cache_packages_e149b34141797f1bdf_b40f4aaeae), (state, ))
        value_118 = value_117()
        value_119 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleIndirec_2dea440c3b(state, "toJSONSchema", "toJSONSchema", "../core/json-schema-processors.js", value_118, True)
        value_120 = _Cell(value_119)
        def value_121():
            def invoke():
                return fn____npm_cache_packages_e149b34141797f1bdf_1c981fdfaf(state)
            def clone():
                return value_121()
            return _Function(fn____npm_cache_packages_e149b34141797f1bdf_1c981fdfaf, invoke, clone, state._function_code(fn____npm_cache_packages_e149b34141797f1bdf_1c981fdfaf), (state, ))
        value_122 = value_121()
        value_123 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleIndirec_2dea440c3b(state, "fromJSONSchema", "fromJSONSchema", "./from-json-schema.js", value_122, True)
        value_124 = _Cell(value_123)
        def value_125():
            def invoke():
                return fn____npm_cache_packages_e149b34141797f1bdf_9200adedcd(state)
            def clone():
                return value_125()
            return _Function(fn____npm_cache_packages_e149b34141797f1bdf_9200adedcd, invoke, clone, state._function_code(fn____npm_cache_packages_e149b34141797f1bdf_9200adedcd), (state, ))
        value_126 = value_125()
        value_127 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleIndirec_2dea440c3b(state, "deepPartial", "deepPartial", "./deep-partial.js", value_126, True)
        value_128 = _Cell(value_127)
        def value_129():
            def invoke():
                return fn____npm_cache_packages_e149b34141797f1bdf_d02670f625(state)
            def clone():
                return value_129()
            return _Function(fn____npm_cache_packages_e149b34141797f1bdf_d02670f625, invoke, clone, state._function_code(fn____npm_cache_packages_e149b34141797f1bdf_d02670f625), (state, ))
        value_130 = value_129()
        value_131 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleIndirec_2dea440c3b(state, "input", "input", "./in-out.js", value_130, True)
        value_132 = _Cell(value_131)
        def value_133():
            def invoke():
                return fn____npm_cache_packages_e149b34141797f1bdf_d02670f625(state)
            def clone():
                return value_133()
            return _Function(fn____npm_cache_packages_e149b34141797f1bdf_d02670f625, invoke, clone, state._function_code(fn____npm_cache_packages_e149b34141797f1bdf_d02670f625), (state, ))
        value_134 = value_133()
        value_135 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleIndirec_2dea440c3b(state, "output", "output", "./in-out.js", value_134, True)
        value_136 = _Cell(value_135)
        def value_137():
            def invoke():
                return fn____npm_cache_packages_e149b34141797f1bdf_9389db9a71(state)
            def clone():
                return value_137()
            return _Function(fn____npm_cache_packages_e149b34141797f1bdf_9389db9a71, invoke, clone, state._function_code(fn____npm_cache_packages_e149b34141797f1bdf_9389db9a71), (state, ))
        value_138 = value_137()
        value_139 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleNamespa_fe9f61f099(state, "locales", value_138, True)
        value_140 = _Cell(value_139)
        def value_141():
            def invoke():
                return fn____npm_cache_packages_e149b34141797f1bdf_992c1f1ee1(state)
            def clone():
                return value_141()
            return _Function(fn____npm_cache_packages_e149b34141797f1bdf_992c1f1ee1, invoke, clone, state._function_code(fn____npm_cache_packages_e149b34141797f1bdf_992c1f1ee1), (state, ))
        value_142 = value_141()
        value_143 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleIndirec_2dea440c3b(state, "ZodISODateTime", "ZodISODateTime", "./iso.js", value_142, True)
        value_144 = _Cell(value_143)
        def value_145():
            def invoke():
                return fn____npm_cache_packages_e149b34141797f1bdf_992c1f1ee1(state)
            def clone():
                return value_145()
            return _Function(fn____npm_cache_packages_e149b34141797f1bdf_992c1f1ee1, invoke, clone, state._function_code(fn____npm_cache_packages_e149b34141797f1bdf_992c1f1ee1), (state, ))
        value_146 = value_145()
        value_147 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleIndirec_2dea440c3b(state, "ZodISODate", "ZodISODate", "./iso.js", value_146, True)
        value_148 = _Cell(value_147)
        def value_149():
            def invoke():
                return fn____npm_cache_packages_e149b34141797f1bdf_992c1f1ee1(state)
            def clone():
                return value_149()
            return _Function(fn____npm_cache_packages_e149b34141797f1bdf_992c1f1ee1, invoke, clone, state._function_code(fn____npm_cache_packages_e149b34141797f1bdf_992c1f1ee1), (state, ))
        value_150 = value_149()
        value_151 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleIndirec_2dea440c3b(state, "ZodISOTime", "ZodISOTime", "./iso.js", value_150, True)
        value_152 = _Cell(value_151)
        def value_153():
            def invoke():
                return fn____npm_cache_packages_e149b34141797f1bdf_992c1f1ee1(state)
            def clone():
                return value_153()
            return _Function(fn____npm_cache_packages_e149b34141797f1bdf_992c1f1ee1, invoke, clone, state._function_code(fn____npm_cache_packages_e149b34141797f1bdf_992c1f1ee1), (state, ))
        value_154 = value_153()
        value_155 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleIndirec_2dea440c3b(state, "ZodISODuration", "ZodISODuration", "./iso.js", value_154, True)
        value_156 = _Cell(value_155)
        def value_157():
            def invoke():
                return fn____npm_cache_packages_e149b34141797f1bdf_992c1f1ee1(state)
            def clone():
                return value_157()
            return _Function(fn____npm_cache_packages_e149b34141797f1bdf_992c1f1ee1, invoke, clone, state._function_code(fn____npm_cache_packages_e149b34141797f1bdf_992c1f1ee1), (state, ))
        value_158 = value_157()
        value_159 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleNamespa_fe9f61f099(state, "iso", value_158, True)
        value_160 = _Cell(value_159)
        def value_161():
            def invoke():
                return fn____npm_cache_packages_e149b34141797f1bdf_ef1fe8c268(state)
            def clone():
                return value_161()
            return _Function(fn____npm_cache_packages_e149b34141797f1bdf_ef1fe8c268, invoke, clone, state._function_code(fn____npm_cache_packages_e149b34141797f1bdf_ef1fe8c268), (state, ))
        value_162 = value_161()
        value_163 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleNamespa_fe9f61f099(state, "coerce", value_162, True)
        value_164 = _Cell(value_163)
        value_165 = _Vector([value_4, value_8, value_12, value_16, value_20, value_24, value_28, value_32, value_36, value_40, value_44, value_48, value_52, value_56, value_60, value_64, value_68, value_72, value_76, value_80, value_84, value_88, value_92, value_96, value_100, value_104, value_108, value_112, value_116, value_120, value_124, value_128, value_132, value_136, value_140, value_144, value_148, value_152, value_156, value_160, value_164], 41)
        local_t2p_l2_2f5406a576_165 = _Cell(value_165)
        value_167 = local_t2p_l2_2f5406a576_165
        return value_167
        return None
    except _Return as returned:
        return returned.value

def fn____npm_cache_packages_e149b34141797f1bdf_412405f0d4(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_412405f0d4"
    try:
        value_1 = _Vector([], 0)
        local_t2p_l3_4724bf89c3_1 = _Cell(value_1)
        value_3 = local_t2p_l3_4724bf89c3_1
        return value_3
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_75bee06038 = False
def fn____npm_cache_packages_e149b34141797f1bdf_75bee06038(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_75bee06038"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_75bee06038, unit_6b5c5ea96b87
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_75bee06038:
        from pcc_npm_zod.units.v4.core import index_0c60495e46 as unit_6b5c5ea96b87
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_75bee06038 = True
    _leaf_result = None
    value_1 = state.global____npm_cache_packages_e149b34141797f1bdf_add16e8266
    value_1 = value_1._value if not value_1._state else value_1.get()
    _leaf_result = value_1
    return _leaf_result

_linked_fn____npm_cache_packages_e149b34141797f1bdf_8629ce1cc2 = False
def fn____npm_cache_packages_e149b34141797f1bdf_8629ce1cc2(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_8629ce1cc2"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_8629ce1cc2, unit_00eb3e0eb282
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_8629ce1cc2:
        from pcc_npm_zod.units.v4.classic import schemas_9c70400467 as unit_00eb3e0eb282
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_8629ce1cc2 = True
    _leaf_result = None
    value_1 = state.global____npm_cache_packages_e149b34141797f1bdf_e2436104be
    value_1 = value_1._value if not value_1._state else value_1.get()
    _leaf_result = value_1
    return _leaf_result

_linked_fn____npm_cache_packages_e149b34141797f1bdf_cfeffeeb83 = False
def fn____npm_cache_packages_e149b34141797f1bdf_cfeffeeb83(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_cfeffeeb83"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_cfeffeeb83, unit_9afd73769868
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_cfeffeeb83:
        from pcc_npm_zod.units.v4.classic import checks_5618dc4382 as unit_9afd73769868
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_cfeffeeb83 = True
    _leaf_result = None
    value_1 = state.global____npm_cache_packages_e149b34141797f1bdf_39709d3d23
    value_1 = value_1._value if not value_1._state else value_1.get()
    _leaf_result = value_1
    return _leaf_result

_linked_fn____npm_cache_packages_e149b34141797f1bdf_147c81424d = False
def fn____npm_cache_packages_e149b34141797f1bdf_147c81424d(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_147c81424d"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_147c81424d, unit_d91a9847a795
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_147c81424d:
        from pcc_npm_zod.units.v4.classic import errors_597d1f3f0f as unit_d91a9847a795
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_147c81424d = True
    _leaf_result = None
    value_1 = state.global____npm_cache_packages_e149b34141797f1bdf_8d48d6f1ae
    value_1 = value_1._value if not value_1._state else value_1.get()
    _leaf_result = value_1
    return _leaf_result

_linked_fn____npm_cache_packages_e149b34141797f1bdf_451130051d = False
def fn____npm_cache_packages_e149b34141797f1bdf_451130051d(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_451130051d"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_451130051d, unit_7c32103ba8d2
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_451130051d:
        from pcc_npm_zod.units.v4.classic import parse_22b990672e as unit_7c32103ba8d2
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_451130051d = True
    _leaf_result = None
    value_1 = state.global____npm_cache_packages_e149b34141797f1bdf_86da4499d0
    value_1 = value_1._value if not value_1._state else value_1.get()
    _leaf_result = value_1
    return _leaf_result

_linked_fn____npm_cache_packages_e149b34141797f1bdf_1a9202ddea = False
def fn____npm_cache_packages_e149b34141797f1bdf_1a9202ddea(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_1a9202ddea"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_1a9202ddea, unit_1d9518e42f7b
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_1a9202ddea:
        from pcc_npm_zod.units.v4.classic import compat_159ef84add as unit_1d9518e42f7b
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_1a9202ddea = True
    _leaf_result = None
    value_1 = state.global____npm_cache_packages_e149b34141797f1bdf_ed023918ed
    value_1 = value_1._value if not value_1._state else value_1.get()
    _leaf_result = value_1
    return _leaf_result

_linked_fn____npm_cache_packages_e149b34141797f1bdf_b40f4aaeae = False
def fn____npm_cache_packages_e149b34141797f1bdf_b40f4aaeae(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_b40f4aaeae"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_b40f4aaeae, unit_0ff292b212bb
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_b40f4aaeae:
        from pcc_npm_zod.units.v4.core import json_schema_processors_4f9652e92f as unit_0ff292b212bb
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_b40f4aaeae = True
    _leaf_result = None
    value_1 = state.global____npm_cache_packages_e149b34141797f1bdf_c7617a175f
    value_1 = value_1._value if not value_1._state else value_1.get()
    _leaf_result = value_1
    return _leaf_result

_linked_fn____npm_cache_packages_e149b34141797f1bdf_1c981fdfaf = False
def fn____npm_cache_packages_e149b34141797f1bdf_1c981fdfaf(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_1c981fdfaf"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_1c981fdfaf, unit_2b3d16df7014
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_1c981fdfaf:
        from pcc_npm_zod.units.v4.classic import from_json_schema_3cc29ff9e8 as unit_2b3d16df7014
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_1c981fdfaf = True
    _leaf_result = None
    value_1 = state.global____npm_cache_packages_e149b34141797f1bdf_9049425792
    value_1 = value_1._value if not value_1._state else value_1.get()
    _leaf_result = value_1
    return _leaf_result

_linked_fn____npm_cache_packages_e149b34141797f1bdf_9200adedcd = False
def fn____npm_cache_packages_e149b34141797f1bdf_9200adedcd(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_9200adedcd"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_9200adedcd, unit_dbadecc550b7
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_9200adedcd:
        from pcc_npm_zod.units.v4.classic import deep_partial_69b4c43ddb as unit_dbadecc550b7
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_9200adedcd = True
    _leaf_result = None
    value_1 = state.global____npm_cache_packages_e149b34141797f1bdf_588880bf78
    value_1 = value_1._value if not value_1._state else value_1.get()
    _leaf_result = value_1
    return _leaf_result

_linked_fn____npm_cache_packages_e149b34141797f1bdf_d02670f625 = False
def fn____npm_cache_packages_e149b34141797f1bdf_d02670f625(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_d02670f625"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_d02670f625, unit_7d3140b805aa
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_d02670f625:
        from pcc_npm_zod.units.v4.classic import in_out_7ca2d06aee as unit_7d3140b805aa
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_d02670f625 = True
    _leaf_result = None
    value_1 = state.global____npm_cache_packages_e149b34141797f1bdf_81bcc91b58
    value_1 = value_1._value if not value_1._state else value_1.get()
    _leaf_result = value_1
    return _leaf_result

_linked_fn____npm_cache_packages_e149b34141797f1bdf_9389db9a71 = False
def fn____npm_cache_packages_e149b34141797f1bdf_9389db9a71(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_9389db9a71"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_9389db9a71, unit_4e69d8882927
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_9389db9a71:
        from pcc_npm_zod.units.v4.locales import index_d4b8b20f21 as unit_4e69d8882927
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_9389db9a71 = True
    _leaf_result = None
    value_1 = state.global____npm_cache_packages_e149b34141797f1bdf_d293eddad6
    value_1 = value_1._value if not value_1._state else value_1.get()
    _leaf_result = value_1
    return _leaf_result

_linked_fn____npm_cache_packages_e149b34141797f1bdf_992c1f1ee1 = False
def fn____npm_cache_packages_e149b34141797f1bdf_992c1f1ee1(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_992c1f1ee1"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_992c1f1ee1, unit_3fe9f79533a7
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_992c1f1ee1:
        from pcc_npm_zod.units.v4.classic import iso_464b8f7965 as unit_3fe9f79533a7
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_992c1f1ee1 = True
    _leaf_result = None
    value_1 = state.global____npm_cache_packages_e149b34141797f1bdf_77a01348fb
    value_1 = value_1._value if not value_1._state else value_1.get()
    _leaf_result = value_1
    return _leaf_result

_linked_fn____npm_cache_packages_e149b34141797f1bdf_ef1fe8c268 = False
def fn____npm_cache_packages_e149b34141797f1bdf_ef1fe8c268(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_ef1fe8c268"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_ef1fe8c268, unit_068874f43ec3
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_ef1fe8c268:
        from pcc_npm_zod.units.v4.classic import coerce_adfbb9c342 as unit_068874f43ec3
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_ef1fe8c268 = True
    _leaf_result = None
    value_1 = state.global____npm_cache_packages_e149b34141797f1bdf_dda787972c
    value_1 = value_1._value if not value_1._state else value_1.get()
    _leaf_result = value_1
    return _leaf_result

def fn____npm_cache_packages_e149b34141797f1bdf_ec951658f6(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_ec951658f6"
    _leaf_result = None
    value_1 = state.global____npm_cache_packages_e149b34141797f1bdf_1597e3a31d
    value_1 = value_1._value if not value_1._state else value_1.get()
    _leaf_result = value_1
    return _leaf_result

_linked_fn____npm_cache_packages_e149b34141797f1bdf_35843c8040 = False
def fn____npm_cache_packages_e149b34141797f1bdf_35843c8040(state) -> None:
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_35843c8040"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_35843c8040, unit_5f1acd6a945c, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_35843c8040:
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_35843c8040 = True
    try:
        value_1 = state.global____npm_cache_packages_e149b34141797f1bdf_1597e3a31d
        value_1 = value_1._value if not value_1._state else value_1.get()
        def value_2():
            def invoke():
                return fn____npm_cache_packages_e149b34141797f1bdf_8e316b0d1c(state)
            def clone():
                return value_2()
            return _Function(fn____npm_cache_packages_e149b34141797f1bdf_8e316b0d1c, invoke, clone, state._function_code(fn____npm_cache_packages_e149b34141797f1bdf_8e316b0d1c), (state, ))
        value_3 = value_2()
        def value_4():
            def invoke():
                return fn____npm_cache_packages_e149b34141797f1bdf_443e3340cf(state)
            def clone():
                return value_4()
            return _Function(fn____npm_cache_packages_e149b34141797f1bdf_443e3340cf, invoke, clone, state._function_code(fn____npm_cache_packages_e149b34141797f1bdf_443e3340cf), (state, ))
        value_5 = value_4()
        value_6 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleConfigure_4875__aba4a9a57c(state, value_1, value_3, value_5, True)
        value_7 = state.global____npm_cache_packages_e149b34141797f1bdf_1597e3a31d
        value_7 = value_7._value if not value_7._state else value_7.get()
        def value_8():
            def invoke():
                return fn____npm_cache_packages_e149b34141797f1bdf_7eff5bdf35(state)
            def clone():
                return value_8()
            return _Function(fn____npm_cache_packages_e149b34141797f1bdf_7eff5bdf35, invoke, clone, state._function_code(fn____npm_cache_packages_e149b34141797f1bdf_7eff5bdf35), (state, ))
        value_9 = value_8()
        def value_10():
            def invoke():
                return fn____npm_cache_packages_e149b34141797f1bdf_412405f0d4(state)
            def clone():
                return value_10()
            return _Function(fn____npm_cache_packages_e149b34141797f1bdf_412405f0d4, invoke, clone, state._function_code(fn____npm_cache_packages_e149b34141797f1bdf_412405f0d4), (state, ))
        value_11 = value_10()
        value_12 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleExports_e8b085077c(state, value_7, value_9, value_11, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_132615082a = False
def fn____npm_cache_packages_e149b34141797f1bdf_132615082a(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_132615082a"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_132615082a, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_132615082a:
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_132615082a = True
    try:
        value_1 = _Vector([], 0)
        local_t2p_l0_f2d30b3280_1 = _Cell(value_1)
        value_3 = local_t2p_l0_f2d30b3280_1
        value_4 = value_3
        value_5 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleNew_2069____adae88c456(state, value_4, True)
        return value_5
        return None
    except _Return as returned:
        return returned.value

def fn____npm_cache_packages_e149b34141797f1bdf_5e657b805e(state) -> None:
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_5e657b805e"
    try:
        value_1 = fn____npm_cache_packages_e149b34141797f1bdf_35843c8040(state)
        return value_1
        return None
    except _Return as returned:
        return returned.value
