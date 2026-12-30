# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_npm_zod._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_npm_zod import _values as _storage
def fn____npm_cache_packages_e149b34141797f1bdf_443e3340cf(state) -> None:
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_443e3340cf"
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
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
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            try:
                value_1 = state.global____npm_cache_packages_e149b34141797f1bdf_add16e8266.get()
                value_2 = _Cell(value_1)
                value_3 = state.global____npm_cache_packages_e149b34141797f1bdf_e2436104be.get()
                value_4 = _Cell(value_3)
                value_5 = state.global____npm_cache_packages_e149b34141797f1bdf_39709d3d23.get()
                value_6 = _Cell(value_5)
                value_7 = state.global____npm_cache_packages_e149b34141797f1bdf_8d48d6f1ae.get()
                value_8 = _Cell(value_7)
                value_9 = state.global____npm_cache_packages_e149b34141797f1bdf_86da4499d0.get()
                value_10 = _Cell(value_9)
                value_11 = state.global____npm_cache_packages_e149b34141797f1bdf_ed023918ed.get()
                value_12 = _Cell(value_11)
                value_13 = state.global____npm_cache_packages_e149b34141797f1bdf_add16e8266.get()
                value_14 = _Cell(value_13)
                value_15 = state.global____npm_cache_packages_e149b34141797f1bdf_c7617a175f.get()
                value_16 = _Cell(value_15)
                value_17 = state.global____npm_cache_packages_e149b34141797f1bdf_9049425792.get()
                value_18 = _Cell(value_17)
                value_19 = state.global____npm_cache_packages_e149b34141797f1bdf_588880bf78.get()
                value_20 = _Cell(value_19)
                value_21 = state.global____npm_cache_packages_e149b34141797f1bdf_81bcc91b58.get()
                value_22 = _Cell(value_21)
                value_23 = state.global____npm_cache_packages_e149b34141797f1bdf_d293eddad6.get()
                value_24 = _Cell(value_23)
                value_25 = state.global____npm_cache_packages_e149b34141797f1bdf_77a01348fb.get()
                value_26 = _Cell(value_25)
                value_27 = state.global____npm_cache_packages_e149b34141797f1bdf_77a01348fb.get()
                value_28 = _Cell(value_27)
                value_29 = state.global____npm_cache_packages_e149b34141797f1bdf_dda787972c.get()
                value_30 = _Cell(value_29)
                value_31 = _Vector([value_2, value_4, value_6, value_8, value_10, value_12, value_14, value_16, value_18, value_20, value_22, value_24, value_26, value_28, value_30], 15)
                local_t2p_l1_135d58562b_31 = _roots.bind(_Cell(value_31))
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                value_33 = local_t2p_l1_135d58562b_31
                _roots.operands[0].append(value_33)
                return value_33
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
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
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = state.global____npm_cache_packages_e149b34141797f1bdf_1597e3a31d.get()
                _stmt_stack[-1].append(value_1)
                value_2 = _Cell(value_1)
                _stmt_stack[-1].append(value_2)
                value_3 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleSetEntry_2655___ad1e06fb20(state, value_2)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_4 = state.global____npm_cache_packages_e149b34141797f1bdf_1597e3a31d.get()
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleLink_10_6092b55bac(state, value_5)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_7 = state.global____npm_cache_packages_e149b34141797f1bdf_1597e3a31d.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleStart_14678____e20f16cd43(state, value_8)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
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
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = _Cell("core")
                _stmt_stack[-1].append(value_1)
                def value_2():
                    def invoke():
                        return fn____npm_cache_packages_e149b34141797f1bdf_75bee06038(state)
                    def clone():
                        return value_2()
                    return _Function(fn____npm_cache_packages_e149b34141797f1bdf_75bee06038, invoke, clone, state._function_code(fn____npm_cache_packages_e149b34141797f1bdf_75bee06038), (state, ))
                value_3 = _roots.keep(value_2())
                value_4 = _Cell(value_3)
                _stmt_stack[-1].append(value_4)
                value_5 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleNamespa_fe9f61f099(state, value_1, value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                def value_7():
                    def invoke():
                        return fn____npm_cache_packages_e149b34141797f1bdf_8629ce1cc2(state)
                    def clone():
                        return value_7()
                    return _Function(fn____npm_cache_packages_e149b34141797f1bdf_8629ce1cc2, invoke, clone, state._function_code(fn____npm_cache_packages_e149b34141797f1bdf_8629ce1cc2), (state, ))
                value_8 = _roots.keep(value_7())
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleStarExp_dd0b2e1d67(state, value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                def value_12():
                    def invoke():
                        return fn____npm_cache_packages_e149b34141797f1bdf_cfeffeeb83(state)
                    def clone():
                        return value_12()
                    return _Function(fn____npm_cache_packages_e149b34141797f1bdf_cfeffeeb83, invoke, clone, state._function_code(fn____npm_cache_packages_e149b34141797f1bdf_cfeffeeb83), (state, ))
                value_13 = _roots.keep(value_12())
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleStarExp_dd0b2e1d67(state, value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(value_15)
                _stmt_stack[-1].append(value_16)
                def value_17():
                    def invoke():
                        return fn____npm_cache_packages_e149b34141797f1bdf_147c81424d(state)
                    def clone():
                        return value_17()
                    return _Function(fn____npm_cache_packages_e149b34141797f1bdf_147c81424d, invoke, clone, state._function_code(fn____npm_cache_packages_e149b34141797f1bdf_147c81424d), (state, ))
                value_18 = _roots.keep(value_17())
                value_19 = _Cell(value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleStarExp_dd0b2e1d67(state, value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell(value_20)
                _stmt_stack[-1].append(value_21)
                def value_22():
                    def invoke():
                        return fn____npm_cache_packages_e149b34141797f1bdf_451130051d(state)
                    def clone():
                        return value_22()
                    return _Function(fn____npm_cache_packages_e149b34141797f1bdf_451130051d, invoke, clone, state._function_code(fn____npm_cache_packages_e149b34141797f1bdf_451130051d), (state, ))
                value_23 = _roots.keep(value_22())
                value_24 = _Cell(value_23)
                _stmt_stack[-1].append(value_24)
                value_25 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleStarExp_dd0b2e1d67(state, value_24)
                _stmt_stack[-1].append(value_25)
                value_26 = _Cell(value_25)
                _stmt_stack[-1].append(value_26)
                def value_27():
                    def invoke():
                        return fn____npm_cache_packages_e149b34141797f1bdf_1a9202ddea(state)
                    def clone():
                        return value_27()
                    return _Function(fn____npm_cache_packages_e149b34141797f1bdf_1a9202ddea, invoke, clone, state._function_code(fn____npm_cache_packages_e149b34141797f1bdf_1a9202ddea), (state, ))
                value_28 = _roots.keep(value_27())
                value_29 = _Cell(value_28)
                _stmt_stack[-1].append(value_29)
                value_30 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleStarExp_dd0b2e1d67(state, value_29)
                _stmt_stack[-1].append(value_30)
                value_31 = _Cell(value_30)
                _stmt_stack[-1].append(value_31)
                value_32 = _Cell("globalRegistry")
                _stmt_stack[-1].append(value_32)
                value_33 = _Cell("globalRegistry")
                _stmt_stack[-1].append(value_33)
                value_34 = _Cell("../core/index.js")
                _stmt_stack[-1].append(value_34)
                def value_35():
                    def invoke():
                        return fn____npm_cache_packages_e149b34141797f1bdf_75bee06038(state)
                    def clone():
                        return value_35()
                    return _Function(fn____npm_cache_packages_e149b34141797f1bdf_75bee06038, invoke, clone, state._function_code(fn____npm_cache_packages_e149b34141797f1bdf_75bee06038), (state, ))
                value_36 = _roots.keep(value_35())
                value_37 = _Cell(value_36)
                _stmt_stack[-1].append(value_37)
                value_38 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleIndirec_2dea440c3b(state, value_32, value_33, value_34, value_37)
                _stmt_stack[-1].append(value_38)
                value_39 = _Cell(value_38)
                _stmt_stack[-1].append(value_39)
                value_40 = _Cell("registry")
                _stmt_stack[-1].append(value_40)
                value_41 = _Cell("registry")
                _stmt_stack[-1].append(value_41)
                value_42 = _Cell("../core/index.js")
                _stmt_stack[-1].append(value_42)
                def value_43():
                    def invoke():
                        return fn____npm_cache_packages_e149b34141797f1bdf_75bee06038(state)
                    def clone():
                        return value_43()
                    return _Function(fn____npm_cache_packages_e149b34141797f1bdf_75bee06038, invoke, clone, state._function_code(fn____npm_cache_packages_e149b34141797f1bdf_75bee06038), (state, ))
                value_44 = _roots.keep(value_43())
                value_45 = _Cell(value_44)
                _stmt_stack[-1].append(value_45)
                value_46 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleIndirec_2dea440c3b(state, value_40, value_41, value_42, value_45)
                _stmt_stack[-1].append(value_46)
                value_47 = _Cell(value_46)
                _stmt_stack[-1].append(value_47)
                value_48 = _Cell("config")
                _stmt_stack[-1].append(value_48)
                value_49 = _Cell("config")
                _stmt_stack[-1].append(value_49)
                value_50 = _Cell("../core/index.js")
                _stmt_stack[-1].append(value_50)
                def value_51():
                    def invoke():
                        return fn____npm_cache_packages_e149b34141797f1bdf_75bee06038(state)
                    def clone():
                        return value_51()
                    return _Function(fn____npm_cache_packages_e149b34141797f1bdf_75bee06038, invoke, clone, state._function_code(fn____npm_cache_packages_e149b34141797f1bdf_75bee06038), (state, ))
                value_52 = _roots.keep(value_51())
                value_53 = _Cell(value_52)
                _stmt_stack[-1].append(value_53)
                value_54 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleIndirec_2dea440c3b(state, value_48, value_49, value_50, value_53)
                _stmt_stack[-1].append(value_54)
                value_55 = _Cell(value_54)
                _stmt_stack[-1].append(value_55)
                value_56 = _Cell("memoizer")
                _stmt_stack[-1].append(value_56)
                value_57 = _Cell("memoizer")
                _stmt_stack[-1].append(value_57)
                value_58 = _Cell("../core/index.js")
                _stmt_stack[-1].append(value_58)
                def value_59():
                    def invoke():
                        return fn____npm_cache_packages_e149b34141797f1bdf_75bee06038(state)
                    def clone():
                        return value_59()
                    return _Function(fn____npm_cache_packages_e149b34141797f1bdf_75bee06038, invoke, clone, state._function_code(fn____npm_cache_packages_e149b34141797f1bdf_75bee06038), (state, ))
                value_60 = _roots.keep(value_59())
                value_61 = _Cell(value_60)
                _stmt_stack[-1].append(value_61)
                value_62 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleIndirec_2dea440c3b(state, value_56, value_57, value_58, value_61)
                _stmt_stack[-1].append(value_62)
                value_63 = _Cell(value_62)
                _stmt_stack[-1].append(value_63)
                value_64 = _Cell("$output")
                _stmt_stack[-1].append(value_64)
                value_65 = _Cell("$output")
                _stmt_stack[-1].append(value_65)
                value_66 = _Cell("../core/index.js")
                _stmt_stack[-1].append(value_66)
                def value_67():
                    def invoke():
                        return fn____npm_cache_packages_e149b34141797f1bdf_75bee06038(state)
                    def clone():
                        return value_67()
                    return _Function(fn____npm_cache_packages_e149b34141797f1bdf_75bee06038, invoke, clone, state._function_code(fn____npm_cache_packages_e149b34141797f1bdf_75bee06038), (state, ))
                value_68 = _roots.keep(value_67())
                value_69 = _Cell(value_68)
                _stmt_stack[-1].append(value_69)
                value_70 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleIndirec_2dea440c3b(state, value_64, value_65, value_66, value_69)
                _stmt_stack[-1].append(value_70)
                value_71 = _Cell(value_70)
                _stmt_stack[-1].append(value_71)
                value_72 = _Cell("$input")
                _stmt_stack[-1].append(value_72)
                value_73 = _Cell("$input")
                _stmt_stack[-1].append(value_73)
                value_74 = _Cell("../core/index.js")
                _stmt_stack[-1].append(value_74)
                def value_75():
                    def invoke():
                        return fn____npm_cache_packages_e149b34141797f1bdf_75bee06038(state)
                    def clone():
                        return value_75()
                    return _Function(fn____npm_cache_packages_e149b34141797f1bdf_75bee06038, invoke, clone, state._function_code(fn____npm_cache_packages_e149b34141797f1bdf_75bee06038), (state, ))
                value_76 = _roots.keep(value_75())
                value_77 = _Cell(value_76)
                _stmt_stack[-1].append(value_77)
                value_78 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleIndirec_2dea440c3b(state, value_72, value_73, value_74, value_77)
                _stmt_stack[-1].append(value_78)
                value_79 = _Cell(value_78)
                _stmt_stack[-1].append(value_79)
                value_80 = _Cell("$brand")
                _stmt_stack[-1].append(value_80)
                value_81 = _Cell("$brand")
                _stmt_stack[-1].append(value_81)
                value_82 = _Cell("../core/index.js")
                _stmt_stack[-1].append(value_82)
                def value_83():
                    def invoke():
                        return fn____npm_cache_packages_e149b34141797f1bdf_75bee06038(state)
                    def clone():
                        return value_83()
                    return _Function(fn____npm_cache_packages_e149b34141797f1bdf_75bee06038, invoke, clone, state._function_code(fn____npm_cache_packages_e149b34141797f1bdf_75bee06038), (state, ))
                value_84 = _roots.keep(value_83())
                value_85 = _Cell(value_84)
                _stmt_stack[-1].append(value_85)
                value_86 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleIndirec_2dea440c3b(state, value_80, value_81, value_82, value_85)
                _stmt_stack[-1].append(value_86)
                value_87 = _Cell(value_86)
                _stmt_stack[-1].append(value_87)
                value_88 = _Cell("clone")
                _stmt_stack[-1].append(value_88)
                value_89 = _Cell("clone")
                _stmt_stack[-1].append(value_89)
                value_90 = _Cell("../core/index.js")
                _stmt_stack[-1].append(value_90)
                def value_91():
                    def invoke():
                        return fn____npm_cache_packages_e149b34141797f1bdf_75bee06038(state)
                    def clone():
                        return value_91()
                    return _Function(fn____npm_cache_packages_e149b34141797f1bdf_75bee06038, invoke, clone, state._function_code(fn____npm_cache_packages_e149b34141797f1bdf_75bee06038), (state, ))
                value_92 = _roots.keep(value_91())
                value_93 = _Cell(value_92)
                _stmt_stack[-1].append(value_93)
                value_94 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleIndirec_2dea440c3b(state, value_88, value_89, value_90, value_93)
                _stmt_stack[-1].append(value_94)
                value_95 = _Cell(value_94)
                _stmt_stack[-1].append(value_95)
                value_96 = _Cell("regexes")
                _stmt_stack[-1].append(value_96)
                value_97 = _Cell("regexes")
                _stmt_stack[-1].append(value_97)
                value_98 = _Cell("../core/index.js")
                _stmt_stack[-1].append(value_98)
                def value_99():
                    def invoke():
                        return fn____npm_cache_packages_e149b34141797f1bdf_75bee06038(state)
                    def clone():
                        return value_99()
                    return _Function(fn____npm_cache_packages_e149b34141797f1bdf_75bee06038, invoke, clone, state._function_code(fn____npm_cache_packages_e149b34141797f1bdf_75bee06038), (state, ))
                value_100 = _roots.keep(value_99())
                value_101 = _Cell(value_100)
                _stmt_stack[-1].append(value_101)
                value_102 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleIndirec_2dea440c3b(state, value_96, value_97, value_98, value_101)
                _stmt_stack[-1].append(value_102)
                value_103 = _Cell(value_102)
                _stmt_stack[-1].append(value_103)
                value_104 = _Cell("treeifyError")
                _stmt_stack[-1].append(value_104)
                value_105 = _Cell("treeifyError")
                _stmt_stack[-1].append(value_105)
                value_106 = _Cell("../core/index.js")
                _stmt_stack[-1].append(value_106)
                def value_107():
                    def invoke():
                        return fn____npm_cache_packages_e149b34141797f1bdf_75bee06038(state)
                    def clone():
                        return value_107()
                    return _Function(fn____npm_cache_packages_e149b34141797f1bdf_75bee06038, invoke, clone, state._function_code(fn____npm_cache_packages_e149b34141797f1bdf_75bee06038), (state, ))
                value_108 = _roots.keep(value_107())
                value_109 = _Cell(value_108)
                _stmt_stack[-1].append(value_109)
                value_110 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleIndirec_2dea440c3b(state, value_104, value_105, value_106, value_109)
                _stmt_stack[-1].append(value_110)
                value_111 = _Cell(value_110)
                _stmt_stack[-1].append(value_111)
                value_112 = _Cell("prettifyError")
                _stmt_stack[-1].append(value_112)
                value_113 = _Cell("prettifyError")
                _stmt_stack[-1].append(value_113)
                value_114 = _Cell("../core/index.js")
                _stmt_stack[-1].append(value_114)
                def value_115():
                    def invoke():
                        return fn____npm_cache_packages_e149b34141797f1bdf_75bee06038(state)
                    def clone():
                        return value_115()
                    return _Function(fn____npm_cache_packages_e149b34141797f1bdf_75bee06038, invoke, clone, state._function_code(fn____npm_cache_packages_e149b34141797f1bdf_75bee06038), (state, ))
                value_116 = _roots.keep(value_115())
                value_117 = _Cell(value_116)
                _stmt_stack[-1].append(value_117)
                value_118 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleIndirec_2dea440c3b(state, value_112, value_113, value_114, value_117)
                _stmt_stack[-1].append(value_118)
                value_119 = _Cell(value_118)
                _stmt_stack[-1].append(value_119)
                value_120 = _Cell("formatError")
                _stmt_stack[-1].append(value_120)
                value_121 = _Cell("formatError")
                _stmt_stack[-1].append(value_121)
                value_122 = _Cell("../core/index.js")
                _stmt_stack[-1].append(value_122)
                def value_123():
                    def invoke():
                        return fn____npm_cache_packages_e149b34141797f1bdf_75bee06038(state)
                    def clone():
                        return value_123()
                    return _Function(fn____npm_cache_packages_e149b34141797f1bdf_75bee06038, invoke, clone, state._function_code(fn____npm_cache_packages_e149b34141797f1bdf_75bee06038), (state, ))
                value_124 = _roots.keep(value_123())
                value_125 = _Cell(value_124)
                _stmt_stack[-1].append(value_125)
                value_126 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleIndirec_2dea440c3b(state, value_120, value_121, value_122, value_125)
                _stmt_stack[-1].append(value_126)
                value_127 = _Cell(value_126)
                _stmt_stack[-1].append(value_127)
                value_128 = _Cell("flattenError")
                _stmt_stack[-1].append(value_128)
                value_129 = _Cell("flattenError")
                _stmt_stack[-1].append(value_129)
                value_130 = _Cell("../core/index.js")
                _stmt_stack[-1].append(value_130)
                def value_131():
                    def invoke():
                        return fn____npm_cache_packages_e149b34141797f1bdf_75bee06038(state)
                    def clone():
                        return value_131()
                    return _Function(fn____npm_cache_packages_e149b34141797f1bdf_75bee06038, invoke, clone, state._function_code(fn____npm_cache_packages_e149b34141797f1bdf_75bee06038), (state, ))
                value_132 = _roots.keep(value_131())
                value_133 = _Cell(value_132)
                _stmt_stack[-1].append(value_133)
                value_134 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleIndirec_2dea440c3b(state, value_128, value_129, value_130, value_133)
                _stmt_stack[-1].append(value_134)
                value_135 = _Cell(value_134)
                _stmt_stack[-1].append(value_135)
                value_136 = _Cell("TimePrecision")
                _stmt_stack[-1].append(value_136)
                value_137 = _Cell("TimePrecision")
                _stmt_stack[-1].append(value_137)
                value_138 = _Cell("../core/index.js")
                _stmt_stack[-1].append(value_138)
                def value_139():
                    def invoke():
                        return fn____npm_cache_packages_e149b34141797f1bdf_75bee06038(state)
                    def clone():
                        return value_139()
                    return _Function(fn____npm_cache_packages_e149b34141797f1bdf_75bee06038, invoke, clone, state._function_code(fn____npm_cache_packages_e149b34141797f1bdf_75bee06038), (state, ))
                value_140 = _roots.keep(value_139())
                value_141 = _Cell(value_140)
                _stmt_stack[-1].append(value_141)
                value_142 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleIndirec_2dea440c3b(state, value_136, value_137, value_138, value_141)
                _stmt_stack[-1].append(value_142)
                value_143 = _Cell(value_142)
                _stmt_stack[-1].append(value_143)
                value_144 = _Cell("util")
                _stmt_stack[-1].append(value_144)
                value_145 = _Cell("util")
                _stmt_stack[-1].append(value_145)
                value_146 = _Cell("../core/index.js")
                _stmt_stack[-1].append(value_146)
                def value_147():
                    def invoke():
                        return fn____npm_cache_packages_e149b34141797f1bdf_75bee06038(state)
                    def clone():
                        return value_147()
                    return _Function(fn____npm_cache_packages_e149b34141797f1bdf_75bee06038, invoke, clone, state._function_code(fn____npm_cache_packages_e149b34141797f1bdf_75bee06038), (state, ))
                value_148 = _roots.keep(value_147())
                value_149 = _Cell(value_148)
                _stmt_stack[-1].append(value_149)
                value_150 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleIndirec_2dea440c3b(state, value_144, value_145, value_146, value_149)
                _stmt_stack[-1].append(value_150)
                value_151 = _Cell(value_150)
                _stmt_stack[-1].append(value_151)
                value_152 = _Cell("NEVER")
                _stmt_stack[-1].append(value_152)
                value_153 = _Cell("NEVER")
                _stmt_stack[-1].append(value_153)
                value_154 = _Cell("../core/index.js")
                _stmt_stack[-1].append(value_154)
                def value_155():
                    def invoke():
                        return fn____npm_cache_packages_e149b34141797f1bdf_75bee06038(state)
                    def clone():
                        return value_155()
                    return _Function(fn____npm_cache_packages_e149b34141797f1bdf_75bee06038, invoke, clone, state._function_code(fn____npm_cache_packages_e149b34141797f1bdf_75bee06038), (state, ))
                value_156 = _roots.keep(value_155())
                value_157 = _Cell(value_156)
                _stmt_stack[-1].append(value_157)
                value_158 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleIndirec_2dea440c3b(state, value_152, value_153, value_154, value_157)
                _stmt_stack[-1].append(value_158)
                value_159 = _Cell(value_158)
                _stmt_stack[-1].append(value_159)
                value_160 = _Cell("INVALID")
                _stmt_stack[-1].append(value_160)
                value_161 = _Cell("INVALID")
                _stmt_stack[-1].append(value_161)
                value_162 = _Cell("../core/index.js")
                _stmt_stack[-1].append(value_162)
                def value_163():
                    def invoke():
                        return fn____npm_cache_packages_e149b34141797f1bdf_75bee06038(state)
                    def clone():
                        return value_163()
                    return _Function(fn____npm_cache_packages_e149b34141797f1bdf_75bee06038, invoke, clone, state._function_code(fn____npm_cache_packages_e149b34141797f1bdf_75bee06038), (state, ))
                value_164 = _roots.keep(value_163())
                value_165 = _Cell(value_164)
                _stmt_stack[-1].append(value_165)
                value_166 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleIndirec_2dea440c3b(state, value_160, value_161, value_162, value_165)
                _stmt_stack[-1].append(value_166)
                value_167 = _Cell(value_166)
                _stmt_stack[-1].append(value_167)
                value_168 = _Cell("toZod")
                _stmt_stack[-1].append(value_168)
                value_169 = _Cell("toZod")
                _stmt_stack[-1].append(value_169)
                value_170 = _Cell("../core/index.js")
                _stmt_stack[-1].append(value_170)
                def value_171():
                    def invoke():
                        return fn____npm_cache_packages_e149b34141797f1bdf_75bee06038(state)
                    def clone():
                        return value_171()
                    return _Function(fn____npm_cache_packages_e149b34141797f1bdf_75bee06038, invoke, clone, state._function_code(fn____npm_cache_packages_e149b34141797f1bdf_75bee06038), (state, ))
                value_172 = _roots.keep(value_171())
                value_173 = _Cell(value_172)
                _stmt_stack[-1].append(value_173)
                value_174 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleIndirec_2dea440c3b(state, value_168, value_169, value_170, value_173)
                _stmt_stack[-1].append(value_174)
                value_175 = _Cell(value_174)
                _stmt_stack[-1].append(value_175)
                value_176 = _Cell("compile")
                _stmt_stack[-1].append(value_176)
                value_177 = _Cell("compile")
                _stmt_stack[-1].append(value_177)
                value_178 = _Cell("../core/index.js")
                _stmt_stack[-1].append(value_178)
                def value_179():
                    def invoke():
                        return fn____npm_cache_packages_e149b34141797f1bdf_75bee06038(state)
                    def clone():
                        return value_179()
                    return _Function(fn____npm_cache_packages_e149b34141797f1bdf_75bee06038, invoke, clone, state._function_code(fn____npm_cache_packages_e149b34141797f1bdf_75bee06038), (state, ))
                value_180 = _roots.keep(value_179())
                value_181 = _Cell(value_180)
                _stmt_stack[-1].append(value_181)
                value_182 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleIndirec_2dea440c3b(state, value_176, value_177, value_178, value_181)
                _stmt_stack[-1].append(value_182)
                value_183 = _Cell(value_182)
                _stmt_stack[-1].append(value_183)
                value_184 = _Cell("withParser")
                _stmt_stack[-1].append(value_184)
                value_185 = _Cell("withParser")
                _stmt_stack[-1].append(value_185)
                value_186 = _Cell("../core/index.js")
                _stmt_stack[-1].append(value_186)
                def value_187():
                    def invoke():
                        return fn____npm_cache_packages_e149b34141797f1bdf_75bee06038(state)
                    def clone():
                        return value_187()
                    return _Function(fn____npm_cache_packages_e149b34141797f1bdf_75bee06038, invoke, clone, state._function_code(fn____npm_cache_packages_e149b34141797f1bdf_75bee06038), (state, ))
                value_188 = _roots.keep(value_187())
                value_189 = _Cell(value_188)
                _stmt_stack[-1].append(value_189)
                value_190 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleIndirec_2dea440c3b(state, value_184, value_185, value_186, value_189)
                _stmt_stack[-1].append(value_190)
                value_191 = _Cell(value_190)
                _stmt_stack[-1].append(value_191)
                value_192 = _Cell("ZodCompileAsyncError")
                _stmt_stack[-1].append(value_192)
                value_193 = _Cell("ZodCompileAsyncError")
                _stmt_stack[-1].append(value_193)
                value_194 = _Cell("../core/index.js")
                _stmt_stack[-1].append(value_194)
                def value_195():
                    def invoke():
                        return fn____npm_cache_packages_e149b34141797f1bdf_75bee06038(state)
                    def clone():
                        return value_195()
                    return _Function(fn____npm_cache_packages_e149b34141797f1bdf_75bee06038, invoke, clone, state._function_code(fn____npm_cache_packages_e149b34141797f1bdf_75bee06038), (state, ))
                value_196 = _roots.keep(value_195())
                value_197 = _Cell(value_196)
                _stmt_stack[-1].append(value_197)
                value_198 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleIndirec_2dea440c3b(state, value_192, value_193, value_194, value_197)
                _stmt_stack[-1].append(value_198)
                value_199 = _Cell(value_198)
                _stmt_stack[-1].append(value_199)
                value_200 = _Cell("ZodCompileUnsupportedError")
                _stmt_stack[-1].append(value_200)
                value_201 = _Cell("ZodCompileUnsupportedError")
                _stmt_stack[-1].append(value_201)
                value_202 = _Cell("../core/index.js")
                _stmt_stack[-1].append(value_202)
                def value_203():
                    def invoke():
                        return fn____npm_cache_packages_e149b34141797f1bdf_75bee06038(state)
                    def clone():
                        return value_203()
                    return _Function(fn____npm_cache_packages_e149b34141797f1bdf_75bee06038, invoke, clone, state._function_code(fn____npm_cache_packages_e149b34141797f1bdf_75bee06038), (state, ))
                value_204 = _roots.keep(value_203())
                value_205 = _Cell(value_204)
                _stmt_stack[-1].append(value_205)
                value_206 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleIndirec_2dea440c3b(state, value_200, value_201, value_202, value_205)
                _stmt_stack[-1].append(value_206)
                value_207 = _Cell(value_206)
                _stmt_stack[-1].append(value_207)
                value_208 = _Cell("getDiscriminatedOption")
                _stmt_stack[-1].append(value_208)
                value_209 = _Cell("getDiscriminatedOption")
                _stmt_stack[-1].append(value_209)
                value_210 = _Cell("../core/index.js")
                _stmt_stack[-1].append(value_210)
                def value_211():
                    def invoke():
                        return fn____npm_cache_packages_e149b34141797f1bdf_75bee06038(state)
                    def clone():
                        return value_211()
                    return _Function(fn____npm_cache_packages_e149b34141797f1bdf_75bee06038, invoke, clone, state._function_code(fn____npm_cache_packages_e149b34141797f1bdf_75bee06038), (state, ))
                value_212 = _roots.keep(value_211())
                value_213 = _Cell(value_212)
                _stmt_stack[-1].append(value_213)
                value_214 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleIndirec_2dea440c3b(state, value_208, value_209, value_210, value_213)
                _stmt_stack[-1].append(value_214)
                value_215 = _Cell(value_214)
                _stmt_stack[-1].append(value_215)
                value_216 = _Cell("toJSONSchema")
                _stmt_stack[-1].append(value_216)
                value_217 = _Cell("toJSONSchema")
                _stmt_stack[-1].append(value_217)
                value_218 = _Cell("../core/json-schema-processors.js")
                _stmt_stack[-1].append(value_218)
                def value_219():
                    def invoke():
                        return fn____npm_cache_packages_e149b34141797f1bdf_b40f4aaeae(state)
                    def clone():
                        return value_219()
                    return _Function(fn____npm_cache_packages_e149b34141797f1bdf_b40f4aaeae, invoke, clone, state._function_code(fn____npm_cache_packages_e149b34141797f1bdf_b40f4aaeae), (state, ))
                value_220 = _roots.keep(value_219())
                value_221 = _Cell(value_220)
                _stmt_stack[-1].append(value_221)
                value_222 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleIndirec_2dea440c3b(state, value_216, value_217, value_218, value_221)
                _stmt_stack[-1].append(value_222)
                value_223 = _Cell(value_222)
                _stmt_stack[-1].append(value_223)
                value_224 = _Cell("fromJSONSchema")
                _stmt_stack[-1].append(value_224)
                value_225 = _Cell("fromJSONSchema")
                _stmt_stack[-1].append(value_225)
                value_226 = _Cell("./from-json-schema.js")
                _stmt_stack[-1].append(value_226)
                def value_227():
                    def invoke():
                        return fn____npm_cache_packages_e149b34141797f1bdf_1c981fdfaf(state)
                    def clone():
                        return value_227()
                    return _Function(fn____npm_cache_packages_e149b34141797f1bdf_1c981fdfaf, invoke, clone, state._function_code(fn____npm_cache_packages_e149b34141797f1bdf_1c981fdfaf), (state, ))
                value_228 = _roots.keep(value_227())
                value_229 = _Cell(value_228)
                _stmt_stack[-1].append(value_229)
                value_230 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleIndirec_2dea440c3b(state, value_224, value_225, value_226, value_229)
                _stmt_stack[-1].append(value_230)
                value_231 = _Cell(value_230)
                _stmt_stack[-1].append(value_231)
                value_232 = _Cell("deepPartial")
                _stmt_stack[-1].append(value_232)
                value_233 = _Cell("deepPartial")
                _stmt_stack[-1].append(value_233)
                value_234 = _Cell("./deep-partial.js")
                _stmt_stack[-1].append(value_234)
                def value_235():
                    def invoke():
                        return fn____npm_cache_packages_e149b34141797f1bdf_9200adedcd(state)
                    def clone():
                        return value_235()
                    return _Function(fn____npm_cache_packages_e149b34141797f1bdf_9200adedcd, invoke, clone, state._function_code(fn____npm_cache_packages_e149b34141797f1bdf_9200adedcd), (state, ))
                value_236 = _roots.keep(value_235())
                value_237 = _Cell(value_236)
                _stmt_stack[-1].append(value_237)
                value_238 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleIndirec_2dea440c3b(state, value_232, value_233, value_234, value_237)
                _stmt_stack[-1].append(value_238)
                value_239 = _Cell(value_238)
                _stmt_stack[-1].append(value_239)
                value_240 = _Cell("input")
                _stmt_stack[-1].append(value_240)
                value_241 = _Cell("input")
                _stmt_stack[-1].append(value_241)
                value_242 = _Cell("./in-out.js")
                _stmt_stack[-1].append(value_242)
                def value_243():
                    def invoke():
                        return fn____npm_cache_packages_e149b34141797f1bdf_d02670f625(state)
                    def clone():
                        return value_243()
                    return _Function(fn____npm_cache_packages_e149b34141797f1bdf_d02670f625, invoke, clone, state._function_code(fn____npm_cache_packages_e149b34141797f1bdf_d02670f625), (state, ))
                value_244 = _roots.keep(value_243())
                value_245 = _Cell(value_244)
                _stmt_stack[-1].append(value_245)
                value_246 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleIndirec_2dea440c3b(state, value_240, value_241, value_242, value_245)
                _stmt_stack[-1].append(value_246)
                value_247 = _Cell(value_246)
                _stmt_stack[-1].append(value_247)
                value_248 = _Cell("output")
                _stmt_stack[-1].append(value_248)
                value_249 = _Cell("output")
                _stmt_stack[-1].append(value_249)
                value_250 = _Cell("./in-out.js")
                _stmt_stack[-1].append(value_250)
                def value_251():
                    def invoke():
                        return fn____npm_cache_packages_e149b34141797f1bdf_d02670f625(state)
                    def clone():
                        return value_251()
                    return _Function(fn____npm_cache_packages_e149b34141797f1bdf_d02670f625, invoke, clone, state._function_code(fn____npm_cache_packages_e149b34141797f1bdf_d02670f625), (state, ))
                value_252 = _roots.keep(value_251())
                value_253 = _Cell(value_252)
                _stmt_stack[-1].append(value_253)
                value_254 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleIndirec_2dea440c3b(state, value_248, value_249, value_250, value_253)
                _stmt_stack[-1].append(value_254)
                value_255 = _Cell(value_254)
                _stmt_stack[-1].append(value_255)
                value_256 = _Cell("locales")
                _stmt_stack[-1].append(value_256)
                def value_257():
                    def invoke():
                        return fn____npm_cache_packages_e149b34141797f1bdf_9389db9a71(state)
                    def clone():
                        return value_257()
                    return _Function(fn____npm_cache_packages_e149b34141797f1bdf_9389db9a71, invoke, clone, state._function_code(fn____npm_cache_packages_e149b34141797f1bdf_9389db9a71), (state, ))
                value_258 = _roots.keep(value_257())
                value_259 = _Cell(value_258)
                _stmt_stack[-1].append(value_259)
                value_260 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleNamespa_fe9f61f099(state, value_256, value_259)
                _stmt_stack[-1].append(value_260)
                value_261 = _Cell(value_260)
                _stmt_stack[-1].append(value_261)
                value_262 = _Cell("ZodISODateTime")
                _stmt_stack[-1].append(value_262)
                value_263 = _Cell("ZodISODateTime")
                _stmt_stack[-1].append(value_263)
                value_264 = _Cell("./iso.js")
                _stmt_stack[-1].append(value_264)
                def value_265():
                    def invoke():
                        return fn____npm_cache_packages_e149b34141797f1bdf_992c1f1ee1(state)
                    def clone():
                        return value_265()
                    return _Function(fn____npm_cache_packages_e149b34141797f1bdf_992c1f1ee1, invoke, clone, state._function_code(fn____npm_cache_packages_e149b34141797f1bdf_992c1f1ee1), (state, ))
                value_266 = _roots.keep(value_265())
                value_267 = _Cell(value_266)
                _stmt_stack[-1].append(value_267)
                value_268 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleIndirec_2dea440c3b(state, value_262, value_263, value_264, value_267)
                _stmt_stack[-1].append(value_268)
                value_269 = _Cell(value_268)
                _stmt_stack[-1].append(value_269)
                value_270 = _Cell("ZodISODate")
                _stmt_stack[-1].append(value_270)
                value_271 = _Cell("ZodISODate")
                _stmt_stack[-1].append(value_271)
                value_272 = _Cell("./iso.js")
                _stmt_stack[-1].append(value_272)
                def value_273():
                    def invoke():
                        return fn____npm_cache_packages_e149b34141797f1bdf_992c1f1ee1(state)
                    def clone():
                        return value_273()
                    return _Function(fn____npm_cache_packages_e149b34141797f1bdf_992c1f1ee1, invoke, clone, state._function_code(fn____npm_cache_packages_e149b34141797f1bdf_992c1f1ee1), (state, ))
                value_274 = _roots.keep(value_273())
                value_275 = _Cell(value_274)
                _stmt_stack[-1].append(value_275)
                value_276 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleIndirec_2dea440c3b(state, value_270, value_271, value_272, value_275)
                _stmt_stack[-1].append(value_276)
                value_277 = _Cell(value_276)
                _stmt_stack[-1].append(value_277)
                value_278 = _Cell("ZodISOTime")
                _stmt_stack[-1].append(value_278)
                value_279 = _Cell("ZodISOTime")
                _stmt_stack[-1].append(value_279)
                value_280 = _Cell("./iso.js")
                _stmt_stack[-1].append(value_280)
                def value_281():
                    def invoke():
                        return fn____npm_cache_packages_e149b34141797f1bdf_992c1f1ee1(state)
                    def clone():
                        return value_281()
                    return _Function(fn____npm_cache_packages_e149b34141797f1bdf_992c1f1ee1, invoke, clone, state._function_code(fn____npm_cache_packages_e149b34141797f1bdf_992c1f1ee1), (state, ))
                value_282 = _roots.keep(value_281())
                value_283 = _Cell(value_282)
                _stmt_stack[-1].append(value_283)
                value_284 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleIndirec_2dea440c3b(state, value_278, value_279, value_280, value_283)
                _stmt_stack[-1].append(value_284)
                value_285 = _Cell(value_284)
                _stmt_stack[-1].append(value_285)
                value_286 = _Cell("ZodISODuration")
                _stmt_stack[-1].append(value_286)
                value_287 = _Cell("ZodISODuration")
                _stmt_stack[-1].append(value_287)
                value_288 = _Cell("./iso.js")
                _stmt_stack[-1].append(value_288)
                def value_289():
                    def invoke():
                        return fn____npm_cache_packages_e149b34141797f1bdf_992c1f1ee1(state)
                    def clone():
                        return value_289()
                    return _Function(fn____npm_cache_packages_e149b34141797f1bdf_992c1f1ee1, invoke, clone, state._function_code(fn____npm_cache_packages_e149b34141797f1bdf_992c1f1ee1), (state, ))
                value_290 = _roots.keep(value_289())
                value_291 = _Cell(value_290)
                _stmt_stack[-1].append(value_291)
                value_292 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleIndirec_2dea440c3b(state, value_286, value_287, value_288, value_291)
                _stmt_stack[-1].append(value_292)
                value_293 = _Cell(value_292)
                _stmt_stack[-1].append(value_293)
                value_294 = _Cell("iso")
                _stmt_stack[-1].append(value_294)
                def value_295():
                    def invoke():
                        return fn____npm_cache_packages_e149b34141797f1bdf_992c1f1ee1(state)
                    def clone():
                        return value_295()
                    return _Function(fn____npm_cache_packages_e149b34141797f1bdf_992c1f1ee1, invoke, clone, state._function_code(fn____npm_cache_packages_e149b34141797f1bdf_992c1f1ee1), (state, ))
                value_296 = _roots.keep(value_295())
                value_297 = _Cell(value_296)
                _stmt_stack[-1].append(value_297)
                value_298 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleNamespa_fe9f61f099(state, value_294, value_297)
                _stmt_stack[-1].append(value_298)
                value_299 = _Cell(value_298)
                _stmt_stack[-1].append(value_299)
                value_300 = _Cell("coerce")
                _stmt_stack[-1].append(value_300)
                def value_301():
                    def invoke():
                        return fn____npm_cache_packages_e149b34141797f1bdf_ef1fe8c268(state)
                    def clone():
                        return value_301()
                    return _Function(fn____npm_cache_packages_e149b34141797f1bdf_ef1fe8c268, invoke, clone, state._function_code(fn____npm_cache_packages_e149b34141797f1bdf_ef1fe8c268), (state, ))
                value_302 = _roots.keep(value_301())
                value_303 = _Cell(value_302)
                _stmt_stack[-1].append(value_303)
                value_304 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleNamespa_fe9f61f099(state, value_300, value_303)
                _stmt_stack[-1].append(value_304)
                value_305 = _Cell(value_304)
                _stmt_stack[-1].append(value_305)
                value_306 = _roots.keep(_Vector([value_6, value_11, value_16, value_21, value_26, value_31, value_39, value_47, value_55, value_63, value_71, value_79, value_87, value_95, value_103, value_111, value_119, value_127, value_135, value_143, value_151, value_159, value_167, value_175, value_183, value_191, value_199, value_207, value_215, value_223, value_231, value_239, value_247, value_255, value_261, value_269, value_277, value_285, value_293, value_299, value_305], 41))
                local_t2p_l2_2f5406a576_306 = _roots.bind(_Cell(value_306))
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                value_308 = local_t2p_l2_2f5406a576_306
                _roots.operands[0].append(value_308)
                return value_308
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

def fn____npm_cache_packages_e149b34141797f1bdf_412405f0d4(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_412405f0d4"
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            try:
                value_1 = _Vector([], 0)
                local_t2p_l3_4724bf89c3_1 = _roots.bind(_Cell(value_1))
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                value_3 = local_t2p_l3_4724bf89c3_1
                _roots.operands[0].append(value_3)
                return value_3
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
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
    with state._heap.lock:
        _leaf_result = None
        try:
            value_1 = state.global____npm_cache_packages_e149b34141797f1bdf_add16e8266.get()
            _leaf_result = value_1
            return _leaf_result
        finally:
            state._heap.poll((state, _leaf_result))

_linked_fn____npm_cache_packages_e149b34141797f1bdf_8629ce1cc2 = False
def fn____npm_cache_packages_e149b34141797f1bdf_8629ce1cc2(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_8629ce1cc2"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_8629ce1cc2, unit_00eb3e0eb282
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_8629ce1cc2:
        from pcc_npm_zod.units.v4.classic import schemas_9c70400467 as unit_00eb3e0eb282
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_8629ce1cc2 = True
    with state._heap.lock:
        _leaf_result = None
        try:
            value_1 = state.global____npm_cache_packages_e149b34141797f1bdf_e2436104be.get()
            _leaf_result = value_1
            return _leaf_result
        finally:
            state._heap.poll((state, _leaf_result))

_linked_fn____npm_cache_packages_e149b34141797f1bdf_cfeffeeb83 = False
def fn____npm_cache_packages_e149b34141797f1bdf_cfeffeeb83(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_cfeffeeb83"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_cfeffeeb83, unit_9afd73769868
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_cfeffeeb83:
        from pcc_npm_zod.units.v4.classic import checks_5618dc4382 as unit_9afd73769868
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_cfeffeeb83 = True
    with state._heap.lock:
        _leaf_result = None
        try:
            value_1 = state.global____npm_cache_packages_e149b34141797f1bdf_39709d3d23.get()
            _leaf_result = value_1
            return _leaf_result
        finally:
            state._heap.poll((state, _leaf_result))

_linked_fn____npm_cache_packages_e149b34141797f1bdf_147c81424d = False
def fn____npm_cache_packages_e149b34141797f1bdf_147c81424d(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_147c81424d"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_147c81424d, unit_d91a9847a795
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_147c81424d:
        from pcc_npm_zod.units.v4.classic import errors_597d1f3f0f as unit_d91a9847a795
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_147c81424d = True
    with state._heap.lock:
        _leaf_result = None
        try:
            value_1 = state.global____npm_cache_packages_e149b34141797f1bdf_8d48d6f1ae.get()
            _leaf_result = value_1
            return _leaf_result
        finally:
            state._heap.poll((state, _leaf_result))

_linked_fn____npm_cache_packages_e149b34141797f1bdf_451130051d = False
def fn____npm_cache_packages_e149b34141797f1bdf_451130051d(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_451130051d"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_451130051d, unit_7c32103ba8d2
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_451130051d:
        from pcc_npm_zod.units.v4.classic import parse_22b990672e as unit_7c32103ba8d2
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_451130051d = True
    with state._heap.lock:
        _leaf_result = None
        try:
            value_1 = state.global____npm_cache_packages_e149b34141797f1bdf_86da4499d0.get()
            _leaf_result = value_1
            return _leaf_result
        finally:
            state._heap.poll((state, _leaf_result))

_linked_fn____npm_cache_packages_e149b34141797f1bdf_1a9202ddea = False
def fn____npm_cache_packages_e149b34141797f1bdf_1a9202ddea(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_1a9202ddea"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_1a9202ddea, unit_1d9518e42f7b
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_1a9202ddea:
        from pcc_npm_zod.units.v4.classic import compat_159ef84add as unit_1d9518e42f7b
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_1a9202ddea = True
    with state._heap.lock:
        _leaf_result = None
        try:
            value_1 = state.global____npm_cache_packages_e149b34141797f1bdf_ed023918ed.get()
            _leaf_result = value_1
            return _leaf_result
        finally:
            state._heap.poll((state, _leaf_result))

_linked_fn____npm_cache_packages_e149b34141797f1bdf_b40f4aaeae = False
def fn____npm_cache_packages_e149b34141797f1bdf_b40f4aaeae(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_b40f4aaeae"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_b40f4aaeae, unit_0ff292b212bb
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_b40f4aaeae:
        from pcc_npm_zod.units.v4.core import json_schema_processors_4f9652e92f as unit_0ff292b212bb
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_b40f4aaeae = True
    with state._heap.lock:
        _leaf_result = None
        try:
            value_1 = state.global____npm_cache_packages_e149b34141797f1bdf_c7617a175f.get()
            _leaf_result = value_1
            return _leaf_result
        finally:
            state._heap.poll((state, _leaf_result))

_linked_fn____npm_cache_packages_e149b34141797f1bdf_1c981fdfaf = False
def fn____npm_cache_packages_e149b34141797f1bdf_1c981fdfaf(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_1c981fdfaf"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_1c981fdfaf, unit_2b3d16df7014
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_1c981fdfaf:
        from pcc_npm_zod.units.v4.classic import from_json_schema_3cc29ff9e8 as unit_2b3d16df7014
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_1c981fdfaf = True
    with state._heap.lock:
        _leaf_result = None
        try:
            value_1 = state.global____npm_cache_packages_e149b34141797f1bdf_9049425792.get()
            _leaf_result = value_1
            return _leaf_result
        finally:
            state._heap.poll((state, _leaf_result))

_linked_fn____npm_cache_packages_e149b34141797f1bdf_9200adedcd = False
def fn____npm_cache_packages_e149b34141797f1bdf_9200adedcd(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_9200adedcd"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_9200adedcd, unit_dbadecc550b7
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_9200adedcd:
        from pcc_npm_zod.units.v4.classic import deep_partial_69b4c43ddb as unit_dbadecc550b7
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_9200adedcd = True
    with state._heap.lock:
        _leaf_result = None
        try:
            value_1 = state.global____npm_cache_packages_e149b34141797f1bdf_588880bf78.get()
            _leaf_result = value_1
            return _leaf_result
        finally:
            state._heap.poll((state, _leaf_result))

_linked_fn____npm_cache_packages_e149b34141797f1bdf_d02670f625 = False
def fn____npm_cache_packages_e149b34141797f1bdf_d02670f625(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_d02670f625"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_d02670f625, unit_7d3140b805aa
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_d02670f625:
        from pcc_npm_zod.units.v4.classic import in_out_7ca2d06aee as unit_7d3140b805aa
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_d02670f625 = True
    with state._heap.lock:
        _leaf_result = None
        try:
            value_1 = state.global____npm_cache_packages_e149b34141797f1bdf_81bcc91b58.get()
            _leaf_result = value_1
            return _leaf_result
        finally:
            state._heap.poll((state, _leaf_result))

_linked_fn____npm_cache_packages_e149b34141797f1bdf_9389db9a71 = False
def fn____npm_cache_packages_e149b34141797f1bdf_9389db9a71(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_9389db9a71"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_9389db9a71, unit_4e69d8882927
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_9389db9a71:
        from pcc_npm_zod.units.v4.locales import index_d4b8b20f21 as unit_4e69d8882927
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_9389db9a71 = True
    with state._heap.lock:
        _leaf_result = None
        try:
            value_1 = state.global____npm_cache_packages_e149b34141797f1bdf_d293eddad6.get()
            _leaf_result = value_1
            return _leaf_result
        finally:
            state._heap.poll((state, _leaf_result))

_linked_fn____npm_cache_packages_e149b34141797f1bdf_992c1f1ee1 = False
def fn____npm_cache_packages_e149b34141797f1bdf_992c1f1ee1(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_992c1f1ee1"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_992c1f1ee1, unit_3fe9f79533a7
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_992c1f1ee1:
        from pcc_npm_zod.units.v4.classic import iso_464b8f7965 as unit_3fe9f79533a7
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_992c1f1ee1 = True
    with state._heap.lock:
        _leaf_result = None
        try:
            value_1 = state.global____npm_cache_packages_e149b34141797f1bdf_77a01348fb.get()
            _leaf_result = value_1
            return _leaf_result
        finally:
            state._heap.poll((state, _leaf_result))

_linked_fn____npm_cache_packages_e149b34141797f1bdf_ef1fe8c268 = False
def fn____npm_cache_packages_e149b34141797f1bdf_ef1fe8c268(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_ef1fe8c268"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_ef1fe8c268, unit_068874f43ec3
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_ef1fe8c268:
        from pcc_npm_zod.units.v4.classic import coerce_adfbb9c342 as unit_068874f43ec3
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_ef1fe8c268 = True
    with state._heap.lock:
        _leaf_result = None
        try:
            value_1 = state.global____npm_cache_packages_e149b34141797f1bdf_dda787972c.get()
            _leaf_result = value_1
            return _leaf_result
        finally:
            state._heap.poll((state, _leaf_result))

def fn____npm_cache_packages_e149b34141797f1bdf_ec951658f6(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_ec951658f6"
    with state._heap.lock:
        _leaf_result = None
        try:
            value_1 = state.global____npm_cache_packages_e149b34141797f1bdf_1597e3a31d.get()
            _leaf_result = value_1
            return _leaf_result
        finally:
            state._heap.poll((state, _leaf_result))

_linked_fn____npm_cache_packages_e149b34141797f1bdf_35843c8040 = False
def fn____npm_cache_packages_e149b34141797f1bdf_35843c8040(state) -> None:
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_35843c8040"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_35843c8040, unit_5f1acd6a945c, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_35843c8040:
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_35843c8040 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = state.global____npm_cache_packages_e149b34141797f1bdf_1597e3a31d.get()
                _stmt_stack[-1].append(value_1)
                value_2 = _Cell(value_1)
                _stmt_stack[-1].append(value_2)
                def value_3():
                    def invoke():
                        return fn____npm_cache_packages_e149b34141797f1bdf_8e316b0d1c(state)
                    def clone():
                        return value_3()
                    return _Function(fn____npm_cache_packages_e149b34141797f1bdf_8e316b0d1c, invoke, clone, state._function_code(fn____npm_cache_packages_e149b34141797f1bdf_8e316b0d1c), (state, ))
                value_4 = _roots.keep(value_3())
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                def value_6():
                    def invoke():
                        return fn____npm_cache_packages_e149b34141797f1bdf_443e3340cf(state)
                    def clone():
                        return value_6()
                    return _Function(fn____npm_cache_packages_e149b34141797f1bdf_443e3340cf, invoke, clone, state._function_code(fn____npm_cache_packages_e149b34141797f1bdf_443e3340cf), (state, ))
                value_7 = _roots.keep(value_6())
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleConfigure_4875__aba4a9a57c(state, value_2, value_5, value_8)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_10 = state.global____npm_cache_packages_e149b34141797f1bdf_1597e3a31d.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                def value_12():
                    def invoke():
                        return fn____npm_cache_packages_e149b34141797f1bdf_7eff5bdf35(state)
                    def clone():
                        return value_12()
                    return _Function(fn____npm_cache_packages_e149b34141797f1bdf_7eff5bdf35, invoke, clone, state._function_code(fn____npm_cache_packages_e149b34141797f1bdf_7eff5bdf35), (state, ))
                value_13 = _roots.keep(value_12())
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                def value_15():
                    def invoke():
                        return fn____npm_cache_packages_e149b34141797f1bdf_412405f0d4(state)
                    def clone():
                        return value_15()
                    return _Function(fn____npm_cache_packages_e149b34141797f1bdf_412405f0d4, invoke, clone, state._function_code(fn____npm_cache_packages_e149b34141797f1bdf_412405f0d4), (state, ))
                value_16 = _roots.keep(value_15())
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleExports_e8b085077c(state, value_11, value_14, value_17)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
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
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    try:
                        value_1 = _Vector([], 0)
                        local_t2p_l0_f2d30b3280_1 = _roots.bind(_Cell(value_1))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_3 = _roots.keep(local_t2p_l0_f2d30b3280_1)
                    value_4 = value_3
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleNew_2069____adae88c456(state, value_5)
                _stmt_stack[-1].append(value_6)
                _roots.operands[0].append(value_6)
                return value_6
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

def fn____npm_cache_packages_e149b34141797f1bdf_5e657b805e(state) -> None:
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_5e657b805e"
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = fn____npm_cache_packages_e149b34141797f1bdf_35843c8040(state)
                return value_1
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value
