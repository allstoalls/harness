# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_npm_zod._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_npm_zod import _values as _storage
def fn____npm_cache_packages_e149b34141797f1bdf_fb286da1b4(state) -> None:
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_fb286da1b4"
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            return None
        except _Return as returned:
            return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_b87e5c7758 = False
def fn____npm_cache_packages_e149b34141797f1bdf_b87e5c7758(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_b87e5c7758"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_b87e5c7758, unit_05c5b9600a1d, unit_0fd696333616, unit_0ff292b212bb, unit_1cd8e40752bf, unit_1f8f930b2f25, unit_27fa1200fdb8, unit_2fd2b32da27f, unit_4e69d8882927, unit_53c7f5009b29, unit_54ba92d0e240, unit_6748c8aed5c7, unit_75a29e424bc1, unit_8b34cb6ffd73, unit_b38cc031affa, unit_b46ff0af19d6, unit_c6a971e3d376, unit_cf0af30de88f, unit_cf4162918c00
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_b87e5c7758:
        from pcc_npm_zod.units.v4.core import core_16267fbb1d as unit_05c5b9600a1d
        from pcc_npm_zod.units.v4.core import regexes_101d5256ec as unit_0fd696333616
        from pcc_npm_zod.units.v4.core import json_schema_processors_4f9652e92f as unit_0ff292b212bb
        from pcc_npm_zod.units.v4.core import to_json_schema_2660ebdc59 as unit_1cd8e40752bf
        from pcc_npm_zod.units.v4.core import json_schema_generator_bcbdc066f3 as unit_1f8f930b2f25
        from pcc_npm_zod.units.v4.core import util_ddfb7f8cc2 as unit_27fa1200fdb8
        from pcc_npm_zod.units.v4.core import compile_d5b4072fe4 as unit_2fd2b32da27f
        from pcc_npm_zod.units.v4.locales import index_d4b8b20f21 as unit_4e69d8882927
        from pcc_npm_zod.units.v4.core import versions_39423045f3 as unit_53c7f5009b29
        from pcc_npm_zod.units.v4.core import doc_560fa9d200 as unit_54ba92d0e240
        from pcc_npm_zod.units.v4.core import errors_9b5c07b2a9 as unit_6748c8aed5c7
        from pcc_npm_zod.units.v4.core import api_34f12ea972 as unit_75a29e424bc1
        from pcc_npm_zod.units.v4.core import memoizer_1af7200af7 as unit_8b34cb6ffd73
        from pcc_npm_zod.units.v4.core import json_schema_699ef15e50 as unit_b38cc031affa
        from pcc_npm_zod.units.v4.core import parse_3bee6becd9 as unit_b46ff0af19d6
        from pcc_npm_zod.units.v4.core import registries_6ce8e88ea1 as unit_c6a971e3d376
        from pcc_npm_zod.units.v4.core import checks_200a5b4b9e as unit_cf0af30de88f
        from pcc_npm_zod.units.v4.core import schemas_204971f2e2 as unit_cf4162918c00
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_b87e5c7758 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            try:
                value_1 = state.global____npm_cache_packages_e149b34141797f1bdf_63a5eda812.get()
                value_2 = _Cell(value_1)
                value_3 = state.global____npm_cache_packages_e149b34141797f1bdf_06a3969473.get()
                value_4 = _Cell(value_3)
                value_5 = state.global____npm_cache_packages_e149b34141797f1bdf_f22ce6e7df.get()
                value_6 = _Cell(value_5)
                value_7 = state.global____npm_cache_packages_e149b34141797f1bdf_b1e0bcd850.get()
                value_8 = _Cell(value_7)
                value_9 = state.global____npm_cache_packages_e149b34141797f1bdf_3ee6bd47ec.get()
                value_10 = _Cell(value_9)
                value_11 = state.global____npm_cache_packages_e149b34141797f1bdf_8c89678a12.get()
                value_12 = _Cell(value_11)
                value_13 = state.global____npm_cache_packages_e149b34141797f1bdf_6b839e4cc7.get()
                value_14 = _Cell(value_13)
                value_15 = state.global____npm_cache_packages_e149b34141797f1bdf_c2a4b062bd.get()
                value_16 = _Cell(value_15)
                value_17 = state.global____npm_cache_packages_e149b34141797f1bdf_c2a4b062bd.get()
                value_18 = _Cell(value_17)
                value_19 = state.global____npm_cache_packages_e149b34141797f1bdf_9c2d3e7814.get()
                value_20 = _Cell(value_19)
                value_21 = state.global____npm_cache_packages_e149b34141797f1bdf_d293eddad6.get()
                value_22 = _Cell(value_21)
                value_23 = state.global____npm_cache_packages_e149b34141797f1bdf_43669fa668.get()
                value_24 = _Cell(value_23)
                value_25 = state.global____npm_cache_packages_e149b34141797f1bdf_f735a0e1ca.get()
                value_26 = _Cell(value_25)
                value_27 = state.global____npm_cache_packages_e149b34141797f1bdf_e940a98acd.get()
                value_28 = _Cell(value_27)
                value_29 = state.global____npm_cache_packages_e149b34141797f1bdf_7f2f5ed3bb.get()
                value_30 = _Cell(value_29)
                value_31 = state.global____npm_cache_packages_e149b34141797f1bdf_9f9ee1bdbc.get()
                value_32 = _Cell(value_31)
                value_33 = state.global____npm_cache_packages_e149b34141797f1bdf_c7617a175f.get()
                value_34 = _Cell(value_33)
                value_35 = state.global____npm_cache_packages_e149b34141797f1bdf_656c2a9411.get()
                value_36 = _Cell(value_35)
                value_37 = state.global____npm_cache_packages_e149b34141797f1bdf_84ddf0dadf.get()
                value_38 = _Cell(value_37)
                value_39 = _Vector([value_2, value_4, value_6, value_8, value_10, value_12, value_14, value_16, value_18, value_20, value_22, value_24, value_26, value_28, value_30, value_32, value_34, value_36, value_38], 19)
                local_t2p_l1_135d58562b_39 = _roots.bind(_Cell(value_39))
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                value_41 = local_t2p_l1_135d58562b_39
                _roots.operands[0].append(value_41)
                return value_41
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_d5e4f22c30 = False
def fn____npm_cache_packages_e149b34141797f1bdf_d5e4f22c30(state) -> None:
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_d5e4f22c30"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_d5e4f22c30, unit_5f1acd6a945c, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_d5e4f22c30:
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_d5e4f22c30 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = state.global____npm_cache_packages_e149b34141797f1bdf_add16e8266.get()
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
                value_4 = state.global____npm_cache_packages_e149b34141797f1bdf_add16e8266.get()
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
                value_7 = state.global____npm_cache_packages_e149b34141797f1bdf_add16e8266.get()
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_1c526d368c = False
def fn____npm_cache_packages_e149b34141797f1bdf_1c526d368c(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_1c526d368c"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_1c526d368c, unit_5f1acd6a945c
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_1c526d368c:
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_1c526d368c = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                def value_1():
                    def invoke():
                        return fn____npm_cache_packages_e149b34141797f1bdf_6737eb2aae(state)
                    def clone():
                        return value_1()
                    return _Function(fn____npm_cache_packages_e149b34141797f1bdf_6737eb2aae, invoke, clone, state._function_code(fn____npm_cache_packages_e149b34141797f1bdf_6737eb2aae), (state, ))
                value_2 = _roots.keep(value_1())
                value_3 = _Cell(value_2)
                _stmt_stack[-1].append(value_3)
                value_4 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleStarExp_dd0b2e1d67(state, value_3)
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                def value_6():
                    def invoke():
                        return fn____npm_cache_packages_e149b34141797f1bdf_d60037b728(state)
                    def clone():
                        return value_6()
                    return _Function(fn____npm_cache_packages_e149b34141797f1bdf_d60037b728, invoke, clone, state._function_code(fn____npm_cache_packages_e149b34141797f1bdf_d60037b728), (state, ))
                value_7 = _roots.keep(value_6())
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleStarExp_dd0b2e1d67(state, value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                def value_11():
                    def invoke():
                        return fn____npm_cache_packages_e149b34141797f1bdf_3935c5be36(state)
                    def clone():
                        return value_11()
                    return _Function(fn____npm_cache_packages_e149b34141797f1bdf_3935c5be36, invoke, clone, state._function_code(fn____npm_cache_packages_e149b34141797f1bdf_3935c5be36), (state, ))
                value_12 = _roots.keep(value_11())
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleStarExp_dd0b2e1d67(state, value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                def value_16():
                    def invoke():
                        return fn____npm_cache_packages_e149b34141797f1bdf_f977b3c6f4(state)
                    def clone():
                        return value_16()
                    return _Function(fn____npm_cache_packages_e149b34141797f1bdf_f977b3c6f4, invoke, clone, state._function_code(fn____npm_cache_packages_e149b34141797f1bdf_f977b3c6f4), (state, ))
                value_17 = _roots.keep(value_16())
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleStarExp_dd0b2e1d67(state, value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                def value_21():
                    def invoke():
                        return fn____npm_cache_packages_e149b34141797f1bdf_b52d3d6609(state)
                    def clone():
                        return value_21()
                    return _Function(fn____npm_cache_packages_e149b34141797f1bdf_b52d3d6609, invoke, clone, state._function_code(fn____npm_cache_packages_e149b34141797f1bdf_b52d3d6609), (state, ))
                value_22 = _roots.keep(value_21())
                value_23 = _Cell(value_22)
                _stmt_stack[-1].append(value_23)
                value_24 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleStarExp_dd0b2e1d67(state, value_23)
                _stmt_stack[-1].append(value_24)
                value_25 = _Cell(value_24)
                _stmt_stack[-1].append(value_25)
                def value_26():
                    def invoke():
                        return fn____npm_cache_packages_e149b34141797f1bdf_27a00adb4e(state)
                    def clone():
                        return value_26()
                    return _Function(fn____npm_cache_packages_e149b34141797f1bdf_27a00adb4e, invoke, clone, state._function_code(fn____npm_cache_packages_e149b34141797f1bdf_27a00adb4e), (state, ))
                value_27 = _roots.keep(value_26())
                value_28 = _Cell(value_27)
                _stmt_stack[-1].append(value_28)
                value_29 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleStarExp_dd0b2e1d67(state, value_28)
                _stmt_stack[-1].append(value_29)
                value_30 = _Cell(value_29)
                _stmt_stack[-1].append(value_30)
                def value_31():
                    def invoke():
                        return fn____npm_cache_packages_e149b34141797f1bdf_adafd17003(state)
                    def clone():
                        return value_31()
                    return _Function(fn____npm_cache_packages_e149b34141797f1bdf_adafd17003, invoke, clone, state._function_code(fn____npm_cache_packages_e149b34141797f1bdf_adafd17003), (state, ))
                value_32 = _roots.keep(value_31())
                value_33 = _Cell(value_32)
                _stmt_stack[-1].append(value_33)
                value_34 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleStarExp_dd0b2e1d67(state, value_33)
                _stmt_stack[-1].append(value_34)
                value_35 = _Cell(value_34)
                _stmt_stack[-1].append(value_35)
                value_36 = _Cell("util")
                _stmt_stack[-1].append(value_36)
                def value_37():
                    def invoke():
                        return fn____npm_cache_packages_e149b34141797f1bdf_3b61100f59(state)
                    def clone():
                        return value_37()
                    return _Function(fn____npm_cache_packages_e149b34141797f1bdf_3b61100f59, invoke, clone, state._function_code(fn____npm_cache_packages_e149b34141797f1bdf_3b61100f59), (state, ))
                value_38 = _roots.keep(value_37())
                value_39 = _Cell(value_38)
                _stmt_stack[-1].append(value_39)
                value_40 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleNamespa_fe9f61f099(state, value_36, value_39)
                _stmt_stack[-1].append(value_40)
                value_41 = _Cell(value_40)
                _stmt_stack[-1].append(value_41)
                value_42 = _Cell("toZod")
                _stmt_stack[-1].append(value_42)
                value_43 = _Cell("toZod")
                _stmt_stack[-1].append(value_43)
                value_44 = _Cell("./util.js")
                _stmt_stack[-1].append(value_44)
                def value_45():
                    def invoke():
                        return fn____npm_cache_packages_e149b34141797f1bdf_3b61100f59(state)
                    def clone():
                        return value_45()
                    return _Function(fn____npm_cache_packages_e149b34141797f1bdf_3b61100f59, invoke, clone, state._function_code(fn____npm_cache_packages_e149b34141797f1bdf_3b61100f59), (state, ))
                value_46 = _roots.keep(value_45())
                value_47 = _Cell(value_46)
                _stmt_stack[-1].append(value_47)
                value_48 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleIndirec_2dea440c3b(state, value_42, value_43, value_44, value_47)
                _stmt_stack[-1].append(value_48)
                value_49 = _Cell(value_48)
                _stmt_stack[-1].append(value_49)
                value_50 = _Cell("regexes")
                _stmt_stack[-1].append(value_50)
                def value_51():
                    def invoke():
                        return fn____npm_cache_packages_e149b34141797f1bdf_0c314c382d(state)
                    def clone():
                        return value_51()
                    return _Function(fn____npm_cache_packages_e149b34141797f1bdf_0c314c382d, invoke, clone, state._function_code(fn____npm_cache_packages_e149b34141797f1bdf_0c314c382d), (state, ))
                value_52 = _roots.keep(value_51())
                value_53 = _Cell(value_52)
                _stmt_stack[-1].append(value_53)
                value_54 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleNamespa_fe9f61f099(state, value_50, value_53)
                _stmt_stack[-1].append(value_54)
                value_55 = _Cell(value_54)
                _stmt_stack[-1].append(value_55)
                value_56 = _Cell("locales")
                _stmt_stack[-1].append(value_56)
                def value_57():
                    def invoke():
                        return fn____npm_cache_packages_e149b34141797f1bdf_375c1b1ac8(state)
                    def clone():
                        return value_57()
                    return _Function(fn____npm_cache_packages_e149b34141797f1bdf_375c1b1ac8, invoke, clone, state._function_code(fn____npm_cache_packages_e149b34141797f1bdf_375c1b1ac8), (state, ))
                value_58 = _roots.keep(value_57())
                value_59 = _Cell(value_58)
                _stmt_stack[-1].append(value_59)
                value_60 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleNamespa_fe9f61f099(state, value_56, value_59)
                _stmt_stack[-1].append(value_60)
                value_61 = _Cell(value_60)
                _stmt_stack[-1].append(value_61)
                def value_62():
                    def invoke():
                        return fn____npm_cache_packages_e149b34141797f1bdf_6f4ae74a86(state)
                    def clone():
                        return value_62()
                    return _Function(fn____npm_cache_packages_e149b34141797f1bdf_6f4ae74a86, invoke, clone, state._function_code(fn____npm_cache_packages_e149b34141797f1bdf_6f4ae74a86), (state, ))
                value_63 = _roots.keep(value_62())
                value_64 = _Cell(value_63)
                _stmt_stack[-1].append(value_64)
                value_65 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleStarExp_dd0b2e1d67(state, value_64)
                _stmt_stack[-1].append(value_65)
                value_66 = _Cell(value_65)
                _stmt_stack[-1].append(value_66)
                def value_67():
                    def invoke():
                        return fn____npm_cache_packages_e149b34141797f1bdf_80ce9686cc(state)
                    def clone():
                        return value_67()
                    return _Function(fn____npm_cache_packages_e149b34141797f1bdf_80ce9686cc, invoke, clone, state._function_code(fn____npm_cache_packages_e149b34141797f1bdf_80ce9686cc), (state, ))
                value_68 = _roots.keep(value_67())
                value_69 = _Cell(value_68)
                _stmt_stack[-1].append(value_69)
                value_70 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleStarExp_dd0b2e1d67(state, value_69)
                _stmt_stack[-1].append(value_70)
                value_71 = _Cell(value_70)
                _stmt_stack[-1].append(value_71)
                def value_72():
                    def invoke():
                        return fn____npm_cache_packages_e149b34141797f1bdf_6e87bfa147(state)
                    def clone():
                        return value_72()
                    return _Function(fn____npm_cache_packages_e149b34141797f1bdf_6e87bfa147, invoke, clone, state._function_code(fn____npm_cache_packages_e149b34141797f1bdf_6e87bfa147), (state, ))
                value_73 = _roots.keep(value_72())
                value_74 = _Cell(value_73)
                _stmt_stack[-1].append(value_74)
                value_75 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleStarExp_dd0b2e1d67(state, value_74)
                _stmt_stack[-1].append(value_75)
                value_76 = _Cell(value_75)
                _stmt_stack[-1].append(value_76)
                def value_77():
                    def invoke():
                        return fn____npm_cache_packages_e149b34141797f1bdf_bb60634b35(state)
                    def clone():
                        return value_77()
                    return _Function(fn____npm_cache_packages_e149b34141797f1bdf_bb60634b35, invoke, clone, state._function_code(fn____npm_cache_packages_e149b34141797f1bdf_bb60634b35), (state, ))
                value_78 = _roots.keep(value_77())
                value_79 = _Cell(value_78)
                _stmt_stack[-1].append(value_79)
                value_80 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleStarExp_dd0b2e1d67(state, value_79)
                _stmt_stack[-1].append(value_80)
                value_81 = _Cell(value_80)
                _stmt_stack[-1].append(value_81)
                def value_82():
                    def invoke():
                        return fn____npm_cache_packages_e149b34141797f1bdf_8b521f6918(state)
                    def clone():
                        return value_82()
                    return _Function(fn____npm_cache_packages_e149b34141797f1bdf_8b521f6918, invoke, clone, state._function_code(fn____npm_cache_packages_e149b34141797f1bdf_8b521f6918), (state, ))
                value_83 = _roots.keep(value_82())
                value_84 = _Cell(value_83)
                _stmt_stack[-1].append(value_84)
                value_85 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleStarExp_dd0b2e1d67(state, value_84)
                _stmt_stack[-1].append(value_85)
                value_86 = _Cell(value_85)
                _stmt_stack[-1].append(value_86)
                value_87 = _Cell("toJSONSchema")
                _stmt_stack[-1].append(value_87)
                value_88 = _Cell("toJSONSchema")
                _stmt_stack[-1].append(value_88)
                value_89 = _Cell("./json-schema-processors.js")
                _stmt_stack[-1].append(value_89)
                def value_90():
                    def invoke():
                        return fn____npm_cache_packages_e149b34141797f1bdf_2119a9b72a(state)
                    def clone():
                        return value_90()
                    return _Function(fn____npm_cache_packages_e149b34141797f1bdf_2119a9b72a, invoke, clone, state._function_code(fn____npm_cache_packages_e149b34141797f1bdf_2119a9b72a), (state, ))
                value_91 = _roots.keep(value_90())
                value_92 = _Cell(value_91)
                _stmt_stack[-1].append(value_92)
                value_93 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleIndirec_2dea440c3b(state, value_87, value_88, value_89, value_92)
                _stmt_stack[-1].append(value_93)
                value_94 = _Cell(value_93)
                _stmt_stack[-1].append(value_94)
                value_95 = _Cell("JSONSchemaGenerator")
                _stmt_stack[-1].append(value_95)
                value_96 = _Cell("JSONSchemaGenerator")
                _stmt_stack[-1].append(value_96)
                value_97 = _Cell("./json-schema-generator.js")
                _stmt_stack[-1].append(value_97)
                def value_98():
                    def invoke():
                        return fn____npm_cache_packages_e149b34141797f1bdf_ec0686d80e(state)
                    def clone():
                        return value_98()
                    return _Function(fn____npm_cache_packages_e149b34141797f1bdf_ec0686d80e, invoke, clone, state._function_code(fn____npm_cache_packages_e149b34141797f1bdf_ec0686d80e), (state, ))
                value_99 = _roots.keep(value_98())
                value_100 = _Cell(value_99)
                _stmt_stack[-1].append(value_100)
                value_101 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleIndirec_2dea440c3b(state, value_95, value_96, value_97, value_100)
                _stmt_stack[-1].append(value_101)
                value_102 = _Cell(value_101)
                _stmt_stack[-1].append(value_102)
                value_103 = _Cell("JSONSchema")
                _stmt_stack[-1].append(value_103)
                def value_104():
                    def invoke():
                        return fn____npm_cache_packages_e149b34141797f1bdf_04b515d08b(state)
                    def clone():
                        return value_104()
                    return _Function(fn____npm_cache_packages_e149b34141797f1bdf_04b515d08b, invoke, clone, state._function_code(fn____npm_cache_packages_e149b34141797f1bdf_04b515d08b), (state, ))
                value_105 = _roots.keep(value_104())
                value_106 = _Cell(value_105)
                _stmt_stack[-1].append(value_106)
                value_107 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleNamespa_fe9f61f099(state, value_103, value_106)
                _stmt_stack[-1].append(value_107)
                value_108 = _Cell(value_107)
                _stmt_stack[-1].append(value_108)
                value_109 = _roots.keep(_Vector([value_5, value_10, value_15, value_20, value_25, value_30, value_35, value_41, value_49, value_55, value_61, value_66, value_71, value_76, value_81, value_86, value_94, value_102, value_108], 19))
                local_t2p_l2_2f5406a576_109 = _roots.bind(_Cell(value_109))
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
                value_111 = local_t2p_l2_2f5406a576_109
                _roots.operands[0].append(value_111)
                return value_111
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

def fn____npm_cache_packages_e149b34141797f1bdf_077cb5d8ec(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_077cb5d8ec"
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_6737eb2aae = False
def fn____npm_cache_packages_e149b34141797f1bdf_6737eb2aae(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_6737eb2aae"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_6737eb2aae, unit_05c5b9600a1d
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_6737eb2aae:
        from pcc_npm_zod.units.v4.core import core_16267fbb1d as unit_05c5b9600a1d
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_6737eb2aae = True
    with state._heap.lock:
        _leaf_result = None
        try:
            value_1 = state.global____npm_cache_packages_e149b34141797f1bdf_63a5eda812.get()
            _leaf_result = value_1
            return _leaf_result
        finally:
            state._heap.poll((state, _leaf_result))

_linked_fn____npm_cache_packages_e149b34141797f1bdf_d60037b728 = False
def fn____npm_cache_packages_e149b34141797f1bdf_d60037b728(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_d60037b728"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_d60037b728, unit_b46ff0af19d6
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_d60037b728:
        from pcc_npm_zod.units.v4.core import parse_3bee6becd9 as unit_b46ff0af19d6
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_d60037b728 = True
    with state._heap.lock:
        _leaf_result = None
        try:
            value_1 = state.global____npm_cache_packages_e149b34141797f1bdf_06a3969473.get()
            _leaf_result = value_1
            return _leaf_result
        finally:
            state._heap.poll((state, _leaf_result))

_linked_fn____npm_cache_packages_e149b34141797f1bdf_3935c5be36 = False
def fn____npm_cache_packages_e149b34141797f1bdf_3935c5be36(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_3935c5be36"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_3935c5be36, unit_6748c8aed5c7
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_3935c5be36:
        from pcc_npm_zod.units.v4.core import errors_9b5c07b2a9 as unit_6748c8aed5c7
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_3935c5be36 = True
    with state._heap.lock:
        _leaf_result = None
        try:
            value_1 = state.global____npm_cache_packages_e149b34141797f1bdf_f22ce6e7df.get()
            _leaf_result = value_1
            return _leaf_result
        finally:
            state._heap.poll((state, _leaf_result))

_linked_fn____npm_cache_packages_e149b34141797f1bdf_f977b3c6f4 = False
def fn____npm_cache_packages_e149b34141797f1bdf_f977b3c6f4(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_f977b3c6f4"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_f977b3c6f4, unit_cf4162918c00
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_f977b3c6f4:
        from pcc_npm_zod.units.v4.core import schemas_204971f2e2 as unit_cf4162918c00
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_f977b3c6f4 = True
    with state._heap.lock:
        _leaf_result = None
        try:
            value_1 = state.global____npm_cache_packages_e149b34141797f1bdf_b1e0bcd850.get()
            _leaf_result = value_1
            return _leaf_result
        finally:
            state._heap.poll((state, _leaf_result))

_linked_fn____npm_cache_packages_e149b34141797f1bdf_b52d3d6609 = False
def fn____npm_cache_packages_e149b34141797f1bdf_b52d3d6609(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_b52d3d6609"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_b52d3d6609, unit_8b34cb6ffd73
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_b52d3d6609:
        from pcc_npm_zod.units.v4.core import memoizer_1af7200af7 as unit_8b34cb6ffd73
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_b52d3d6609 = True
    with state._heap.lock:
        _leaf_result = None
        try:
            value_1 = state.global____npm_cache_packages_e149b34141797f1bdf_3ee6bd47ec.get()
            _leaf_result = value_1
            return _leaf_result
        finally:
            state._heap.poll((state, _leaf_result))

_linked_fn____npm_cache_packages_e149b34141797f1bdf_27a00adb4e = False
def fn____npm_cache_packages_e149b34141797f1bdf_27a00adb4e(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_27a00adb4e"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_27a00adb4e, unit_cf0af30de88f
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_27a00adb4e:
        from pcc_npm_zod.units.v4.core import checks_200a5b4b9e as unit_cf0af30de88f
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_27a00adb4e = True
    with state._heap.lock:
        _leaf_result = None
        try:
            value_1 = state.global____npm_cache_packages_e149b34141797f1bdf_8c89678a12.get()
            _leaf_result = value_1
            return _leaf_result
        finally:
            state._heap.poll((state, _leaf_result))

_linked_fn____npm_cache_packages_e149b34141797f1bdf_adafd17003 = False
def fn____npm_cache_packages_e149b34141797f1bdf_adafd17003(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_adafd17003"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_adafd17003, unit_53c7f5009b29
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_adafd17003:
        from pcc_npm_zod.units.v4.core import versions_39423045f3 as unit_53c7f5009b29
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_adafd17003 = True
    with state._heap.lock:
        _leaf_result = None
        try:
            value_1 = state.global____npm_cache_packages_e149b34141797f1bdf_6b839e4cc7.get()
            _leaf_result = value_1
            return _leaf_result
        finally:
            state._heap.poll((state, _leaf_result))

_linked_fn____npm_cache_packages_e149b34141797f1bdf_3b61100f59 = False
def fn____npm_cache_packages_e149b34141797f1bdf_3b61100f59(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_3b61100f59"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_3b61100f59, unit_27fa1200fdb8
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_3b61100f59:
        from pcc_npm_zod.units.v4.core import util_ddfb7f8cc2 as unit_27fa1200fdb8
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_3b61100f59 = True
    with state._heap.lock:
        _leaf_result = None
        try:
            value_1 = state.global____npm_cache_packages_e149b34141797f1bdf_c2a4b062bd.get()
            _leaf_result = value_1
            return _leaf_result
        finally:
            state._heap.poll((state, _leaf_result))

_linked_fn____npm_cache_packages_e149b34141797f1bdf_0c314c382d = False
def fn____npm_cache_packages_e149b34141797f1bdf_0c314c382d(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_0c314c382d"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_0c314c382d, unit_0fd696333616
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_0c314c382d:
        from pcc_npm_zod.units.v4.core import regexes_101d5256ec as unit_0fd696333616
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_0c314c382d = True
    with state._heap.lock:
        _leaf_result = None
        try:
            value_1 = state.global____npm_cache_packages_e149b34141797f1bdf_9c2d3e7814.get()
            _leaf_result = value_1
            return _leaf_result
        finally:
            state._heap.poll((state, _leaf_result))

_linked_fn____npm_cache_packages_e149b34141797f1bdf_375c1b1ac8 = False
def fn____npm_cache_packages_e149b34141797f1bdf_375c1b1ac8(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_375c1b1ac8"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_375c1b1ac8, unit_4e69d8882927
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_375c1b1ac8:
        from pcc_npm_zod.units.v4.locales import index_d4b8b20f21 as unit_4e69d8882927
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_375c1b1ac8 = True
    with state._heap.lock:
        _leaf_result = None
        try:
            value_1 = state.global____npm_cache_packages_e149b34141797f1bdf_d293eddad6.get()
            _leaf_result = value_1
            return _leaf_result
        finally:
            state._heap.poll((state, _leaf_result))

_linked_fn____npm_cache_packages_e149b34141797f1bdf_6f4ae74a86 = False
def fn____npm_cache_packages_e149b34141797f1bdf_6f4ae74a86(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_6f4ae74a86"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_6f4ae74a86, unit_c6a971e3d376
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_6f4ae74a86:
        from pcc_npm_zod.units.v4.core import registries_6ce8e88ea1 as unit_c6a971e3d376
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_6f4ae74a86 = True
    with state._heap.lock:
        _leaf_result = None
        try:
            value_1 = state.global____npm_cache_packages_e149b34141797f1bdf_43669fa668.get()
            _leaf_result = value_1
            return _leaf_result
        finally:
            state._heap.poll((state, _leaf_result))

_linked_fn____npm_cache_packages_e149b34141797f1bdf_80ce9686cc = False
def fn____npm_cache_packages_e149b34141797f1bdf_80ce9686cc(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_80ce9686cc"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_80ce9686cc, unit_54ba92d0e240
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_80ce9686cc:
        from pcc_npm_zod.units.v4.core import doc_560fa9d200 as unit_54ba92d0e240
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_80ce9686cc = True
    with state._heap.lock:
        _leaf_result = None
        try:
            value_1 = state.global____npm_cache_packages_e149b34141797f1bdf_f735a0e1ca.get()
            _leaf_result = value_1
            return _leaf_result
        finally:
            state._heap.poll((state, _leaf_result))

_linked_fn____npm_cache_packages_e149b34141797f1bdf_6e87bfa147 = False
def fn____npm_cache_packages_e149b34141797f1bdf_6e87bfa147(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_6e87bfa147"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_6e87bfa147, unit_2fd2b32da27f
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_6e87bfa147:
        from pcc_npm_zod.units.v4.core import compile_d5b4072fe4 as unit_2fd2b32da27f
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_6e87bfa147 = True
    with state._heap.lock:
        _leaf_result = None
        try:
            value_1 = state.global____npm_cache_packages_e149b34141797f1bdf_e940a98acd.get()
            _leaf_result = value_1
            return _leaf_result
        finally:
            state._heap.poll((state, _leaf_result))

_linked_fn____npm_cache_packages_e149b34141797f1bdf_bb60634b35 = False
def fn____npm_cache_packages_e149b34141797f1bdf_bb60634b35(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_bb60634b35"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_bb60634b35, unit_75a29e424bc1
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_bb60634b35:
        from pcc_npm_zod.units.v4.core import api_34f12ea972 as unit_75a29e424bc1
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_bb60634b35 = True
    with state._heap.lock:
        _leaf_result = None
        try:
            value_1 = state.global____npm_cache_packages_e149b34141797f1bdf_7f2f5ed3bb.get()
            _leaf_result = value_1
            return _leaf_result
        finally:
            state._heap.poll((state, _leaf_result))

_linked_fn____npm_cache_packages_e149b34141797f1bdf_8b521f6918 = False
def fn____npm_cache_packages_e149b34141797f1bdf_8b521f6918(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_8b521f6918"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_8b521f6918, unit_1cd8e40752bf
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_8b521f6918:
        from pcc_npm_zod.units.v4.core import to_json_schema_2660ebdc59 as unit_1cd8e40752bf
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_8b521f6918 = True
    with state._heap.lock:
        _leaf_result = None
        try:
            value_1 = state.global____npm_cache_packages_e149b34141797f1bdf_9f9ee1bdbc.get()
            _leaf_result = value_1
            return _leaf_result
        finally:
            state._heap.poll((state, _leaf_result))

_linked_fn____npm_cache_packages_e149b34141797f1bdf_2119a9b72a = False
def fn____npm_cache_packages_e149b34141797f1bdf_2119a9b72a(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_2119a9b72a"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_2119a9b72a, unit_0ff292b212bb
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_2119a9b72a:
        from pcc_npm_zod.units.v4.core import json_schema_processors_4f9652e92f as unit_0ff292b212bb
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_2119a9b72a = True
    with state._heap.lock:
        _leaf_result = None
        try:
            value_1 = state.global____npm_cache_packages_e149b34141797f1bdf_c7617a175f.get()
            _leaf_result = value_1
            return _leaf_result
        finally:
            state._heap.poll((state, _leaf_result))

_linked_fn____npm_cache_packages_e149b34141797f1bdf_ec0686d80e = False
def fn____npm_cache_packages_e149b34141797f1bdf_ec0686d80e(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_ec0686d80e"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_ec0686d80e, unit_1f8f930b2f25
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_ec0686d80e:
        from pcc_npm_zod.units.v4.core import json_schema_generator_bcbdc066f3 as unit_1f8f930b2f25
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_ec0686d80e = True
    with state._heap.lock:
        _leaf_result = None
        try:
            value_1 = state.global____npm_cache_packages_e149b34141797f1bdf_656c2a9411.get()
            _leaf_result = value_1
            return _leaf_result
        finally:
            state._heap.poll((state, _leaf_result))

_linked_fn____npm_cache_packages_e149b34141797f1bdf_04b515d08b = False
def fn____npm_cache_packages_e149b34141797f1bdf_04b515d08b(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_04b515d08b"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_04b515d08b, unit_b38cc031affa
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_04b515d08b:
        from pcc_npm_zod.units.v4.core import json_schema_699ef15e50 as unit_b38cc031affa
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_04b515d08b = True
    with state._heap.lock:
        _leaf_result = None
        try:
            value_1 = state.global____npm_cache_packages_e149b34141797f1bdf_84ddf0dadf.get()
            _leaf_result = value_1
            return _leaf_result
        finally:
            state._heap.poll((state, _leaf_result))

def fn____npm_cache_packages_e149b34141797f1bdf_2a9559cf47(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_2a9559cf47"
    with state._heap.lock:
        _leaf_result = None
        try:
            value_1 = state.global____npm_cache_packages_e149b34141797f1bdf_add16e8266.get()
            _leaf_result = value_1
            return _leaf_result
        finally:
            state._heap.poll((state, _leaf_result))

_linked_fn____npm_cache_packages_e149b34141797f1bdf_ae284e3393 = False
def fn____npm_cache_packages_e149b34141797f1bdf_ae284e3393(state) -> None:
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_ae284e3393"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_ae284e3393, unit_5f1acd6a945c, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_ae284e3393:
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_ae284e3393 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = state.global____npm_cache_packages_e149b34141797f1bdf_add16e8266.get()
                _stmt_stack[-1].append(value_1)
                value_2 = _Cell(value_1)
                _stmt_stack[-1].append(value_2)
                def value_3():
                    def invoke():
                        return fn____npm_cache_packages_e149b34141797f1bdf_b87e5c7758(state)
                    def clone():
                        return value_3()
                    return _Function(fn____npm_cache_packages_e149b34141797f1bdf_b87e5c7758, invoke, clone, state._function_code(fn____npm_cache_packages_e149b34141797f1bdf_b87e5c7758), (state, ))
                value_4 = _roots.keep(value_3())
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                def value_6():
                    def invoke():
                        return fn____npm_cache_packages_e149b34141797f1bdf_fb286da1b4(state)
                    def clone():
                        return value_6()
                    return _Function(fn____npm_cache_packages_e149b34141797f1bdf_fb286da1b4, invoke, clone, state._function_code(fn____npm_cache_packages_e149b34141797f1bdf_fb286da1b4), (state, ))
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
                value_10 = state.global____npm_cache_packages_e149b34141797f1bdf_add16e8266.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                def value_12():
                    def invoke():
                        return fn____npm_cache_packages_e149b34141797f1bdf_1c526d368c(state)
                    def clone():
                        return value_12()
                    return _Function(fn____npm_cache_packages_e149b34141797f1bdf_1c526d368c, invoke, clone, state._function_code(fn____npm_cache_packages_e149b34141797f1bdf_1c526d368c), (state, ))
                value_13 = _roots.keep(value_12())
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                def value_15():
                    def invoke():
                        return fn____npm_cache_packages_e149b34141797f1bdf_077cb5d8ec(state)
                    def clone():
                        return value_15()
                    return _Function(fn____npm_cache_packages_e149b34141797f1bdf_077cb5d8ec, invoke, clone, state._function_code(fn____npm_cache_packages_e149b34141797f1bdf_077cb5d8ec), (state, ))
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_81c037863b = False
def fn____npm_cache_packages_e149b34141797f1bdf_81c037863b(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_81c037863b"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_81c037863b, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_81c037863b:
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_81c037863b = True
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

def fn____npm_cache_packages_e149b34141797f1bdf_0d18888492(state) -> None:
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_0d18888492"
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = fn____npm_cache_packages_e149b34141797f1bdf_ae284e3393(state)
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
