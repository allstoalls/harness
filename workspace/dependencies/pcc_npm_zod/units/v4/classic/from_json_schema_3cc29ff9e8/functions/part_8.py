# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_npm_zod._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_npm_zod import _values as _storage
_linked_fn____npm_cache_packages_e149b34141797f1bdf_a7b27c44a1 = False
def fn____npm_cache_packages_e149b34141797f1bdf_a7b27c44a1(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_a7b27c44a1"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_a7b27c44a1, unit_00eb3e0eb282
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_a7b27c44a1:
        from pcc_npm_zod.units.v4.classic import schemas_9c70400467 as unit_00eb3e0eb282
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_a7b27c44a1 = True
    with state._heap.lock:
        _leaf_result = None
        try:
            value_1 = state.global____npm_cache_packages_e149b34141797f1bdf_e2436104be.get()
            _leaf_result = value_1
            return _leaf_result
        finally:
            state._heap.poll((state, _leaf_result))

_linked_fn____npm_cache_packages_e149b34141797f1bdf_9724905595 = False
def fn____npm_cache_packages_e149b34141797f1bdf_9724905595(state, local_t2p_l1251_5e5d7c8318_0, local_t2p_l1252_ccf57baf2e_1, local_t2p_l1253_e44fae6421_2, local_t2p_l1254_322aa9bc6c_3):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_9724905595"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_9724905595, unit_232313f05355, unit_2b3d16df7014, unit_3d0c4d3b503e, unit_84a57eab5fce, unit_8bbb157562b1, unit_978244ecfe9e, unit_9cf40e83cb9a, unit_a3f5c78ce292, unit_c5fed1039dd5, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f3e69b8f1871, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_9724905595:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_npm_zod.units.v4.classic import from_json_schema_3cc29ff9e8 as unit_2b3d16df7014
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_npm_zod.units.v4.classic.from_json_schema_3cc29ff9e8.functions import part_d as unit_84a57eab5fce
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_9724905595 = True
    with state._heap.frame(state, (local_t2p_l1251_5e5d7c8318_0, local_t2p_l1252_ccf57baf2e_1, local_t2p_l1253_e44fae6421_2, local_t2p_l1254_322aa9bc6c_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l1254_322aa9bc6c_3.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArrayOf_397482____28538d40eb(state, value_6)
                _stmt_stack[-1].append(value_7)
                local_t2p_l1255_7c2e749da2_7 = _roots.bind(_Cell(value_7))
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
            with _roots.heap.statement_context:
                with _roots.heap.scope_context:
                    try:
                        local_t2p_l1256_db7b8302ba_8 = _roots.bind(_Cell(None, False))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    with _roots.heap.statement_context:
                        value_10 = None
                        try:
                            try:
                                _stmt_stack.append([])
                                try:
                                    value_12 = local_t2p_l1255_7c2e749da2_7.get()
                                    _stmt_stack[-1].append(value_12)
                                    value_13 = _Cell(value_12)
                                    _stmt_stack[-1].append(value_13)
                                    value_14 = _Cell(0.0)
                                    _stmt_stack[-1].append(value_14)
                                    value_15 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsDestructureGet_398312___519dd5382c(state, value_13, value_14)
                                    _stmt_stack[-1].append(value_15)
                                    local_t2p_l1256_db7b8302ba_8.value = value_15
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
                            except _Thrown as value_11:
                                if value_11.type_key == "_exception_e18b50ad06c684":
                                    with _roots.heap.scope_context:
                                        local_t2p_l1257_e4bec27cc2_15 = _roots.bind(_Cell(value_11.value))
                                        with _roots.heap.statement_context:
                                            value_17 = None
                                            try:
                                                try:
                                                    def value_19():
                                                        with _roots.heap.statement_context:
                                                            value_20 = None
                                                            try:
                                                                try:
                                                                    with _roots.heap.statement_context:
                                                                        value_22 = local_t2p_l1255_7c2e749da2_7.get()
                                                                        _stmt_stack[-1].append(value_22)
                                                                        value_23 = _Cell(value_22)
                                                                        _stmt_stack[-1].append(value_23)
                                                                        value_24 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsDestructureClose_399571_2cfc2a0c8b(state, value_23)
                                                                except _Thrown as value_21:
                                                                    if value_21.type_key == "_exception_e18b50ad06c684":
                                                                        with _roots.heap.scope_context:
                                                                            local_t2p_l1258_ee2b8dadb8_24 = _roots.bind(_Cell(value_21.value))
                                                                    else:
                                                                        raise
                                                            except BaseException as value_21:
                                                                value_20 = value_21
                                                            if not isinstance(value_20, (_Exit, _Abort)):
                                                                try:
                                                                    with _Unwinding(state, value_20):
                                                                        pass
                                                                except BaseException as value_21:
                                                                    value_20 = value_21
                                                            if value_20 is not None:
                                                                raise value_20
                                                    value_19()
                                                except _Thrown as value_18:
                                                    if value_18.type_key == "_exception_e18b50ad06c684":
                                                        with _roots.heap.scope_context:
                                                            local_t2p_l1259_a8d27df13c_25 = _roots.bind(_Cell(value_18.value))
                                                    else:
                                                        raise
                                            except BaseException as value_18:
                                                value_17 = value_18
                                            if not isinstance(value_17, (_Exit, _Abort)):
                                                try:
                                                    with _Unwinding(state, value_17):
                                                        pass
                                                except BaseException as value_18:
                                                    value_17 = value_18
                                            if value_17 is not None:
                                                raise value_17
                                        _stmt_stack.append([])
                                        try:
                                            value_27 = local_t2p_l1257_e4bec27cc2_15.get()
                                            _stmt_stack[-1].append(value_27)
                                            raise _Thrown("_exception_e18b50ad06c684", value_27, True)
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
                                else:
                                    raise
                        except BaseException as value_11:
                            value_10 = value_11
                        if not isinstance(value_10, (_Exit, _Abort)):
                            try:
                                with _Unwinding(state, value_10):
                                    pass
                            except BaseException as value_11:
                                value_10 = value_11
                        if value_10 is not None:
                            raise value_10
                    value_28 = local_t2p_l1256_db7b8302ba_8.get()
                    _stmt_stack[-1].append(value_28)
                    value_29 = value_28
                local_t2p_l1260_54ede439a7_29 = value_29
                _roots.scopes[-1].append(local_t2p_l1260_54ede439a7_29)
            with _roots.heap.statement_context:
                with _roots.heap.scope_context:
                    try:
                        local_t2p_l1261_b8de300dd3_30 = _roots.bind(_Cell(None, False))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    with _roots.heap.statement_context:
                        value_32 = None
                        try:
                            try:
                                _stmt_stack.append([])
                                try:
                                    value_34 = local_t2p_l1255_7c2e749da2_7.get()
                                    _stmt_stack[-1].append(value_34)
                                    value_35 = _Cell(value_34)
                                    _stmt_stack[-1].append(value_35)
                                    value_36 = _Cell(1.0)
                                    _stmt_stack[-1].append(value_36)
                                    value_37 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsDestructureGet_398312___519dd5382c(state, value_35, value_36)
                                    _stmt_stack[-1].append(value_37)
                                    local_t2p_l1261_b8de300dd3_30.value = value_37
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
                            except _Thrown as value_33:
                                if value_33.type_key == "_exception_e18b50ad06c684":
                                    with _roots.heap.scope_context:
                                        local_t2p_l1262_54f2257155_37 = _roots.bind(_Cell(value_33.value))
                                        with _roots.heap.statement_context:
                                            value_39 = None
                                            try:
                                                try:
                                                    def value_41():
                                                        with _roots.heap.statement_context:
                                                            value_42 = None
                                                            try:
                                                                try:
                                                                    with _roots.heap.statement_context:
                                                                        value_44 = local_t2p_l1255_7c2e749da2_7.get()
                                                                        _stmt_stack[-1].append(value_44)
                                                                        value_45 = _Cell(value_44)
                                                                        _stmt_stack[-1].append(value_45)
                                                                        value_46 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsDestructureClose_399571_2cfc2a0c8b(state, value_45)
                                                                except _Thrown as value_43:
                                                                    if value_43.type_key == "_exception_e18b50ad06c684":
                                                                        with _roots.heap.scope_context:
                                                                            local_t2p_l1263_ded13b6c2a_46 = _roots.bind(_Cell(value_43.value))
                                                                    else:
                                                                        raise
                                                            except BaseException as value_43:
                                                                value_42 = value_43
                                                            if not isinstance(value_42, (_Exit, _Abort)):
                                                                try:
                                                                    with _Unwinding(state, value_42):
                                                                        pass
                                                                except BaseException as value_43:
                                                                    value_42 = value_43
                                                            if value_42 is not None:
                                                                raise value_42
                                                    value_41()
                                                except _Thrown as value_40:
                                                    if value_40.type_key == "_exception_e18b50ad06c684":
                                                        with _roots.heap.scope_context:
                                                            local_t2p_l1264_205ab2dc4c_47 = _roots.bind(_Cell(value_40.value))
                                                    else:
                                                        raise
                                            except BaseException as value_40:
                                                value_39 = value_40
                                            if not isinstance(value_39, (_Exit, _Abort)):
                                                try:
                                                    with _Unwinding(state, value_39):
                                                        pass
                                                except BaseException as value_40:
                                                    value_39 = value_40
                                            if value_39 is not None:
                                                raise value_39
                                        _stmt_stack.append([])
                                        try:
                                            value_49 = local_t2p_l1262_54f2257155_37.get()
                                            _stmt_stack[-1].append(value_49)
                                            raise _Thrown("_exception_e18b50ad06c684", value_49, True)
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
                                else:
                                    raise
                        except BaseException as value_33:
                            value_32 = value_33
                        if not isinstance(value_32, (_Exit, _Abort)):
                            try:
                                with _Unwinding(state, value_32):
                                    pass
                            except BaseException as value_33:
                                value_32 = value_33
                        if value_32 is not None:
                            raise value_32
                    value_50 = local_t2p_l1261_b8de300dd3_30.get()
                    _stmt_stack[-1].append(value_50)
                    value_51 = value_50
                local_t2p_l1265_ed8f8ec145_51 = _roots.bind(_Cell(value_51))
            _stmt_stack.append([])
            try:
                value_53 = local_t2p_l1255_7c2e749da2_7.get()
                _stmt_stack[-1].append(value_53)
                value_54 = _Cell(value_53)
                _stmt_stack[-1].append(value_54)
                value_55 = _Cell(2.0)
                _stmt_stack[-1].append(value_55)
                value_56 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDestructureFinish_39923_6ae9ec326d(state, value_54, value_55)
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
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_57 = state.global____npm_cache_packages_e149b34141797f1bdf_b4ee6cc531.get()
                        _stmt_stack[-1].append(value_57)
                        value_58 = _Cell(value_57)
                        _stmt_stack[-1].append(value_58)
                        value_59 = _Cell("SCHEMA_KEYWORDS")
                        _stmt_stack[-1].append(value_59)
                        value_60 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_58, value_59)
                        _stmt_stack[-1].append(value_60)
                        local_t2p_l1266_4b898b4f34_60 = value_60
                        _roots.scopes[-1].append(local_t2p_l1266_4b898b4f34_60)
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
                        value_62 = local_t2p_l1266_4b898b4f34_60
                        value_63 = _Cell(value_62)
                        _stmt_stack[-1].append(value_63)
                        value_64 = "has"
                        value_65 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_64,))
                        _stmt_stack[-1].append(value_65)
                        value_66 = _Cell(value_65)
                        _stmt_stack[-1].append(value_66)
                        value_67 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_63, value_66)
                        _stmt_stack[-1].append(value_67)
                        local_t2p_l1267_d33e6ac9cb_67 = value_67
                        _roots.scopes[-1].append(local_t2p_l1267_d33e6ac9cb_67)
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
                        value_69 = local_t2p_l1266_4b898b4f34_60
                        value_70 = _Cell(value_69)
                        _stmt_stack[-1].append(value_70)
                        value_71 = local_t2p_l1267_d33e6ac9cb_67
                        value_72 = _Cell(value_71)
                        _stmt_stack[-1].append(value_72)
                        value_73 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_70, value_72)
                        _stmt_stack[-1].append(value_73)
                        local_t2p_l1268_099379b84d_73 = value_73
                        _roots.scopes[-1].append(local_t2p_l1268_099379b84d_73)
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
                    value_75 = local_t2p_l1268_099379b84d_73
                    value_76 = _Cell(value_75)
                    _stmt_stack[-1].append(value_76)
                    value_77 = local_t2p_l1266_4b898b4f34_60
                    value_78 = _Cell(value_77)
                    _stmt_stack[-1].append(value_78)
                    value_79 = local_t2p_l1267_d33e6ac9cb_67
                    value_80 = _Cell(value_79)
                    _stmt_stack[-1].append(value_80)
                    with _roots.heap.scope_context:
                        try:
                            value_81 = local_t2p_l1260_54ede439a7_29
                            value_82 = _Cell(value_81)
                            value_83 = _Vector([value_82], 1)
                            local_t2p_l1269_3d3f5a42c0_83 = _roots.bind(_Cell(value_83))
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_85 = _roots.keep(local_t2p_l1269_3d3f5a42c0_83)
                        value_86 = value_85
                    value_87 = _Cell(value_86)
                    _stmt_stack[-1].append(value_87)
                    value_88 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_76, value_78, value_80, value_87)
                    _stmt_stack[-1].append(value_88)
                    value_89 = value_88
                value_90 = _Cell(value_89)
                _stmt_stack[-1].append(value_90)
                value_91 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_90)
                if value_91:
                    _stmt_stack.append([])
                    try:
                        value_92 = _Cell("___npm_cache_packages_e149b34141797f1bdf7181e56e30667a353ec3e85b0e7585c78692f24071ee73c11dc3b64aa3dba401bcb276dd83e5ec7b8a5179f47df2182316020c088fd484_package_v4_classic_from_json_schema_js:8247")
                        _stmt_stack[-1].append(value_92)
                        value_93 = _Cell("containsRef")
                        _stmt_stack[-1].append(value_93)
                        value_94 = _Cell(1.0)
                        _stmt_stack[-1].append(value_94)
                        value_95 = _Cell("function containsRef(value) {\n    if (typeof value !== \"object\" || value === null)\n        return false;\n    if (Array.isArray(value))\n        return value.some(containsRef);\n    if (typeof value.$ref === \"string\")\n        return true;\n    return Object.entries(value).some(([key, sub]) => {\n        if (SCHEMA_KEYWORDS.has(key))\n            return containsRef(sub);\n        if (!SCHEMA_MAP_KEYWORDS.has(key) || typeof sub !== \"object\" || sub === null)\n            return false;\n        return Object.values(sub).some(containsRef);\n    });\n}")
                        _stmt_stack[-1].append(value_95)
                        value_96 = _Cell(True)
                        _stmt_stack[-1].append(value_96)
                        value_97 = _Cell(True)
                        _stmt_stack[-1].append(value_97)
                        def value_98():
                            def invoke(argument0, argument1, argument2, argument3):
                                return unit_84a57eab5fce.fn____npm_cache_packages_e149b34141797f1bdf_0f15f322d4(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                            def clone():
                                return value_98()
                            return _Function(unit_84a57eab5fce.fn____npm_cache_packages_e149b34141797f1bdf_0f15f322d4, invoke, clone, state._function_code(unit_84a57eab5fce.fn____npm_cache_packages_e149b34141797f1bdf_0f15f322d4), (state, ))
                        value_99 = _roots.keep(value_98())
                        value_100 = _Cell(value_99)
                        _stmt_stack[-1].append(value_100)
                        value_101 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_a11e3bfdc4(state, value_92, value_93, value_94, value_95, value_96, value_97, value_100)
                        _stmt_stack[-1].append(value_101)
                        value_102 = _Cell(value_101)
                        _stmt_stack[-1].append(value_102)
                        value_103 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                        _stmt_stack[-1].append(value_103)
                        value_104 = _Cell(value_103)
                        _stmt_stack[-1].append(value_104)
                        with _roots.heap.scope_context:
                            try:
                                value_105 = local_t2p_l1265_ed8f8ec145_51.get()
                                value_106 = _Cell(value_105)
                                value_107 = _Vector([value_106], 1)
                                local_t2p_l1270_8ea8a6f395_107 = _roots.bind(_Cell(value_107))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_109 = _roots.keep(local_t2p_l1270_8ea8a6f395_107)
                            value_110 = value_109
                        value_111 = _Cell(value_110)
                        _stmt_stack[-1].append(value_111)
                        value_112 = _Cell("containsRef")
                        _stmt_stack[-1].append(value_112)
                        value_113 = _Cell(True)
                        _stmt_stack[-1].append(value_113)
                        value_114 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_102, value_104, value_111, value_112, value_113)
                        _stmt_stack[-1].append(value_114)
                        raise _Return(value_114)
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
                else:
                    pass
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
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                value_115 = state.global____npm_cache_packages_e149b34141797f1bdf_00bcc7a5ea.get()
                                _stmt_stack[-1].append(value_115)
                                value_116 = _Cell(value_115)
                                _stmt_stack[-1].append(value_116)
                                value_117 = _Cell("SCHEMA_MAP_KEYWORDS")
                                _stmt_stack[-1].append(value_117)
                                value_118 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_116, value_117)
                                _stmt_stack[-1].append(value_118)
                                local_t2p_l1271_b9456dd8da_118 = value_118
                                _roots.scopes[-1].append(local_t2p_l1271_b9456dd8da_118)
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
                                value_120 = local_t2p_l1271_b9456dd8da_118
                                value_121 = _Cell(value_120)
                                _stmt_stack[-1].append(value_121)
                                value_122 = "has"
                                value_123 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_122,))
                                _stmt_stack[-1].append(value_123)
                                value_124 = _Cell(value_123)
                                _stmt_stack[-1].append(value_124)
                                value_125 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_121, value_124)
                                _stmt_stack[-1].append(value_125)
                                local_t2p_l1272_9f2f24446b_125 = value_125
                                _roots.scopes[-1].append(local_t2p_l1272_9f2f24446b_125)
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
                                value_127 = local_t2p_l1271_b9456dd8da_118
                                value_128 = _Cell(value_127)
                                _stmt_stack[-1].append(value_128)
                                value_129 = local_t2p_l1272_9f2f24446b_125
                                value_130 = _Cell(value_129)
                                _stmt_stack[-1].append(value_130)
                                value_131 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_128, value_130)
                                _stmt_stack[-1].append(value_131)
                                local_t2p_l1273_f9a4ae6046_131 = value_131
                                _roots.scopes[-1].append(local_t2p_l1273_f9a4ae6046_131)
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
                            value_133 = local_t2p_l1273_f9a4ae6046_131
                            value_134 = _Cell(value_133)
                            _stmt_stack[-1].append(value_134)
                            value_135 = local_t2p_l1271_b9456dd8da_118
                            value_136 = _Cell(value_135)
                            _stmt_stack[-1].append(value_136)
                            value_137 = local_t2p_l1272_9f2f24446b_125
                            value_138 = _Cell(value_137)
                            _stmt_stack[-1].append(value_138)
                            with _roots.heap.scope_context:
                                try:
                                    value_139 = local_t2p_l1260_54ede439a7_29
                                    value_140 = _Cell(value_139)
                                    value_141 = _Vector([value_140], 1)
                                    local_t2p_l1274_8901729a71_141 = _roots.bind(_Cell(value_141))
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_143 = _roots.keep(local_t2p_l1274_8901729a71_141)
                                value_144 = value_143
                            value_145 = _Cell(value_144)
                            _stmt_stack[-1].append(value_145)
                            value_146 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_134, value_136, value_138, value_145)
                            _stmt_stack[-1].append(value_146)
                            value_147 = value_146
                        value_148 = _Cell(value_147)
                        _stmt_stack[-1].append(value_148)
                        value_149 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_148)
                        value_150 = not (value_149)
                        value_151 = value_150
                        value_152 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_151,))
                        _stmt_stack[-1].append(value_152)
                        local_t2p_l1275_9115866005_152 = _roots.bind(_Cell(value_152))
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
                        while True:
                            try:
                                value_154 = True
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            if not value_154:
                                break
                            try:
                                _stmt_stack.append([])
                                try:
                                    value_155 = local_t2p_l1275_9115866005_152.get()
                                    _stmt_stack[-1].append(value_155)
                                    value_156 = _Cell(value_155)
                                    _stmt_stack[-1].append(value_156)
                                    value_157 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_156)
                                    value_158 = not (value_157)
                                    if value_158:
                                        def value_159():
                                            with _roots.heap.statement_context:
                                                value_160 = local_t2p_l1265_ed8f8ec145_51.get()
                                                _stmt_stack[-1].append(value_160)
                                                value_161 = _Cell(value_160)
                                                _stmt_stack[-1].append(value_161)
                                                value_162 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsTypeof_132606____0bac68399c(state, value_161)
                                                value_163 = value_162
                                                value_164 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_163,))
                                                _stmt_stack[-1].append(value_164)
                                                value_165 = _Cell(value_164)
                                                _stmt_stack[-1].append(value_165)
                                                value_166 = "object"
                                                value_167 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_166,))
                                                _stmt_stack[-1].append(value_167)
                                                value_168 = _Cell(value_167)
                                                _stmt_stack[-1].append(value_168)
                                                value_169 = unit_232313f05355.fn_t2p_rt_core_ts_jsStrictEqual_117061____1e7d8e9286(state, value_165, value_168)
                                                value_170 = not (value_169)
                                                value_171 = value_170
                                                value_172 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_171,))
                                                _stmt_stack[-1].append(value_172)
                                                local_t2p_l1275_9115866005_152.value = value_172
                                        value_159()
                                    else:
                                        def value_173():
                                            with _roots.heap.statement_context:
                                                raise _Break()
                                        value_173()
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
                                    value_174 = local_t2p_l1275_9115866005_152.get()
                                    _stmt_stack[-1].append(value_174)
                                    value_175 = _Cell(value_174)
                                    _stmt_stack[-1].append(value_175)
                                    value_176 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_175)
                                    value_177 = not (value_176)
                                    if value_177:
                                        def value_178():
                                            with _roots.heap.statement_context:
                                                value_179 = local_t2p_l1265_ed8f8ec145_51.get()
                                                _stmt_stack[-1].append(value_179)
                                                value_180 = _Cell(value_179)
                                                _stmt_stack[-1].append(value_180)
                                                value_181 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_1
                                                _stmt_stack[-1].append(value_181)
                                                value_182 = _Cell(value_181)
                                                _stmt_stack[-1].append(value_182)
                                                value_183 = unit_232313f05355.fn_t2p_rt_core_ts_jsStrictEqual_117061____1e7d8e9286(state, value_180, value_182)
                                                value_184 = value_183
                                                value_185 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_184,))
                                                _stmt_stack[-1].append(value_185)
                                                local_t2p_l1275_9115866005_152.value = value_185
                                        value_178()
                                    else:
                                        def value_186():
                                            with _roots.heap.statement_context:
                                                raise _Break()
                                        value_186()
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
                                    raise _Break()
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
                    value_187 = local_t2p_l1275_9115866005_152.get()
                    _stmt_stack[-1].append(value_187)
                    value_188 = value_187
                value_189 = _Cell(value_188)
                _stmt_stack[-1].append(value_189)
                value_190 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_189)
                if value_190:
                    _stmt_stack.append([])
                    try:
                        value_191 = False
                        value_192 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_191,))
                        _stmt_stack[-1].append(value_192)
                        raise _Return(value_192)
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
                else:
                    pass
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
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                value_193 = _Cell("Object")
                                _stmt_stack[-1].append(value_193)
                                value_194 = _Cell(True)
                                _stmt_stack[-1].append(value_194)
                                value_195 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_193, value_194)
                                _stmt_stack[-1].append(value_195)
                                local_t2p_l1276_43936b19d9_195 = value_195
                                _roots.scopes[-1].append(local_t2p_l1276_43936b19d9_195)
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
                                value_197 = local_t2p_l1276_43936b19d9_195
                                value_198 = _Cell(value_197)
                                _stmt_stack[-1].append(value_198)
                                value_199 = "values"
                                value_200 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_199,))
                                _stmt_stack[-1].append(value_200)
                                value_201 = _Cell(value_200)
                                _stmt_stack[-1].append(value_201)
                                value_202 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_198, value_201)
                                _stmt_stack[-1].append(value_202)
                                local_t2p_l1277_94638e1996_202 = value_202
                                _roots.scopes[-1].append(local_t2p_l1277_94638e1996_202)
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
                                value_204 = local_t2p_l1276_43936b19d9_195
                                value_205 = _Cell(value_204)
                                _stmt_stack[-1].append(value_205)
                                value_206 = local_t2p_l1277_94638e1996_202
                                value_207 = _Cell(value_206)
                                _stmt_stack[-1].append(value_207)
                                value_208 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_205, value_207)
                                _stmt_stack[-1].append(value_208)
                                local_t2p_l1278_68996767a6_208 = value_208
                                _roots.scopes[-1].append(local_t2p_l1278_68996767a6_208)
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
                            value_210 = local_t2p_l1278_68996767a6_208
                            value_211 = _Cell(value_210)
                            _stmt_stack[-1].append(value_211)
                            value_212 = local_t2p_l1276_43936b19d9_195
                            value_213 = _Cell(value_212)
                            _stmt_stack[-1].append(value_213)
                            value_214 = local_t2p_l1277_94638e1996_202
                            value_215 = _Cell(value_214)
                            _stmt_stack[-1].append(value_215)
                            with _roots.heap.scope_context:
                                try:
                                    value_216 = local_t2p_l1265_ed8f8ec145_51.get()
                                    value_217 = _Cell(value_216)
                                    value_218 = _Vector([value_217], 1)
                                    local_t2p_l1279_3218deda96_218 = _roots.bind(_Cell(value_218))
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_220 = _roots.keep(local_t2p_l1279_3218deda96_218)
                                value_221 = value_220
                            value_222 = _Cell(value_221)
                            _stmt_stack[-1].append(value_222)
                            value_223 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_211, value_213, value_215, value_222)
                            _stmt_stack[-1].append(value_223)
                            value_224 = value_223
                        local_t2p_l1280_d765974cf1_224 = value_224
                        _roots.scopes[-1].append(local_t2p_l1280_d765974cf1_224)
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
                        value_226 = local_t2p_l1280_d765974cf1_224
                        value_227 = _Cell(value_226)
                        _stmt_stack[-1].append(value_227)
                        value_228 = "some"
                        value_229 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_228,))
                        _stmt_stack[-1].append(value_229)
                        value_230 = _Cell(value_229)
                        _stmt_stack[-1].append(value_230)
                        value_231 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_227, value_230)
                        _stmt_stack[-1].append(value_231)
                        local_t2p_l1281_1d37910f04_231 = value_231
                        _roots.scopes[-1].append(local_t2p_l1281_1d37910f04_231)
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
                        value_233 = local_t2p_l1280_d765974cf1_224
                        value_234 = _Cell(value_233)
                        _stmt_stack[-1].append(value_234)
                        value_235 = local_t2p_l1281_1d37910f04_231
                        value_236 = _Cell(value_235)
                        _stmt_stack[-1].append(value_236)
                        value_237 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_234, value_236)
                        _stmt_stack[-1].append(value_237)
                        local_t2p_l1282_a3c76ab328_237 = value_237
                        _roots.scopes[-1].append(local_t2p_l1282_a3c76ab328_237)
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
                    value_239 = local_t2p_l1282_a3c76ab328_237
                    value_240 = _Cell(value_239)
                    _stmt_stack[-1].append(value_240)
                    value_241 = local_t2p_l1280_d765974cf1_224
                    value_242 = _Cell(value_241)
                    _stmt_stack[-1].append(value_242)
                    value_243 = local_t2p_l1281_1d37910f04_231
                    value_244 = _Cell(value_243)
                    _stmt_stack[-1].append(value_244)
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_245 = _Cell("___npm_cache_packages_e149b34141797f1bdf7181e56e30667a353ec3e85b0e7585c78692f24071ee73c11dc3b64aa3dba401bcb276dd83e5ec7b8a5179f47df2182316020c088fd484_package_v4_classic_from_json_schema_js:8247")
                            _stmt_stack[-1].append(value_245)
                            value_246 = _Cell("containsRef")
                            _stmt_stack[-1].append(value_246)
                            value_247 = _Cell(1.0)
                            _stmt_stack[-1].append(value_247)
                            value_248 = _Cell("function containsRef(value) {\n    if (typeof value !== \"object\" || value === null)\n        return false;\n    if (Array.isArray(value))\n        return value.some(containsRef);\n    if (typeof value.$ref === \"string\")\n        return true;\n    return Object.entries(value).some(([key, sub]) => {\n        if (SCHEMA_KEYWORDS.has(key))\n            return containsRef(sub);\n        if (!SCHEMA_MAP_KEYWORDS.has(key) || typeof sub !== \"object\" || sub === null)\n            return false;\n        return Object.values(sub).some(containsRef);\n    });\n}")
                            _stmt_stack[-1].append(value_248)
                            value_249 = _Cell(True)
                            _stmt_stack[-1].append(value_249)
                            value_250 = _Cell(True)
                            _stmt_stack[-1].append(value_250)
                            def value_251():
                                def invoke(argument0, argument1, argument2, argument3):
                                    return unit_84a57eab5fce.fn____npm_cache_packages_e149b34141797f1bdf_0f15f322d4(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                                def clone():
                                    return value_251()
                                return _Function(unit_84a57eab5fce.fn____npm_cache_packages_e149b34141797f1bdf_0f15f322d4, invoke, clone, state._function_code(unit_84a57eab5fce.fn____npm_cache_packages_e149b34141797f1bdf_0f15f322d4), (state, ))
                            value_252 = _roots.keep(value_251())
                            value_253 = _Cell(value_252)
                            _stmt_stack[-1].append(value_253)
                            value_254 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_a11e3bfdc4(state, value_245, value_246, value_247, value_248, value_249, value_250, value_253)
                            _stmt_stack[-1].append(value_254)
                            value_255 = _Cell(value_254)
                            _stmt_stack[-1].append(value_255)
                            value_256 = _roots.keep(_Vector([value_255], 1))
                            local_t2p_l1283_c52587626a_256 = _roots.bind(_Cell(value_256))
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
                        value_258 = _roots.keep(local_t2p_l1283_c52587626a_256)
                        value_259 = value_258
                    value_260 = _Cell(value_259)
                    _stmt_stack[-1].append(value_260)
                    value_261 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_240, value_242, value_244, value_260)
                    _stmt_stack[-1].append(value_261)
                    value_262 = value_261
                raise _Return(value_262)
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
                value_263 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_263)
                raise _Return(value_263)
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_6d043bb0b9 = False
def fn____npm_cache_packages_e149b34141797f1bdf_6d043bb0b9(state, local_t2p_l1292_b7f473c893_0, local_t2p_l1293_d1227a5353_1, local_t2p_l1294_54ab7f0ac5_2, local_t2p_l1295_bfe53dcffb_3):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_6d043bb0b9"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_6d043bb0b9, unit_521a1f47167b, unit_c5fed1039dd5
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_6d043bb0b9:
        from pcc_npm_zod.units.v4.classic.from_json_schema_3cc29ff9e8.functions import part_b as unit_521a1f47167b
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_6d043bb0b9 = True
    with state._heap.frame(state, (local_t2p_l1292_b7f473c893_0, local_t2p_l1293_d1227a5353_1, local_t2p_l1294_54ab7f0ac5_2, local_t2p_l1295_bfe53dcffb_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l1295_bfe53dcffb_3.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l1292_b7f473c893_0.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l1293_d1227a5353_1.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l1295_bfe53dcffb_3.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(0.0)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_12, value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = unit_521a1f47167b.fn____npm_cache_packages_e149b34141797f1bdf_3b0707b89e(state, value_6, value_8, value_10, value_15)
                _stmt_stack[-1].append(value_16)
                _roots.operands[0].append(value_16)
                return value_16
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_42c8b1be5f = False
def fn____npm_cache_packages_e149b34141797f1bdf_42c8b1be5f(state, local_t2p_l1428_22cf8ad1d7_0, local_t2p_l1429_2adeb15a29_1, local_t2p_l1430_1111e09a5c_2, local_t2p_l1431_9c67c33386_3, local_t2p_l1432_f66f0d12da_4, local_t2p_l1433_0edc1c16a8_5):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_42c8b1be5f"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_42c8b1be5f, unit_a0145784101d, unit_c5fed1039dd5
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_42c8b1be5f:
        from pcc_npm_zod.units.v4.classic.from_json_schema_3cc29ff9e8.functions import part_3 as unit_a0145784101d
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_42c8b1be5f = True
    with state._heap.frame(state, (local_t2p_l1428_22cf8ad1d7_0, local_t2p_l1429_2adeb15a29_1, local_t2p_l1430_1111e09a5c_2, local_t2p_l1431_9c67c33386_3, local_t2p_l1432_f66f0d12da_4, local_t2p_l1433_0edc1c16a8_5,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_7 = local_t2p_l1428_22cf8ad1d7_0.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l1429_2adeb15a29_1.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l1433_0edc1c16a8_5.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = local_t2p_l1430_1111e09a5c_2.get()
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = local_t2p_l1431_9c67c33386_3.get()
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = local_t2p_l1433_0edc1c16a8_5.get()
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = _Cell(0.0)
                _stmt_stack[-1].append(value_19)
                value_20 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_18, value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell(value_20)
                _stmt_stack[-1].append(value_21)
                value_22 = unit_a0145784101d.fn____npm_cache_packages_e149b34141797f1bdf_3de5025178(state, value_8, value_10, value_12, value_14, value_16, value_21)
                _stmt_stack[-1].append(value_22)
                _roots.operands[0].append(value_22)
                return value_22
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_0cd28e596f = False
def fn____npm_cache_packages_e149b34141797f1bdf_0cd28e596f(state, local_t2p_l1477_e6f7eae089_0, local_t2p_l1478_9de4f182bf_1, local_t2p_l1479_a540d97b25_2, local_t2p_l1480_981f205935_3, local_t2p_l1481_4fb054f1df_4):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_0cd28e596f"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_0cd28e596f, unit_a3f5c78ce292, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f3e69b8f1871
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_0cd28e596f:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_0cd28e596f = True
    with state._heap.frame(state, (local_t2p_l1477_e6f7eae089_0, local_t2p_l1478_9de4f182bf_1, local_t2p_l1479_a540d97b25_2, local_t2p_l1480_981f205935_3, local_t2p_l1481_4fb054f1df_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    try:
                        value_6 = local_t2p_l1481_4fb054f1df_4.get()
                        local_t2p_l1482_aa6db7a8dd_6 = value_6
                        _roots.scopes[-1].append(local_t2p_l1482_aa6db7a8dd_6)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_8 = local_t2p_l1482_aa6db7a8dd_6
                        value_9 = _Cell(value_8)
                        _stmt_stack[-1].append(value_9)
                        value_10 = "test"
                        value_11 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_10,))
                        _stmt_stack[-1].append(value_11)
                        value_12 = _Cell(value_11)
                        _stmt_stack[-1].append(value_12)
                        value_13 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_9, value_12)
                        _stmt_stack[-1].append(value_13)
                        local_t2p_l1483_6c868bb847_13 = value_13
                        _roots.scopes[-1].append(local_t2p_l1483_6c868bb847_13)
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
                        value_15 = local_t2p_l1482_aa6db7a8dd_6
                        value_16 = _Cell(value_15)
                        _stmt_stack[-1].append(value_16)
                        value_17 = local_t2p_l1483_6c868bb847_13
                        value_18 = _Cell(value_17)
                        _stmt_stack[-1].append(value_18)
                        value_19 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_16, value_18)
                        _stmt_stack[-1].append(value_19)
                        local_t2p_l1484_3f2dd37de8_19 = value_19
                        _roots.scopes[-1].append(local_t2p_l1484_3f2dd37de8_19)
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
                    value_21 = local_t2p_l1484_3f2dd37de8_19
                    value_22 = _Cell(value_21)
                    _stmt_stack[-1].append(value_22)
                    value_23 = local_t2p_l1482_aa6db7a8dd_6
                    value_24 = _Cell(value_23)
                    _stmt_stack[-1].append(value_24)
                    value_25 = local_t2p_l1483_6c868bb847_13
                    value_26 = _Cell(value_25)
                    _stmt_stack[-1].append(value_26)
                    with _roots.heap.scope_context:
                        try:
                            value_27 = local_t2p_l1477_e6f7eae089_0.get()
                            value_28 = value_27
                            value_29 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_28,))
                            value_30 = _Cell(value_29)
                            value_31 = _Vector([value_30], 1)
                            local_t2p_l1485_573a8904c7_31 = _roots.bind(_Cell(value_31))
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_33 = _roots.keep(local_t2p_l1485_573a8904c7_31)
                        value_34 = value_33
                    value_35 = _Cell(value_34)
                    _stmt_stack[-1].append(value_35)
                    value_36 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_22, value_24, value_26, value_35)
                    _stmt_stack[-1].append(value_36)
                    value_37 = value_36
                _roots.operands[0].append(value_37)
                return value_37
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
