# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_npm_zod._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_npm_zod import _values as _storage
_linked_fn____npm_cache_packages_e149b34141797f1bdf_e38ddc68c7 = False
def fn____npm_cache_packages_e149b34141797f1bdf_e38ddc68c7(state, local_t2p_l14_1e0578a88a_0, local_t2p_l15_c11a0aeb31_1, local_t2p_l16_0ee134e0ea_2, local_t2p_l17_abcbcd630c_3, local_t2p_l18_8601e4b9fd_4):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_e38ddc68c7"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_e38ddc68c7, unit_7b3fe7ddb961, unit_ac73ed8aef22, unit_d79bc5f7d0bd
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_e38ddc68c7:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_e38ddc68c7 = True
    with state._heap.frame(state, (local_t2p_l14_1e0578a88a_0, local_t2p_l15_c11a0aeb31_1, local_t2p_l16_0ee134e0ea_2, local_t2p_l17_abcbcd630c_3, local_t2p_l18_8601e4b9fd_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_6 = local_t2p_l14_1e0578a88a_0.get()
                        _stmt_stack[-1].append(value_6)
                        value_7 = _Cell(value_6)
                        _stmt_stack[-1].append(value_7)
                        value_8 = _Cell("_zod")
                        _stmt_stack[-1].append(value_8)
                        value_9 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_7, value_8)
                        _stmt_stack[-1].append(value_9)
                        local_t2p_l19_4c1a73dcb3_9 = value_9
                        _roots.scopes[-1].append(local_t2p_l19_4c1a73dcb3_9)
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
                        value_11 = "message"
                        value_12 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_11,))
                        local_t2p_l20_414de710bd_12 = value_12
                        _roots.scopes[-1].append(local_t2p_l20_414de710bd_12)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    with _roots.heap.scope_context:
                        try:
                            value_14 = local_t2p_l18_8601e4b9fd_4.get()
                            local_t2p_l21_5df930dc86_14 = value_14
                            _roots.scopes[-1].append(local_t2p_l21_5df930dc86_14)
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_16 = local_t2p_l19_4c1a73dcb3_9
                            value_17 = _Cell(value_16)
                            _stmt_stack[-1].append(value_17)
                            value_18 = local_t2p_l20_414de710bd_12
                            value_19 = _Cell(value_18)
                            _stmt_stack[-1].append(value_19)
                            value_20 = local_t2p_l21_5df930dc86_14
                            value_21 = _Cell(value_20)
                            _stmt_stack[-1].append(value_21)
                            value_22 = _Cell(True)
                            _stmt_stack[-1].append(value_22)
                            value_23 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsSetKeyMode_350822____ffe83925bb(state, value_17, value_19, value_21, value_22)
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
                        value_24 = local_t2p_l21_5df930dc86_14
                        value_25 = value_24
                    value_26 = _roots.keep(value_25)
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
                value_27 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _roots.operands[0].append(value_27)
                return value_27
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_fcd7712006 = False
def fn____npm_cache_packages_e149b34141797f1bdf_fcd7712006(state, local_t2p_l234_99f8724dff_0, local_t2p_l235_26c22d455c_1, local_t2p_l236_fe30b3e5b5_2, local_t2p_l237_c486ecb3d7_3, local_t2p_l238_82cc8a8f4f_4):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_fcd7712006"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_fcd7712006, unit_3d0c4d3b503e, unit_4bfbd134225b, unit_4c9a89de43eb, unit_4d89f1d7a209, unit_6748c8aed5c7, unit_7b3fe7ddb961, unit_978244ecfe9e, unit_9cf40e83cb9a, unit_a28d0c353178, unit_a3f5c78ce292, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f3e69b8f1871, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_fcd7712006:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_npm_zod.units.v4.core.errors_9b5c07b2a9.functions import part_9 as unit_4bfbd134225b
        from pcc_npm_zod.units.v4.core.errors_9b5c07b2a9.functions import part_4 as unit_4c9a89de43eb
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_npm_zod.units.v4.core import errors_9b5c07b2a9 as unit_6748c8aed5c7
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_fcd7712006 = True
    with state._heap.frame(state, (local_t2p_l234_99f8724dff_0, local_t2p_l235_26c22d455c_1, local_t2p_l236_fe30b3e5b5_2, local_t2p_l237_c486ecb3d7_3, local_t2p_l238_82cc8a8f4f_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_6 = _Cell("proto")
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(False)
                _stmt_stack[-1].append(value_7)
                value_8 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_6, value_7)
                _stmt_stack[-1].append(value_8)
                local_t2p_l239_4a1fc9c484_8 = value_8
                _roots.scopes[-1].append(local_t2p_l239_4a1fc9c484_8)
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
                    try:
                        value_10 = local_t2p_l237_c486ecb3d7_3.get()
                        local_t2p_l240_b2de68daa3_10 = value_10
                        _roots.scopes[-1].append(local_t2p_l240_b2de68daa3_10)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    try:
                        value_12 = "name"
                        value_13 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_12,))
                        local_t2p_l241_ea025e53d8_13 = value_13
                        _roots.scopes[-1].append(local_t2p_l241_ea025e53d8_13)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    with _roots.heap.scope_context:
                        try:
                            value_15 = "$ZodError"
                            value_16 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_15,))
                            local_t2p_l242_b6edf2537f_16 = value_16
                            _roots.scopes[-1].append(local_t2p_l242_b6edf2537f_16)
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_18 = local_t2p_l240_b2de68daa3_10
                            value_19 = _Cell(value_18)
                            _stmt_stack[-1].append(value_19)
                            value_20 = local_t2p_l241_ea025e53d8_13
                            value_21 = _Cell(value_20)
                            _stmt_stack[-1].append(value_21)
                            value_22 = local_t2p_l242_b6edf2537f_16
                            value_23 = _Cell(value_22)
                            _stmt_stack[-1].append(value_23)
                            value_24 = _Cell(True)
                            _stmt_stack[-1].append(value_24)
                            value_25 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsSetKeyMode_350822____ffe83925bb(state, value_19, value_21, value_23, value_24)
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
                        value_26 = local_t2p_l242_b6edf2537f_16
                        value_27 = value_26
                    value_28 = _roots.keep(value_27)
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
                        value_29 = state.global____npm_cache_packages_e149b34141797f1bdf_bc24dadaff.get()
                        _stmt_stack[-1].append(value_29)
                        value_30 = _Cell(value_29)
                        _stmt_stack[-1].append(value_30)
                        value_31 = _Cell("_issuesDesc")
                        _stmt_stack[-1].append(value_31)
                        value_32 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_30, value_31)
                        _stmt_stack[-1].append(value_32)
                        local_t2p_l243_ca8ea9adc4_32 = value_32
                        _roots.scopes[-1].append(local_t2p_l243_ca8ea9adc4_32)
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
                        value_34 = "value"
                        value_35 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_34,))
                        local_t2p_l244_a1c0e986e2_35 = value_35
                        _roots.scopes[-1].append(local_t2p_l244_a1c0e986e2_35)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    with _roots.heap.scope_context:
                        try:
                            value_37 = local_t2p_l238_82cc8a8f4f_4.get()
                            local_t2p_l245_2dbae27358_37 = value_37
                            _roots.scopes[-1].append(local_t2p_l245_2dbae27358_37)
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_39 = local_t2p_l243_ca8ea9adc4_32
                            value_40 = _Cell(value_39)
                            _stmt_stack[-1].append(value_40)
                            value_41 = local_t2p_l244_a1c0e986e2_35
                            value_42 = _Cell(value_41)
                            _stmt_stack[-1].append(value_42)
                            value_43 = local_t2p_l245_2dbae27358_37
                            value_44 = _Cell(value_43)
                            _stmt_stack[-1].append(value_44)
                            value_45 = _Cell(True)
                            _stmt_stack[-1].append(value_45)
                            value_46 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsSetKeyMode_350822____ffe83925bb(state, value_40, value_42, value_44, value_45)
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
                        value_47 = local_t2p_l245_2dbae27358_37
                        value_48 = value_47
                    value_49 = _roots.keep(value_48)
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
                        value_50 = _Cell("Object")
                        _stmt_stack[-1].append(value_50)
                        value_51 = _Cell(True)
                        _stmt_stack[-1].append(value_51)
                        value_52 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_50, value_51)
                        _stmt_stack[-1].append(value_52)
                        local_t2p_l246_0cb76d6b74_52 = value_52
                        _roots.scopes[-1].append(local_t2p_l246_0cb76d6b74_52)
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
                        value_54 = local_t2p_l246_0cb76d6b74_52
                        value_55 = _Cell(value_54)
                        _stmt_stack[-1].append(value_55)
                        value_56 = "defineProperty"
                        value_57 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_56,))
                        _stmt_stack[-1].append(value_57)
                        value_58 = _Cell(value_57)
                        _stmt_stack[-1].append(value_58)
                        value_59 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_55, value_58)
                        _stmt_stack[-1].append(value_59)
                        local_t2p_l247_8ba40fafca_59 = value_59
                        _roots.scopes[-1].append(local_t2p_l247_8ba40fafca_59)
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
                        value_61 = local_t2p_l246_0cb76d6b74_52
                        value_62 = _Cell(value_61)
                        _stmt_stack[-1].append(value_62)
                        value_63 = local_t2p_l247_8ba40fafca_59
                        value_64 = _Cell(value_63)
                        _stmt_stack[-1].append(value_64)
                        value_65 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_62, value_64)
                        _stmt_stack[-1].append(value_65)
                        local_t2p_l248_babe08786a_65 = value_65
                        _roots.scopes[-1].append(local_t2p_l248_babe08786a_65)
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
                    value_67 = local_t2p_l248_babe08786a_65
                    value_68 = _Cell(value_67)
                    _stmt_stack[-1].append(value_68)
                    value_69 = local_t2p_l246_0cb76d6b74_52
                    value_70 = _Cell(value_69)
                    _stmt_stack[-1].append(value_70)
                    value_71 = local_t2p_l247_8ba40fafca_59
                    value_72 = _Cell(value_71)
                    _stmt_stack[-1].append(value_72)
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_73 = local_t2p_l237_c486ecb3d7_3.get()
                            _stmt_stack[-1].append(value_73)
                            value_74 = _Cell(value_73)
                            _stmt_stack[-1].append(value_74)
                            value_75 = "issues"
                            value_76 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_75,))
                            _stmt_stack[-1].append(value_76)
                            value_77 = _Cell(value_76)
                            _stmt_stack[-1].append(value_77)
                            value_78 = state.global____npm_cache_packages_e149b34141797f1bdf_bc24dadaff.get()
                            _stmt_stack[-1].append(value_78)
                            value_79 = _Cell(value_78)
                            _stmt_stack[-1].append(value_79)
                            value_80 = _Cell("_issuesDesc")
                            _stmt_stack[-1].append(value_80)
                            value_81 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_79, value_80)
                            _stmt_stack[-1].append(value_81)
                            value_82 = _Cell(value_81)
                            _stmt_stack[-1].append(value_82)
                            value_83 = _roots.keep(_Vector([value_74, value_77, value_82], 3))
                            local_t2p_l249_fdaedc4341_83 = _roots.bind(_Cell(value_83))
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
                        value_85 = _roots.keep(local_t2p_l249_fdaedc4341_83)
                        value_86 = value_85
                    value_87 = _Cell(value_86)
                    _stmt_stack[-1].append(value_87)
                    value_88 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_68, value_70, value_72, value_87)
                    _stmt_stack[-1].append(value_88)
                    value_89 = value_88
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
                        value_90 = state.global____npm_cache_packages_e149b34141797f1bdf_bc24dadaff.get()
                        _stmt_stack[-1].append(value_90)
                        value_91 = _Cell(value_90)
                        _stmt_stack[-1].append(value_91)
                        value_92 = _Cell("_issuesDesc")
                        _stmt_stack[-1].append(value_92)
                        value_93 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_91, value_92)
                        _stmt_stack[-1].append(value_93)
                        local_t2p_l250_56655f14ae_93 = value_93
                        _roots.scopes[-1].append(local_t2p_l250_56655f14ae_93)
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
                        value_95 = "value"
                        value_96 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_95,))
                        local_t2p_l251_ee109d0e5e_96 = value_96
                        _roots.scopes[-1].append(local_t2p_l251_ee109d0e5e_96)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_98 = _Cell("undefined")
                            _stmt_stack[-1].append(value_98)
                            value_99 = _Cell(True)
                            _stmt_stack[-1].append(value_99)
                            value_100 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_98, value_99)
                            _stmt_stack[-1].append(value_100)
                            local_t2p_l252_8ef0626be3_100 = value_100
                            _roots.scopes[-1].append(local_t2p_l252_8ef0626be3_100)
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
                            value_102 = local_t2p_l250_56655f14ae_93
                            value_103 = _Cell(value_102)
                            _stmt_stack[-1].append(value_103)
                            value_104 = local_t2p_l251_ee109d0e5e_96
                            value_105 = _Cell(value_104)
                            _stmt_stack[-1].append(value_105)
                            value_106 = local_t2p_l252_8ef0626be3_100
                            value_107 = _Cell(value_106)
                            _stmt_stack[-1].append(value_107)
                            value_108 = _Cell(True)
                            _stmt_stack[-1].append(value_108)
                            value_109 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsSetKeyMode_350822____ffe83925bb(state, value_103, value_105, value_107, value_108)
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
                        value_110 = local_t2p_l252_8ef0626be3_100
                        value_111 = value_110
                    value_112 = _roots.keep(value_111)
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
                        value_113 = _Cell("Object")
                        _stmt_stack[-1].append(value_113)
                        value_114 = _Cell(True)
                        _stmt_stack[-1].append(value_114)
                        value_115 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_113, value_114)
                        _stmt_stack[-1].append(value_115)
                        local_t2p_l253_976a7ba71d_115 = value_115
                        _roots.scopes[-1].append(local_t2p_l253_976a7ba71d_115)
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
                        value_117 = local_t2p_l253_976a7ba71d_115
                        value_118 = _Cell(value_117)
                        _stmt_stack[-1].append(value_118)
                        value_119 = "defineProperty"
                        value_120 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_119,))
                        _stmt_stack[-1].append(value_120)
                        value_121 = _Cell(value_120)
                        _stmt_stack[-1].append(value_121)
                        value_122 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_118, value_121)
                        _stmt_stack[-1].append(value_122)
                        local_t2p_l254_9eb1c5a67d_122 = value_122
                        _roots.scopes[-1].append(local_t2p_l254_9eb1c5a67d_122)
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
                        value_124 = local_t2p_l253_976a7ba71d_115
                        value_125 = _Cell(value_124)
                        _stmt_stack[-1].append(value_125)
                        value_126 = local_t2p_l254_9eb1c5a67d_122
                        value_127 = _Cell(value_126)
                        _stmt_stack[-1].append(value_127)
                        value_128 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_125, value_127)
                        _stmt_stack[-1].append(value_128)
                        local_t2p_l255_f3b5395029_128 = value_128
                        _roots.scopes[-1].append(local_t2p_l255_f3b5395029_128)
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
                    value_130 = local_t2p_l255_f3b5395029_128
                    value_131 = _Cell(value_130)
                    _stmt_stack[-1].append(value_131)
                    value_132 = local_t2p_l253_976a7ba71d_115
                    value_133 = _Cell(value_132)
                    _stmt_stack[-1].append(value_133)
                    value_134 = local_t2p_l254_9eb1c5a67d_122
                    value_135 = _Cell(value_134)
                    _stmt_stack[-1].append(value_135)
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_136 = local_t2p_l237_c486ecb3d7_3.get()
                            _stmt_stack[-1].append(value_136)
                            value_137 = _Cell(value_136)
                            _stmt_stack[-1].append(value_137)
                            value_138 = "message"
                            value_139 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_138,))
                            _stmt_stack[-1].append(value_139)
                            value_140 = _Cell(value_139)
                            _stmt_stack[-1].append(value_140)
                            value_141 = state.global____npm_cache_packages_e149b34141797f1bdf_dcae06f633.get()
                            _stmt_stack[-1].append(value_141)
                            value_142 = _Cell(value_141)
                            _stmt_stack[-1].append(value_142)
                            value_143 = _Cell("_messageDesc")
                            _stmt_stack[-1].append(value_143)
                            value_144 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_142, value_143)
                            _stmt_stack[-1].append(value_144)
                            value_145 = _Cell(value_144)
                            _stmt_stack[-1].append(value_145)
                            value_146 = _roots.keep(_Vector([value_137, value_140, value_145], 3))
                            local_t2p_l256_f6bd75e590_146 = _roots.bind(_Cell(value_146))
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
                        value_148 = _roots.keep(local_t2p_l256_f6bd75e590_146)
                        value_149 = value_148
                    value_150 = _Cell(value_149)
                    _stmt_stack[-1].append(value_150)
                    value_151 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_131, value_133, value_135, value_150)
                    _stmt_stack[-1].append(value_151)
                    value_152 = value_151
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
                value_153 = local_t2p_l239_4a1fc9c484_8
                value_154 = _Cell(value_153)
                _stmt_stack[-1].append(value_154)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_155 = _Cell("Object")
                        _stmt_stack[-1].append(value_155)
                        value_156 = _Cell(True)
                        _stmt_stack[-1].append(value_156)
                        value_157 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_155, value_156)
                        _stmt_stack[-1].append(value_157)
                        local_t2p_l257_5f50f1db47_157 = value_157
                        _roots.scopes[-1].append(local_t2p_l257_5f50f1db47_157)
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
                        value_159 = local_t2p_l257_5f50f1db47_157
                        value_160 = _Cell(value_159)
                        _stmt_stack[-1].append(value_160)
                        value_161 = "getPrototypeOf"
                        value_162 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_161,))
                        _stmt_stack[-1].append(value_162)
                        value_163 = _Cell(value_162)
                        _stmt_stack[-1].append(value_163)
                        value_164 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_160, value_163)
                        _stmt_stack[-1].append(value_164)
                        local_t2p_l258_e93f55970c_164 = value_164
                        _roots.scopes[-1].append(local_t2p_l258_e93f55970c_164)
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
                        value_166 = local_t2p_l257_5f50f1db47_157
                        value_167 = _Cell(value_166)
                        _stmt_stack[-1].append(value_167)
                        value_168 = local_t2p_l258_e93f55970c_164
                        value_169 = _Cell(value_168)
                        _stmt_stack[-1].append(value_169)
                        value_170 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_167, value_169)
                        _stmt_stack[-1].append(value_170)
                        local_t2p_l259_a965fa378c_170 = value_170
                        _roots.scopes[-1].append(local_t2p_l259_a965fa378c_170)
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
                    value_172 = local_t2p_l259_a965fa378c_170
                    value_173 = _Cell(value_172)
                    _stmt_stack[-1].append(value_173)
                    value_174 = local_t2p_l257_5f50f1db47_157
                    value_175 = _Cell(value_174)
                    _stmt_stack[-1].append(value_175)
                    value_176 = local_t2p_l258_e93f55970c_164
                    value_177 = _Cell(value_176)
                    _stmt_stack[-1].append(value_177)
                    with _roots.heap.scope_context:
                        try:
                            value_178 = local_t2p_l237_c486ecb3d7_3.get()
                            value_179 = _Cell(value_178)
                            value_180 = _Vector([value_179], 1)
                            local_t2p_l260_14554628c3_180 = _roots.bind(_Cell(value_180))
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_182 = _roots.keep(local_t2p_l260_14554628c3_180)
                        value_183 = value_182
                    value_184 = _Cell(value_183)
                    _stmt_stack[-1].append(value_184)
                    value_185 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_173, value_175, value_177, value_184)
                    _stmt_stack[-1].append(value_185)
                    value_186 = value_185
                value_187 = _Cell(value_186)
                _stmt_stack[-1].append(value_187)
                value_188 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_154, value_187)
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
                        value_189 = state.global____npm_cache_packages_e149b34141797f1bdf_689203b24d.get()
                        _stmt_stack[-1].append(value_189)
                        value_190 = _Cell(value_189)
                        _stmt_stack[-1].append(value_190)
                        value_191 = _Cell("_installedToString")
                        _stmt_stack[-1].append(value_191)
                        value_192 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_190, value_191)
                        _stmt_stack[-1].append(value_192)
                        local_t2p_l261_2cf8e99793_192 = value_192
                        _roots.scopes[-1].append(local_t2p_l261_2cf8e99793_192)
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
                        value_194 = local_t2p_l261_2cf8e99793_192
                        value_195 = _Cell(value_194)
                        _stmt_stack[-1].append(value_195)
                        value_196 = "has"
                        value_197 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_196,))
                        _stmt_stack[-1].append(value_197)
                        value_198 = _Cell(value_197)
                        _stmt_stack[-1].append(value_198)
                        value_199 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_195, value_198)
                        _stmt_stack[-1].append(value_199)
                        local_t2p_l262_1a84a42345_199 = value_199
                        _roots.scopes[-1].append(local_t2p_l262_1a84a42345_199)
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
                        value_201 = local_t2p_l261_2cf8e99793_192
                        value_202 = _Cell(value_201)
                        _stmt_stack[-1].append(value_202)
                        value_203 = local_t2p_l262_1a84a42345_199
                        value_204 = _Cell(value_203)
                        _stmt_stack[-1].append(value_204)
                        value_205 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_202, value_204)
                        _stmt_stack[-1].append(value_205)
                        local_t2p_l263_8a9df07565_205 = value_205
                        _roots.scopes[-1].append(local_t2p_l263_8a9df07565_205)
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
                    value_207 = local_t2p_l263_8a9df07565_205
                    value_208 = _Cell(value_207)
                    _stmt_stack[-1].append(value_208)
                    value_209 = local_t2p_l261_2cf8e99793_192
                    value_210 = _Cell(value_209)
                    _stmt_stack[-1].append(value_210)
                    value_211 = local_t2p_l262_1a84a42345_199
                    value_212 = _Cell(value_211)
                    _stmt_stack[-1].append(value_212)
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_213 = local_t2p_l239_4a1fc9c484_8
                            value_214 = _Cell(value_213)
                            _stmt_stack[-1].append(value_214)
                            value_215 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_214)
                            _stmt_stack[-1].append(value_215)
                            value_216 = _Cell(value_215)
                            _stmt_stack[-1].append(value_216)
                            value_217 = _roots.keep(_Vector([value_216], 1))
                            local_t2p_l264_f5e4a8caf5_217 = _roots.bind(_Cell(value_217))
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
                        value_219 = _roots.keep(local_t2p_l264_f5e4a8caf5_217)
                        value_220 = value_219
                    value_221 = _Cell(value_220)
                    _stmt_stack[-1].append(value_221)
                    value_222 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_208, value_210, value_212, value_221)
                    _stmt_stack[-1].append(value_222)
                    value_223 = value_222
                value_224 = _Cell(value_223)
                _stmt_stack[-1].append(value_224)
                value_225 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_224)
                value_226 = not (value_225)
                value_227 = value_226
                value_228 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_227,))
                _stmt_stack[-1].append(value_228)
                value_229 = _Cell(value_228)
                _stmt_stack[-1].append(value_229)
                value_230 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_229)
                if value_230:
                    _stmt_stack.append([])
                    try:
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                value_231 = state.global____npm_cache_packages_e149b34141797f1bdf_689203b24d.get()
                                _stmt_stack[-1].append(value_231)
                                value_232 = _Cell(value_231)
                                _stmt_stack[-1].append(value_232)
                                value_233 = _Cell("_installedToString")
                                _stmt_stack[-1].append(value_233)
                                value_234 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_232, value_233)
                                _stmt_stack[-1].append(value_234)
                                local_t2p_l265_b22032509d_234 = value_234
                                _roots.scopes[-1].append(local_t2p_l265_b22032509d_234)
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
                                value_236 = local_t2p_l265_b22032509d_234
                                value_237 = _Cell(value_236)
                                _stmt_stack[-1].append(value_237)
                                value_238 = "add"
                                value_239 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_238,))
                                _stmt_stack[-1].append(value_239)
                                value_240 = _Cell(value_239)
                                _stmt_stack[-1].append(value_240)
                                value_241 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_237, value_240)
                                _stmt_stack[-1].append(value_241)
                                local_t2p_l266_fee92970db_241 = value_241
                                _roots.scopes[-1].append(local_t2p_l266_fee92970db_241)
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
                                value_243 = local_t2p_l265_b22032509d_234
                                value_244 = _Cell(value_243)
                                _stmt_stack[-1].append(value_244)
                                value_245 = local_t2p_l266_fee92970db_241
                                value_246 = _Cell(value_245)
                                _stmt_stack[-1].append(value_246)
                                value_247 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_244, value_246)
                                _stmt_stack[-1].append(value_247)
                                local_t2p_l267_652bd99482_247 = value_247
                                _roots.scopes[-1].append(local_t2p_l267_652bd99482_247)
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
                            value_249 = local_t2p_l267_652bd99482_247
                            value_250 = _Cell(value_249)
                            _stmt_stack[-1].append(value_250)
                            value_251 = local_t2p_l265_b22032509d_234
                            value_252 = _Cell(value_251)
                            _stmt_stack[-1].append(value_252)
                            value_253 = local_t2p_l266_fee92970db_241
                            value_254 = _Cell(value_253)
                            _stmt_stack[-1].append(value_254)
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    value_255 = local_t2p_l239_4a1fc9c484_8
                                    value_256 = _Cell(value_255)
                                    _stmt_stack[-1].append(value_256)
                                    value_257 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_256)
                                    _stmt_stack[-1].append(value_257)
                                    value_258 = _Cell(value_257)
                                    _stmt_stack[-1].append(value_258)
                                    value_259 = _roots.keep(_Vector([value_258], 1))
                                    local_t2p_l268_7121389634_259 = _roots.bind(_Cell(value_259))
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
                                value_261 = _roots.keep(local_t2p_l268_7121389634_259)
                                value_262 = value_261
                            value_263 = _Cell(value_262)
                            _stmt_stack[-1].append(value_263)
                            value_264 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_250, value_252, value_254, value_263)
                            _stmt_stack[-1].append(value_264)
                            value_265 = value_264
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
                                value_266 = _Cell("Object")
                                _stmt_stack[-1].append(value_266)
                                value_267 = _Cell(True)
                                _stmt_stack[-1].append(value_267)
                                value_268 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_266, value_267)
                                _stmt_stack[-1].append(value_268)
                                local_t2p_l269_2fffba3d24_268 = value_268
                                _roots.scopes[-1].append(local_t2p_l269_2fffba3d24_268)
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
                                value_270 = local_t2p_l269_2fffba3d24_268
                                value_271 = _Cell(value_270)
                                _stmt_stack[-1].append(value_271)
                                value_272 = "defineProperty"
                                value_273 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_272,))
                                _stmt_stack[-1].append(value_273)
                                value_274 = _Cell(value_273)
                                _stmt_stack[-1].append(value_274)
                                value_275 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_271, value_274)
                                _stmt_stack[-1].append(value_275)
                                local_t2p_l270_e75ef8568a_275 = value_275
                                _roots.scopes[-1].append(local_t2p_l270_e75ef8568a_275)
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
                                value_277 = local_t2p_l269_2fffba3d24_268
                                value_278 = _Cell(value_277)
                                _stmt_stack[-1].append(value_278)
                                value_279 = local_t2p_l270_e75ef8568a_275
                                value_280 = _Cell(value_279)
                                _stmt_stack[-1].append(value_280)
                                value_281 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_278, value_280)
                                _stmt_stack[-1].append(value_281)
                                local_t2p_l271_bf8de92c10_281 = value_281
                                _roots.scopes[-1].append(local_t2p_l271_bf8de92c10_281)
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
                            value_283 = local_t2p_l271_bf8de92c10_281
                            value_284 = _Cell(value_283)
                            _stmt_stack[-1].append(value_284)
                            value_285 = local_t2p_l269_2fffba3d24_268
                            value_286 = _Cell(value_285)
                            _stmt_stack[-1].append(value_286)
                            value_287 = local_t2p_l270_e75ef8568a_275
                            value_288 = _Cell(value_287)
                            _stmt_stack[-1].append(value_288)
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    value_289 = local_t2p_l239_4a1fc9c484_8
                                    value_290 = _Cell(value_289)
                                    _stmt_stack[-1].append(value_290)
                                    value_291 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_290)
                                    _stmt_stack[-1].append(value_291)
                                    value_292 = _Cell(value_291)
                                    _stmt_stack[-1].append(value_292)
                                    value_293 = "toString"
                                    value_294 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_293,))
                                    _stmt_stack[-1].append(value_294)
                                    value_295 = _Cell(value_294)
                                    _stmt_stack[-1].append(value_295)
                                    with _roots.heap.scope_context:
                                        with _roots.heap.statement_context:
                                            value_296 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsObjectNew_20922____a57459e7b5(state)
                                            _stmt_stack[-1].append(value_296)
                                            local_t2p_l272_de3e04135b_296 = value_296
                                            _roots.scopes[-1].append(local_t2p_l272_de3e04135b_296)
                                        with _roots.heap.statement_context:
                                            value_298 = local_t2p_l272_de3e04135b_296
                                            value_299 = _Cell(value_298)
                                            _stmt_stack[-1].append(value_299)
                                            value_300 = _Cell("configurable")
                                            _stmt_stack[-1].append(value_300)
                                            value_301 = True
                                            value_302 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_301,))
                                            _stmt_stack[-1].append(value_302)
                                            value_303 = _Cell(value_302)
                                            _stmt_stack[-1].append(value_303)
                                            value_304 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_299, value_300, value_303)
                                        with _roots.heap.statement_context:
                                            value_305 = local_t2p_l272_de3e04135b_296
                                            value_306 = _Cell(value_305)
                                            _stmt_stack[-1].append(value_306)
                                            value_307 = _Cell("enumerable")
                                            _stmt_stack[-1].append(value_307)
                                            value_308 = False
                                            value_309 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_308,))
                                            _stmt_stack[-1].append(value_309)
                                            value_310 = _Cell(value_309)
                                            _stmt_stack[-1].append(value_310)
                                            value_311 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_306, value_307, value_310)
                                        with _roots.heap.statement_context:
                                            value_312 = local_t2p_l272_de3e04135b_296
                                            value_313 = _Cell(value_312)
                                            _stmt_stack[-1].append(value_313)
                                            value_314 = _Cell("get")
                                            _stmt_stack[-1].append(value_314)
                                            value_315 = _Cell("get")
                                            _stmt_stack[-1].append(value_315)
                                            value_316 = _Cell(0.0)
                                            _stmt_stack[-1].append(value_316)
                                            value_317 = _Cell("get() {\n                const value = () => this.message;\n                Object.defineProperty(this, \"toString\", { value, configurable: true, writable: true });\n                return value;\n            }")
                                            _stmt_stack[-1].append(value_317)
                                            value_318 = _Cell(False)
                                            _stmt_stack[-1].append(value_318)
                                            value_319 = _Cell(True)
                                            _stmt_stack[-1].append(value_319)
                                            def value_320():
                                                def invoke(argument0, argument1, argument2, argument3):
                                                    return unit_4bfbd134225b.fn____npm_cache_packages_e149b34141797f1bdf_974076d845(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                                                def clone():
                                                    return value_320()
                                                return _Function(unit_4bfbd134225b.fn____npm_cache_packages_e149b34141797f1bdf_974076d845, invoke, clone, state._function_code(unit_4bfbd134225b.fn____npm_cache_packages_e149b34141797f1bdf_974076d845), (state, ))
                                            value_321 = _roots.keep(value_320())
                                            value_322 = _Cell(value_321)
                                            _stmt_stack[-1].append(value_322)
                                            value_323 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSourceCallable_69742____9385e20999(state, value_315, value_316, value_317, value_318, value_319, value_322)
                                            _stmt_stack[-1].append(value_323)
                                            value_324 = _Cell(value_323)
                                            _stmt_stack[-1].append(value_324)
                                            value_325 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_313, value_314, value_324)
                                        with _roots.heap.statement_context:
                                            value_326 = local_t2p_l272_de3e04135b_296
                                            value_327 = _Cell(value_326)
                                            _stmt_stack[-1].append(value_327)
                                            value_328 = _Cell("set")
                                            _stmt_stack[-1].append(value_328)
                                            value_329 = _Cell("set")
                                            _stmt_stack[-1].append(value_329)
                                            value_330 = _Cell(1.0)
                                            _stmt_stack[-1].append(value_330)
                                            value_331 = _Cell("set(value) {\n                Object.defineProperty(this, \"toString\", { value, configurable: true, writable: true });\n            }")
                                            _stmt_stack[-1].append(value_331)
                                            value_332 = _Cell(False)
                                            _stmt_stack[-1].append(value_332)
                                            value_333 = _Cell(True)
                                            _stmt_stack[-1].append(value_333)
                                            def value_334():
                                                def invoke(argument0, argument1, argument2, argument3):
                                                    return unit_4c9a89de43eb.fn____npm_cache_packages_e149b34141797f1bdf_59aa1ea316(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                                                def clone():
                                                    return value_334()
                                                return _Function(unit_4c9a89de43eb.fn____npm_cache_packages_e149b34141797f1bdf_59aa1ea316, invoke, clone, state._function_code(unit_4c9a89de43eb.fn____npm_cache_packages_e149b34141797f1bdf_59aa1ea316), (state, ))
                                            value_335 = _roots.keep(value_334())
                                            value_336 = _Cell(value_335)
                                            _stmt_stack[-1].append(value_336)
                                            value_337 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSourceCallable_69742____9385e20999(state, value_329, value_330, value_331, value_332, value_333, value_336)
                                            _stmt_stack[-1].append(value_337)
                                            value_338 = _Cell(value_337)
                                            _stmt_stack[-1].append(value_338)
                                            value_339 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_327, value_328, value_338)
                                        value_340 = local_t2p_l272_de3e04135b_296
                                        value_341 = value_340
                                    value_342 = _Cell(value_341)
                                    _stmt_stack[-1].append(value_342)
                                    value_343 = _roots.keep(_Vector([value_292, value_295, value_342], 3))
                                    local_t2p_l273_599ca134c8_343 = _roots.bind(_Cell(value_343))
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
                                value_345 = _roots.keep(local_t2p_l273_599ca134c8_343)
                                value_346 = value_345
                            value_347 = _Cell(value_346)
                            _stmt_stack[-1].append(value_347)
                            value_348 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_284, value_286, value_288, value_347)
                            _stmt_stack[-1].append(value_348)
                            value_349 = value_348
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
            try:
                value_350 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _roots.operands[0].append(value_350)
                return value_350
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_3f78ec3af9 = False
def fn____npm_cache_packages_e149b34141797f1bdf_3f78ec3af9(state, local_t2p_l294_45012bf809_0, local_t2p_l295_2000fa4f39_1, local_t2p_l296_e9b6d1fa5b_2, local_t2p_l297_2848b409cc_3):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_3f78ec3af9"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_3f78ec3af9, unit_0caf6594dcc0
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_3f78ec3af9:
        from pcc_npm_zod.units.v4.core.errors_9b5c07b2a9.functions import part_b as unit_0caf6594dcc0
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_3f78ec3af9 = True
    with state._heap.frame(state, (local_t2p_l294_45012bf809_0, local_t2p_l295_2000fa4f39_1, local_t2p_l296_e9b6d1fa5b_2, local_t2p_l297_2848b409cc_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l297_2848b409cc_3.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l294_45012bf809_0.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l295_2000fa4f39_1.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = unit_0caf6594dcc0.fn____npm_cache_packages_e149b34141797f1bdf_ce0bc7187f(state, value_6, value_8, value_10)
                _stmt_stack[-1].append(value_11)
                _roots.operands[0].append(value_11)
                return value_11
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_d33c23ac21 = False
def fn____npm_cache_packages_e149b34141797f1bdf_d33c23ac21(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_d33c23ac21"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_d33c23ac21, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_d33c23ac21:
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_d33c23ac21 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = _Cell("$ZodError")
                _stmt_stack[-1].append(value_1)
                value_2 = _Cell(False)
                _stmt_stack[-1].append(value_2)
                value_3 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_1, value_2)
                _stmt_stack[-1].append(value_3)
                _roots.operands[0].append(value_3)
                return value_3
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
