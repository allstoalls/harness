# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_npm_zod._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_npm_zod import _values as _storage
_linked_fn____npm_cache_packages_e149b34141797f1bdf_7dec3d7976 = False
def fn____npm_cache_packages_e149b34141797f1bdf_7dec3d7976(state, local_t2p_l461_2459c399db_0, local_t2p_l462_8dbc4a143e_1, local_t2p_l463_04970c883d_2, local_t2p_l464_06b95a23fa_3):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_7dec3d7976"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_7dec3d7976, unit_4d89f1d7a209, unit_9cf40e83cb9a, unit_a3f5c78ce292, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_eff2fff6b687, unit_f3e69b8f1871
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_7dec3d7976:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_npm_zod.units.v4.core.util_ddfb7f8cc2.functions import part_8 as unit_eff2fff6b687
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_7dec3d7976 = True
    with state._heap.frame(state, (local_t2p_l461_2459c399db_0, local_t2p_l462_8dbc4a143e_1, local_t2p_l463_04970c883d_2, local_t2p_l464_06b95a23fa_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                value_5 = _Cell("Object")
                                _stmt_stack[-1].append(value_5)
                                value_6 = _Cell(True)
                                _stmt_stack[-1].append(value_6)
                                value_7 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_5, value_6)
                                _stmt_stack[-1].append(value_7)
                                local_t2p_l465_674f3ec0aa_7 = value_7
                                _roots.scopes[-1].append(local_t2p_l465_674f3ec0aa_7)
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
                                value_9 = local_t2p_l465_674f3ec0aa_7
                                value_10 = _Cell(value_9)
                                _stmt_stack[-1].append(value_10)
                                value_11 = "keys"
                                value_12 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_11,))
                                _stmt_stack[-1].append(value_12)
                                value_13 = _Cell(value_12)
                                _stmt_stack[-1].append(value_13)
                                value_14 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_10, value_13)
                                _stmt_stack[-1].append(value_14)
                                local_t2p_l466_b2a921a891_14 = value_14
                                _roots.scopes[-1].append(local_t2p_l466_b2a921a891_14)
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
                                value_16 = local_t2p_l465_674f3ec0aa_7
                                value_17 = _Cell(value_16)
                                _stmt_stack[-1].append(value_17)
                                value_18 = local_t2p_l466_b2a921a891_14
                                value_19 = _Cell(value_18)
                                _stmt_stack[-1].append(value_19)
                                value_20 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_17, value_19)
                                _stmt_stack[-1].append(value_20)
                                local_t2p_l467_77efe3b9a4_20 = value_20
                                _roots.scopes[-1].append(local_t2p_l467_77efe3b9a4_20)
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
                            value_22 = local_t2p_l467_77efe3b9a4_20
                            value_23 = _Cell(value_22)
                            _stmt_stack[-1].append(value_23)
                            value_24 = local_t2p_l465_674f3ec0aa_7
                            value_25 = _Cell(value_24)
                            _stmt_stack[-1].append(value_25)
                            value_26 = local_t2p_l466_b2a921a891_14
                            value_27 = _Cell(value_26)
                            _stmt_stack[-1].append(value_27)
                            with _roots.heap.scope_context:
                                try:
                                    value_28 = local_t2p_l464_06b95a23fa_3.get()
                                    value_29 = _Cell(value_28)
                                    value_30 = _Vector([value_29], 1)
                                    local_t2p_l468_2160f67ed6_30 = _roots.bind(_Cell(value_30))
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_32 = _roots.keep(local_t2p_l468_2160f67ed6_30)
                                value_33 = value_32
                            value_34 = _Cell(value_33)
                            _stmt_stack[-1].append(value_34)
                            value_35 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_23, value_25, value_27, value_34)
                            _stmt_stack[-1].append(value_35)
                            value_36 = value_35
                        local_t2p_l469_aa49a37ac2_36 = value_36
                        _roots.scopes[-1].append(local_t2p_l469_aa49a37ac2_36)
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
                        value_38 = local_t2p_l469_aa49a37ac2_36
                        value_39 = _Cell(value_38)
                        _stmt_stack[-1].append(value_39)
                        value_40 = "filter"
                        value_41 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_40,))
                        _stmt_stack[-1].append(value_41)
                        value_42 = _Cell(value_41)
                        _stmt_stack[-1].append(value_42)
                        value_43 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_39, value_42)
                        _stmt_stack[-1].append(value_43)
                        local_t2p_l470_0dc2b312c2_43 = value_43
                        _roots.scopes[-1].append(local_t2p_l470_0dc2b312c2_43)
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
                        value_45 = local_t2p_l469_aa49a37ac2_36
                        value_46 = _Cell(value_45)
                        _stmt_stack[-1].append(value_46)
                        value_47 = local_t2p_l470_0dc2b312c2_43
                        value_48 = _Cell(value_47)
                        _stmt_stack[-1].append(value_48)
                        value_49 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_46, value_48)
                        _stmt_stack[-1].append(value_49)
                        local_t2p_l471_c83676c4ec_49 = value_49
                        _roots.scopes[-1].append(local_t2p_l471_c83676c4ec_49)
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
                    value_51 = local_t2p_l471_c83676c4ec_49
                    value_52 = _Cell(value_51)
                    _stmt_stack[-1].append(value_52)
                    value_53 = local_t2p_l469_aa49a37ac2_36
                    value_54 = _Cell(value_53)
                    _stmt_stack[-1].append(value_54)
                    value_55 = local_t2p_l470_0dc2b312c2_43
                    value_56 = _Cell(value_55)
                    _stmt_stack[-1].append(value_56)
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_57 = _Cell("")
                            _stmt_stack[-1].append(value_57)
                            value_58 = _Cell(1.0)
                            _stmt_stack[-1].append(value_58)
                            value_59 = _Cell("(k) => {\n        return shape[k]._zod.optin !== undefined && shape[k]._zod.optout === \"optional\";\n    }")
                            _stmt_stack[-1].append(value_59)
                            value_60 = _Cell(False)
                            _stmt_stack[-1].append(value_60)
                            value_61 = _Cell(True)
                            _stmt_stack[-1].append(value_61)
                            value_62 = local_t2p_l464_06b95a23fa_3.get()
                            _stmt_stack[-1].append(value_62)
                            value_63 = _Cell(value_62)
                            _stmt_stack[-1].append(value_63)
                            def value_64(capture0):
                                def invoke(argument1, argument2, argument3, argument4):
                                    return unit_eff2fff6b687.fn____npm_cache_packages_e149b34141797f1bdf_49217e8d57(state, capture0, _Cell(argument1), _Cell(argument2), _Cell(argument3), _Cell(argument4))
                                def clone():
                                    value_65 = capture0.get()
                                    value_66 = _storage._copy_e18b50ad06c684(value_65, True)
                                    value_67 = _Cell(value_66)
                                    return value_64(value_67)
                                return _Function(unit_eff2fff6b687.fn____npm_cache_packages_e149b34141797f1bdf_49217e8d57, invoke, clone, state._function_code(unit_eff2fff6b687.fn____npm_cache_packages_e149b34141797f1bdf_49217e8d57), (state, capture0,))
                            value_68 = _roots.keep(value_64(value_63))
                            value_69 = _Cell(value_68)
                            _stmt_stack[-1].append(value_69)
                            value_70 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSourceCallable_69742____9385e20999(state, value_57, value_58, value_59, value_60, value_61, value_69)
                            _stmt_stack[-1].append(value_70)
                            value_71 = _Cell(value_70)
                            _stmt_stack[-1].append(value_71)
                            value_72 = _roots.keep(_Vector([value_71], 1))
                            local_t2p_l472_0e053d156a_72 = _roots.bind(_Cell(value_72))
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
                        value_74 = _roots.keep(local_t2p_l472_0e053d156a_72)
                        value_75 = value_74
                    value_76 = _Cell(value_75)
                    _stmt_stack[-1].append(value_76)
                    value_77 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_52, value_54, value_56, value_76)
                    _stmt_stack[-1].append(value_77)
                    value_78 = value_77
                _roots.operands[0].append(value_78)
                return value_78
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
                value_79 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _roots.operands[0].append(value_79)
                return value_79
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_25283bcc67 = False
def fn____npm_cache_packages_e149b34141797f1bdf_25283bcc67(state, local_t2p_l849_f06c4e3c00_0, local_t2p_l850_0b696ecda2_1, local_t2p_l851_e0ba5d4a20_2, local_t2p_l852_424eb2d74c_3):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_25283bcc67"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_25283bcc67, unit_232313f05355, unit_27fa1200fdb8, unit_4d89f1d7a209, unit_58f9b655bc45, unit_978244ecfe9e, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_ac73ed8aef22, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f3e69b8f1871, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_25283bcc67:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_npm_zod.units.v4.core import util_ddfb7f8cc2 as unit_27fa1200fdb8
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source import bitwise_5023304fae as unit_58f9b655bc45
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_25283bcc67 = True
    with state._heap.frame(state, (local_t2p_l849_f06c4e3c00_0, local_t2p_l850_0b696ecda2_1, local_t2p_l851_e0ba5d4a20_2, local_t2p_l852_424eb2d74c_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = _Cell("units")
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(False)
                _stmt_stack[-1].append(value_6)
                value_7 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_5, value_6)
                _stmt_stack[-1].append(value_7)
                local_t2p_l853_a16b08583d_7 = value_7
                _roots.scopes[-1].append(local_t2p_l853_a16b08583d_7)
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
                value_9 = _Cell("count")
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(True)
                _stmt_stack[-1].append(value_10)
                value_11 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_9, value_10)
                _stmt_stack[-1].append(value_11)
                local_t2p_l854_15d1a88b43_11 = _roots.bind(_Cell(value_11))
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
                value_13 = local_t2p_l853_a16b08583d_7
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = local_t2p_l852_424eb2d74c_3.get()
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell("length")
                _stmt_stack[-1].append(value_17)
                value_18 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_16, value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = _Cell(value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_14, value_19)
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
                        value_21 = state.global____npm_cache_packages_e149b34141797f1bdf_f4f8b55836.get()
                        _stmt_stack[-1].append(value_21)
                        value_22 = _Cell(value_21)
                        _stmt_stack[-1].append(value_22)
                        value_23 = _Cell("highSurrogate")
                        _stmt_stack[-1].append(value_23)
                        value_24 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_22, value_23)
                        _stmt_stack[-1].append(value_24)
                        local_t2p_l855_9448e4b991_24 = value_24
                        _roots.scopes[-1].append(local_t2p_l855_9448e4b991_24)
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
                        value_26 = local_t2p_l855_9448e4b991_24
                        value_27 = _Cell(value_26)
                        _stmt_stack[-1].append(value_27)
                        value_28 = "test"
                        value_29 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_28,))
                        _stmt_stack[-1].append(value_29)
                        value_30 = _Cell(value_29)
                        _stmt_stack[-1].append(value_30)
                        value_31 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_27, value_30)
                        _stmt_stack[-1].append(value_31)
                        local_t2p_l856_5b0935ece8_31 = value_31
                        _roots.scopes[-1].append(local_t2p_l856_5b0935ece8_31)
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
                        value_33 = local_t2p_l855_9448e4b991_24
                        value_34 = _Cell(value_33)
                        _stmt_stack[-1].append(value_34)
                        value_35 = local_t2p_l856_5b0935ece8_31
                        value_36 = _Cell(value_35)
                        _stmt_stack[-1].append(value_36)
                        value_37 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_34, value_36)
                        _stmt_stack[-1].append(value_37)
                        local_t2p_l857_d26d744a14_37 = value_37
                        _roots.scopes[-1].append(local_t2p_l857_d26d744a14_37)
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
                    value_39 = local_t2p_l857_d26d744a14_37
                    value_40 = _Cell(value_39)
                    _stmt_stack[-1].append(value_40)
                    value_41 = local_t2p_l855_9448e4b991_24
                    value_42 = _Cell(value_41)
                    _stmt_stack[-1].append(value_42)
                    value_43 = local_t2p_l856_5b0935ece8_31
                    value_44 = _Cell(value_43)
                    _stmt_stack[-1].append(value_44)
                    with _roots.heap.scope_context:
                        try:
                            value_45 = local_t2p_l852_424eb2d74c_3.get()
                            value_46 = _Cell(value_45)
                            value_47 = _Vector([value_46], 1)
                            local_t2p_l858_b94bc366e1_47 = _roots.bind(_Cell(value_47))
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_49 = _roots.keep(local_t2p_l858_b94bc366e1_47)
                        value_50 = value_49
                    value_51 = _Cell(value_50)
                    _stmt_stack[-1].append(value_51)
                    value_52 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_40, value_42, value_44, value_51)
                    _stmt_stack[-1].append(value_52)
                    value_53 = value_52
                value_54 = _Cell(value_53)
                _stmt_stack[-1].append(value_54)
                value_55 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_54)
                value_56 = not (value_55)
                value_57 = value_56
                value_58 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_57,))
                _stmt_stack[-1].append(value_58)
                value_59 = _Cell(value_58)
                _stmt_stack[-1].append(value_59)
                value_60 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_59)
                if value_60:
                    _stmt_stack.append([])
                    try:
                        value_61 = local_t2p_l853_a16b08583d_7
                        value_62 = _Cell(value_61)
                        _stmt_stack[-1].append(value_62)
                        value_63 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_62)
                        _stmt_stack[-1].append(value_63)
                        _roots.operands[0].append(value_63)
                        return value_63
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
                value_64 = local_t2p_l854_15d1a88b43_11.get()
                _stmt_stack[-1].append(value_64)
                value_65 = _Cell(value_64)
                _stmt_stack[-1].append(value_65)
                value_66 = local_t2p_l853_a16b08583d_7
                value_67 = _Cell(value_66)
                _stmt_stack[-1].append(value_67)
                value_68 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_67)
                _stmt_stack[-1].append(value_68)
                value_69 = _Cell(value_68)
                _stmt_stack[-1].append(value_69)
                value_70 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_65, value_69)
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
                    _stmt_stack.append([])
                    try:
                        value_71 = _Cell("i")
                        _stmt_stack[-1].append(value_71)
                        value_72 = _Cell(True)
                        _stmt_stack[-1].append(value_72)
                        value_73 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_71, value_72)
                        _stmt_stack[-1].append(value_73)
                        local_t2p_l859_766004e18a_73 = _roots.bind(_Cell(value_73))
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
                        value_75 = local_t2p_l859_766004e18a_73.get()
                        _stmt_stack[-1].append(value_75)
                        value_76 = _Cell(value_75)
                        _stmt_stack[-1].append(value_76)
                        value_77 = 0.0
                        value_78 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_77,))
                        _stmt_stack[-1].append(value_78)
                        value_79 = _Cell(value_78)
                        _stmt_stack[-1].append(value_79)
                        value_80 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_76, value_79)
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
                        value_81 = local_t2p_l859_766004e18a_73.get()
                        _stmt_stack[-1].append(value_81)
                        value_82 = _Cell(value_81)
                        _stmt_stack[-1].append(value_82)
                        value_83 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncNextIterationCell_f1a781de00(state, value_82)
                        _stmt_stack[-1].append(value_83)
                        local_t2p_l859_766004e18a_73.value = value_83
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
                        while True:
                            _stmt_stack.append([])
                            try:
                                value_84 = local_t2p_l859_766004e18a_73.get()
                                _stmt_stack[-1].append(value_84)
                                value_85 = _Cell(value_84)
                                _stmt_stack[-1].append(value_85)
                                value_86 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_85)
                                _stmt_stack[-1].append(value_86)
                                value_87 = _Cell(value_86)
                                _stmt_stack[-1].append(value_87)
                                value_88 = local_t2p_l853_a16b08583d_7
                                value_89 = _Cell(value_88)
                                _stmt_stack[-1].append(value_89)
                                value_90 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_89)
                                _stmt_stack[-1].append(value_90)
                                value_91 = _Cell(value_90)
                                _stmt_stack[-1].append(value_91)
                                value_92 = 1.0
                                value_93 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_92,))
                                _stmt_stack[-1].append(value_93)
                                value_94 = _Cell(value_93)
                                _stmt_stack[-1].append(value_94)
                                value_95 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSubtract_366606____685250664f(state, value_91, value_94)
                                _stmt_stack[-1].append(value_95)
                                value_96 = _Cell(value_95)
                                _stmt_stack[-1].append(value_96)
                                value_97 = _Cell("Lt")
                                _stmt_stack[-1].append(value_97)
                                value_98 = unit_232313f05355.fn_t2p_rt_core_ts_jsRelational_367694____976b4adf7a(state, value_87, value_96, value_97)
                                value_99 = value_98
                                value_100 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_99,))
                                _stmt_stack[-1].append(value_100)
                                value_101 = _Cell(value_100)
                                _stmt_stack[-1].append(value_101)
                                value_102 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_101)
                                value_103 = value_102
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
                            if not value_103:
                                break
                            try:
                                with _roots.heap.statement_context:
                                    with _roots.heap.scope_context:
                                        with _roots.heap.statement_context:
                                            def value_104():
                                                with _roots.heap.scope_context:
                                                    try:
                                                        value_105 = local_t2p_l852_424eb2d74c_3.get()
                                                        local_t2p_l860_be2c5d7a16_105 = value_105
                                                        _roots.scopes[-1].append(local_t2p_l860_be2c5d7a16_105)
                                                    finally:
                                                        if _stmt_heap.tables:
                                                            _stmt_heap.work += 1
                                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                _stmt_heap.collect()
                                                    with _roots.heap.statement_context:
                                                        value_107 = local_t2p_l860_be2c5d7a16_105
                                                        value_108 = _Cell(value_107)
                                                        _stmt_stack[-1].append(value_108)
                                                        value_109 = "charCodeAt"
                                                        value_110 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_109,))
                                                        _stmt_stack[-1].append(value_110)
                                                        value_111 = _Cell(value_110)
                                                        _stmt_stack[-1].append(value_111)
                                                        value_112 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_108, value_111)
                                                        _stmt_stack[-1].append(value_112)
                                                        local_t2p_l861_4b34706d3a_112 = value_112
                                                        _roots.scopes[-1].append(local_t2p_l861_4b34706d3a_112)
                                                    with _roots.heap.statement_context:
                                                        value_114 = local_t2p_l860_be2c5d7a16_105
                                                        value_115 = _Cell(value_114)
                                                        _stmt_stack[-1].append(value_115)
                                                        value_116 = local_t2p_l861_4b34706d3a_112
                                                        value_117 = _Cell(value_116)
                                                        _stmt_stack[-1].append(value_117)
                                                        value_118 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_115, value_117)
                                                        _stmt_stack[-1].append(value_118)
                                                        local_t2p_l862_a313879781_118 = value_118
                                                        _roots.scopes[-1].append(local_t2p_l862_a313879781_118)
                                                    value_120 = local_t2p_l862_a313879781_118
                                                    value_121 = _Cell(value_120)
                                                    _stmt_stack[-1].append(value_121)
                                                    value_122 = local_t2p_l860_be2c5d7a16_105
                                                    value_123 = _Cell(value_122)
                                                    _stmt_stack[-1].append(value_123)
                                                    value_124 = local_t2p_l861_4b34706d3a_112
                                                    value_125 = _Cell(value_124)
                                                    _stmt_stack[-1].append(value_125)
                                                    with _roots.heap.scope_context:
                                                        with _roots.heap.statement_context:
                                                            value_126 = local_t2p_l859_766004e18a_73.get()
                                                            _stmt_stack[-1].append(value_126)
                                                            value_127 = _Cell(value_126)
                                                            _stmt_stack[-1].append(value_127)
                                                            value_128 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_127)
                                                            _stmt_stack[-1].append(value_128)
                                                            value_129 = _Cell(value_128)
                                                            _stmt_stack[-1].append(value_129)
                                                            value_130 = _roots.keep(_Vector([value_129], 1))
                                                            local_t2p_l863_185c50f04b_130 = _roots.bind(_Cell(value_130))
                                                        value_132 = _roots.keep(local_t2p_l863_185c50f04b_130)
                                                        value_133 = value_132
                                                    value_134 = _Cell(value_133)
                                                    _stmt_stack[-1].append(value_134)
                                                    value_135 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_121, value_123, value_125, value_134)
                                                    _stmt_stack[-1].append(value_135)
                                                    value_136 = value_135
                                                return value_136
                                            value_137 = _roots.keep(value_104())
                                            value_138 = _Cell(value_137)
                                            _stmt_stack[-1].append(value_138)
                                            value_139 = 64512.0
                                            value_140 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_139,))
                                            _stmt_stack[-1].append(value_140)
                                            value_141 = _Cell(value_140)
                                            _stmt_stack[-1].append(value_141)
                                            value_142 = unit_58f9b655bc45.fn_t2p_rt_bitwise_ts_jsBitAnd_1337____61b94accd7(state, value_138, value_141)
                                            _stmt_stack[-1].append(value_142)
                                            value_143 = _Cell(value_142)
                                            _stmt_stack[-1].append(value_143)
                                            value_144 = 55296.0
                                            value_145 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_144,))
                                            _stmt_stack[-1].append(value_145)
                                            value_146 = _Cell(value_145)
                                            _stmt_stack[-1].append(value_146)
                                            value_147 = unit_232313f05355.fn_t2p_rt_core_ts_jsStrictEqual_117061____1e7d8e9286(state, value_143, value_146)
                                            value_148 = value_147
                                            value_149 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_148,))
                                            _stmt_stack[-1].append(value_149)
                                            local_t2p_l864_9b48ecaf9c_149 = value_149
                                            _roots.scopes[-1].append(local_t2p_l864_9b48ecaf9c_149)
                                        value_151 = local_t2p_l864_9b48ecaf9c_149
                                        value_152 = _Cell(value_151)
                                        _stmt_stack[-1].append(value_152)
                                        value_153 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_152)
                                        if value_153:
                                            def value_155():
                                                with _roots.heap.scope_context:
                                                    try:
                                                        value_156 = local_t2p_l852_424eb2d74c_3.get()
                                                        local_t2p_l865_9958778c42_156 = value_156
                                                        _roots.scopes[-1].append(local_t2p_l865_9958778c42_156)
                                                    finally:
                                                        if _stmt_heap.tables:
                                                            _stmt_heap.work += 1
                                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                _stmt_heap.collect()
                                                    with _roots.heap.statement_context:
                                                        value_158 = local_t2p_l865_9958778c42_156
                                                        value_159 = _Cell(value_158)
                                                        _stmt_stack[-1].append(value_159)
                                                        value_160 = "charCodeAt"
                                                        value_161 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_160,))
                                                        _stmt_stack[-1].append(value_161)
                                                        value_162 = _Cell(value_161)
                                                        _stmt_stack[-1].append(value_162)
                                                        value_163 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_159, value_162)
                                                        _stmt_stack[-1].append(value_163)
                                                        local_t2p_l866_cb98f1d38d_163 = value_163
                                                        _roots.scopes[-1].append(local_t2p_l866_cb98f1d38d_163)
                                                    with _roots.heap.statement_context:
                                                        value_165 = local_t2p_l865_9958778c42_156
                                                        value_166 = _Cell(value_165)
                                                        _stmt_stack[-1].append(value_166)
                                                        value_167 = local_t2p_l866_cb98f1d38d_163
                                                        value_168 = _Cell(value_167)
                                                        _stmt_stack[-1].append(value_168)
                                                        value_169 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_166, value_168)
                                                        _stmt_stack[-1].append(value_169)
                                                        local_t2p_l867_d5f4830ac0_169 = value_169
                                                        _roots.scopes[-1].append(local_t2p_l867_d5f4830ac0_169)
                                                    value_171 = local_t2p_l867_d5f4830ac0_169
                                                    value_172 = _Cell(value_171)
                                                    _stmt_stack[-1].append(value_172)
                                                    value_173 = local_t2p_l865_9958778c42_156
                                                    value_174 = _Cell(value_173)
                                                    _stmt_stack[-1].append(value_174)
                                                    value_175 = local_t2p_l866_cb98f1d38d_163
                                                    value_176 = _Cell(value_175)
                                                    _stmt_stack[-1].append(value_176)
                                                    with _roots.heap.scope_context:
                                                        with _roots.heap.statement_context:
                                                            value_177 = local_t2p_l859_766004e18a_73.get()
                                                            _stmt_stack[-1].append(value_177)
                                                            value_178 = _Cell(value_177)
                                                            _stmt_stack[-1].append(value_178)
                                                            value_179 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_178)
                                                            _stmt_stack[-1].append(value_179)
                                                            value_180 = _Cell(value_179)
                                                            _stmt_stack[-1].append(value_180)
                                                            value_181 = 1.0
                                                            value_182 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_181,))
                                                            _stmt_stack[-1].append(value_182)
                                                            value_183 = _Cell(value_182)
                                                            _stmt_stack[-1].append(value_183)
                                                            value_184 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_180, value_183)
                                                            _stmt_stack[-1].append(value_184)
                                                            value_185 = _Cell(value_184)
                                                            _stmt_stack[-1].append(value_185)
                                                            value_186 = _roots.keep(_Vector([value_185], 1))
                                                            local_t2p_l868_2819ecb2dc_186 = _roots.bind(_Cell(value_186))
                                                        value_188 = _roots.keep(local_t2p_l868_2819ecb2dc_186)
                                                        value_189 = value_188
                                                    value_190 = _Cell(value_189)
                                                    _stmt_stack[-1].append(value_190)
                                                    value_191 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_172, value_174, value_176, value_190)
                                                    _stmt_stack[-1].append(value_191)
                                                    value_192 = value_191
                                                return value_192
                                            value_193 = _roots.keep(value_155())
                                            value_194 = _Cell(value_193)
                                            _stmt_stack[-1].append(value_194)
                                            value_195 = 64512.0
                                            value_196 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_195,))
                                            _stmt_stack[-1].append(value_196)
                                            value_197 = _Cell(value_196)
                                            _stmt_stack[-1].append(value_197)
                                            value_198 = unit_58f9b655bc45.fn_t2p_rt_bitwise_ts_jsBitAnd_1337____61b94accd7(state, value_194, value_197)
                                            _stmt_stack[-1].append(value_198)
                                            value_199 = _Cell(value_198)
                                            _stmt_stack[-1].append(value_199)
                                            value_200 = 56320.0
                                            value_201 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_200,))
                                            _stmt_stack[-1].append(value_201)
                                            value_202 = _Cell(value_201)
                                            _stmt_stack[-1].append(value_202)
                                            value_203 = unit_232313f05355.fn_t2p_rt_core_ts_jsStrictEqual_117061____1e7d8e9286(state, value_199, value_202)
                                            value_204 = value_203
                                            value_205 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_204,))
                                            _stmt_stack[-1].append(value_205)
                                            value_154 = value_205
                                        else:
                                            value_206 = local_t2p_l864_9b48ecaf9c_149
                                            value_154 = value_206
                                        value_207 = _roots.keep(value_154)
                                    value_208 = _Cell(value_207)
                                    _stmt_stack[-1].append(value_208)
                                    value_209 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_208)
                                    if value_209:
                                        def value_210():
                                            with _roots.heap.statement_context:
                                                with _roots.heap.scope_context:
                                                    with _roots.heap.statement_context:
                                                        value_211 = local_t2p_l854_15d1a88b43_11.get()
                                                        _stmt_stack[-1].append(value_211)
                                                        value_212 = _Cell(value_211)
                                                        _stmt_stack[-1].append(value_212)
                                                        value_213 = _Cell("count")
                                                        _stmt_stack[-1].append(value_213)
                                                        value_214 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_212, value_213)
                                                        _stmt_stack[-1].append(value_214)
                                                        value_215 = _Cell(value_214)
                                                        _stmt_stack[-1].append(value_215)
                                                        value_216 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsToNumeric_155641____364f041e44(state, value_215)
                                                        _stmt_stack[-1].append(value_216)
                                                        local_t2p_l869_068c6b426f_216 = value_216
                                                        _roots.scopes[-1].append(local_t2p_l869_068c6b426f_216)
                                                    with _roots.heap.statement_context:
                                                        value_218 = local_t2p_l869_068c6b426f_216
                                                        value_219 = _Cell(value_218)
                                                        _stmt_stack[-1].append(value_219)
                                                        value_220 = _Cell(-1.0)
                                                        _stmt_stack[-1].append(value_220)
                                                        value_221 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsNumericStep_156836____94fb08fec5(state, value_219, value_220)
                                                        _stmt_stack[-1].append(value_221)
                                                        local_t2p_l870_1c97df3b8c_221 = value_221
                                                        _roots.scopes[-1].append(local_t2p_l870_1c97df3b8c_221)
                                                    with _roots.heap.statement_context:
                                                        value_223 = local_t2p_l854_15d1a88b43_11.get()
                                                        _stmt_stack[-1].append(value_223)
                                                        value_224 = _Cell(value_223)
                                                        _stmt_stack[-1].append(value_224)
                                                        value_225 = local_t2p_l870_1c97df3b8c_221
                                                        value_226 = _Cell(value_225)
                                                        _stmt_stack[-1].append(value_226)
                                                        value_227 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_224, value_226)
                                                    value_228 = local_t2p_l869_068c6b426f_216
                                                    value_229 = value_228
                                            with _roots.heap.statement_context:
                                                with _roots.heap.scope_context:
                                                    with _roots.heap.statement_context:
                                                        value_230 = local_t2p_l859_766004e18a_73.get()
                                                        _stmt_stack[-1].append(value_230)
                                                        value_231 = _Cell(value_230)
                                                        _stmt_stack[-1].append(value_231)
                                                        value_232 = _Cell("i")
                                                        _stmt_stack[-1].append(value_232)
                                                        value_233 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_231, value_232)
                                                        _stmt_stack[-1].append(value_233)
                                                        value_234 = _Cell(value_233)
                                                        _stmt_stack[-1].append(value_234)
                                                        value_235 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsToNumeric_155641____364f041e44(state, value_234)
                                                        _stmt_stack[-1].append(value_235)
                                                        local_t2p_l871_93477ab4a2_235 = value_235
                                                        _roots.scopes[-1].append(local_t2p_l871_93477ab4a2_235)
                                                    with _roots.heap.statement_context:
                                                        value_237 = local_t2p_l871_93477ab4a2_235
                                                        value_238 = _Cell(value_237)
                                                        _stmt_stack[-1].append(value_238)
                                                        value_239 = _Cell(1.0)
                                                        _stmt_stack[-1].append(value_239)
                                                        value_240 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsNumericStep_156836____94fb08fec5(state, value_238, value_239)
                                                        _stmt_stack[-1].append(value_240)
                                                        local_t2p_l872_b37558516d_240 = value_240
                                                        _roots.scopes[-1].append(local_t2p_l872_b37558516d_240)
                                                    with _roots.heap.statement_context:
                                                        value_242 = local_t2p_l859_766004e18a_73.get()
                                                        _stmt_stack[-1].append(value_242)
                                                        value_243 = _Cell(value_242)
                                                        _stmt_stack[-1].append(value_243)
                                                        value_244 = local_t2p_l872_b37558516d_240
                                                        value_245 = _Cell(value_244)
                                                        _stmt_stack[-1].append(value_245)
                                                        value_246 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_243, value_245)
                                                    value_247 = local_t2p_l871_93477ab4a2_235
                                                    value_248 = value_247
                                        value_210()
                                    else:
                                        pass
                            except _Continue:
                                pass
                            except _Break:
                                break
                            try:
                                _stmt_stack.append([])
                                try:
                                    value_249 = local_t2p_l859_766004e18a_73.get()
                                    _stmt_stack[-1].append(value_249)
                                    value_250 = _Cell(value_249)
                                    _stmt_stack[-1].append(value_250)
                                    value_251 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncNextIterationCell_f1a781de00(state, value_250)
                                    _stmt_stack[-1].append(value_251)
                                    local_t2p_l859_766004e18a_73.value = value_251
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
                                            value_252 = local_t2p_l859_766004e18a_73.get()
                                            _stmt_stack[-1].append(value_252)
                                            value_253 = _Cell(value_252)
                                            _stmt_stack[-1].append(value_253)
                                            value_254 = _Cell("i")
                                            _stmt_stack[-1].append(value_254)
                                            value_255 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_253, value_254)
                                            _stmt_stack[-1].append(value_255)
                                            value_256 = _Cell(value_255)
                                            _stmt_stack[-1].append(value_256)
                                            value_257 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsToNumeric_155641____364f041e44(state, value_256)
                                            _stmt_stack[-1].append(value_257)
                                            local_t2p_l873_0f0d041dcc_257 = value_257
                                            _roots.scopes[-1].append(local_t2p_l873_0f0d041dcc_257)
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
                                            value_259 = local_t2p_l873_0f0d041dcc_257
                                            value_260 = _Cell(value_259)
                                            _stmt_stack[-1].append(value_260)
                                            value_261 = _Cell(1.0)
                                            _stmt_stack[-1].append(value_261)
                                            value_262 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsNumericStep_156836____94fb08fec5(state, value_260, value_261)
                                            _stmt_stack[-1].append(value_262)
                                            local_t2p_l874_6b05b47c9c_262 = value_262
                                            _roots.scopes[-1].append(local_t2p_l874_6b05b47c9c_262)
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
                                            value_264 = local_t2p_l859_766004e18a_73.get()
                                            _stmt_stack[-1].append(value_264)
                                            value_265 = _Cell(value_264)
                                            _stmt_stack[-1].append(value_265)
                                            value_266 = local_t2p_l874_6b05b47c9c_262
                                            value_267 = _Cell(value_266)
                                            _stmt_stack[-1].append(value_267)
                                            value_268 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_265, value_267)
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
                                        value_269 = local_t2p_l873_0f0d041dcc_257
                                        value_270 = value_269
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
                                continue
                            except _Break:
                                break
            _stmt_stack.append([])
            try:
                value_271 = local_t2p_l854_15d1a88b43_11.get()
                _stmt_stack[-1].append(value_271)
                value_272 = _Cell(value_271)
                _stmt_stack[-1].append(value_272)
                value_273 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_272)
                _stmt_stack[-1].append(value_273)
                _roots.operands[0].append(value_273)
                return value_273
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
                value_274 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _roots.operands[0].append(value_274)
                return value_274
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_e876cc21e2 = False
def fn____npm_cache_packages_e149b34141797f1bdf_e876cc21e2(state, local_t2p_l1129_24b8944fa4_0, local_t2p_l1130_1245eab668_1, local_t2p_l1131_ecf8788dfa_2, local_t2p_l1132_4570ac54ee_3, local_t2p_l1133_0ef4a9882e_4, local_t2p_l1134_0760a10d62_5):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_e876cc21e2"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_e876cc21e2, unit_232313f05355, unit_27fa1200fdb8, unit_3d0c4d3b503e, unit_46f88973b4bb, unit_4d89f1d7a209, unit_51fda80c043a, unit_8fb20d2375d2, unit_978244ecfe9e, unit_9cf40e83cb9a, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac73ed8aef22, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f3e69b8f1871, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_e876cc21e2:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_npm_zod.units.v4.core import util_ddfb7f8cc2 as unit_27fa1200fdb8
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_npm_zod.units.v4.core.util_ddfb7f8cc2.functions import part_6 as unit_46f88973b4bb
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_npm_zod.units.v4.core.util_ddfb7f8cc2.functions import part_1 as unit_8fb20d2375d2
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_e876cc21e2 = True
    with state._heap.frame(state, (local_t2p_l1129_24b8944fa4_0, local_t2p_l1130_1245eab668_1, local_t2p_l1131_ecf8788dfa_2, local_t2p_l1132_4570ac54ee_3, local_t2p_l1133_0ef4a9882e_4, local_t2p_l1134_0760a10d62_5,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_7 = _Cell("proto")
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(False)
                _stmt_stack[-1].append(value_8)
                value_9 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_7, value_8)
                _stmt_stack[-1].append(value_9)
                local_t2p_l1135_2adecf0759_9 = value_9
                _roots.scopes[-1].append(local_t2p_l1135_2adecf0759_9)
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
                value_11 = local_t2p_l1135_2adecf0759_9
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_13 = _Cell("Object")
                        _stmt_stack[-1].append(value_13)
                        value_14 = _Cell(True)
                        _stmt_stack[-1].append(value_14)
                        value_15 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_13, value_14)
                        _stmt_stack[-1].append(value_15)
                        local_t2p_l1136_47c7ec5d96_15 = value_15
                        _roots.scopes[-1].append(local_t2p_l1136_47c7ec5d96_15)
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
                        value_17 = local_t2p_l1136_47c7ec5d96_15
                        value_18 = _Cell(value_17)
                        _stmt_stack[-1].append(value_18)
                        value_19 = "getPrototypeOf"
                        value_20 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_19,))
                        _stmt_stack[-1].append(value_20)
                        value_21 = _Cell(value_20)
                        _stmt_stack[-1].append(value_21)
                        value_22 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_18, value_21)
                        _stmt_stack[-1].append(value_22)
                        local_t2p_l1137_12b0df9f81_22 = value_22
                        _roots.scopes[-1].append(local_t2p_l1137_12b0df9f81_22)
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
                        value_24 = local_t2p_l1136_47c7ec5d96_15
                        value_25 = _Cell(value_24)
                        _stmt_stack[-1].append(value_25)
                        value_26 = local_t2p_l1137_12b0df9f81_22
                        value_27 = _Cell(value_26)
                        _stmt_stack[-1].append(value_27)
                        value_28 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_25, value_27)
                        _stmt_stack[-1].append(value_28)
                        local_t2p_l1138_803c20f5a9_28 = value_28
                        _roots.scopes[-1].append(local_t2p_l1138_803c20f5a9_28)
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
                    value_30 = local_t2p_l1138_803c20f5a9_28
                    value_31 = _Cell(value_30)
                    _stmt_stack[-1].append(value_31)
                    value_32 = local_t2p_l1136_47c7ec5d96_15
                    value_33 = _Cell(value_32)
                    _stmt_stack[-1].append(value_33)
                    value_34 = local_t2p_l1137_12b0df9f81_22
                    value_35 = _Cell(value_34)
                    _stmt_stack[-1].append(value_35)
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_36 = local_t2p_l1132_4570ac54ee_3.get()
                            _stmt_stack[-1].append(value_36)
                            value_37 = _Cell(value_36)
                            _stmt_stack[-1].append(value_37)
                            value_38 = _Cell("_zod")
                            _stmt_stack[-1].append(value_38)
                            value_39 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_37, value_38)
                            _stmt_stack[-1].append(value_39)
                            value_40 = _Cell(value_39)
                            _stmt_stack[-1].append(value_40)
                            value_41 = _roots.keep(_Vector([value_40], 1))
                            local_t2p_l1139_adc0719576_41 = _roots.bind(_Cell(value_41))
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
                        value_43 = _roots.keep(local_t2p_l1139_adc0719576_41)
                        value_44 = value_43
                    value_45 = _Cell(value_44)
                    _stmt_stack[-1].append(value_45)
                    value_46 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_31, value_33, value_35, value_45)
                    _stmt_stack[-1].append(value_46)
                    value_47 = value_46
                value_48 = _Cell(value_47)
                _stmt_stack[-1].append(value_48)
                value_49 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_12, value_48)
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
                        value_50 = local_t2p_l1135_2adecf0759_9
                        value_51 = _Cell(value_50)
                        _stmt_stack[-1].append(value_51)
                        value_52 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_51)
                        _stmt_stack[-1].append(value_52)
                        value_53 = _Cell(value_52)
                        _stmt_stack[-1].append(value_53)
                        value_54 = local_t2p_l1133_0ef4a9882e_4.get()
                        _stmt_stack[-1].append(value_54)
                        value_55 = _Cell(value_54)
                        _stmt_stack[-1].append(value_55)
                        value_56 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsIn_395481____1ba714026b(state, value_53, value_55)
                        value_57 = value_56
                        value_58 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_57,))
                        _stmt_stack[-1].append(value_58)
                        local_t2p_l1140_d1dba124eb_58 = value_58
                        _roots.scopes[-1].append(local_t2p_l1140_d1dba124eb_58)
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
                    value_60 = local_t2p_l1140_d1dba124eb_58
                    value_61 = _Cell(value_60)
                    _stmt_stack[-1].append(value_61)
                    value_62 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_61)
                    if value_62:
                        value_64 = state.global____npm_cache_packages_e149b34141797f1bdf_0267c40aaf.get()
                        _stmt_stack[-1].append(value_64)
                        value_65 = _Cell(value_64)
                        _stmt_stack[-1].append(value_65)
                        value_66 = _Cell("installing")
                        _stmt_stack[-1].append(value_66)
                        value_67 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_65, value_66)
                        _stmt_stack[-1].append(value_67)
                        value_68 = _Cell(value_67)
                        _stmt_stack[-1].append(value_68)
                        value_69 = local_t2p_l1132_4570ac54ee_3.get()
                        _stmt_stack[-1].append(value_69)
                        value_70 = _Cell(value_69)
                        _stmt_stack[-1].append(value_70)
                        value_71 = _Cell("_zod")
                        _stmt_stack[-1].append(value_71)
                        value_72 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_70, value_71)
                        _stmt_stack[-1].append(value_72)
                        value_73 = _Cell(value_72)
                        _stmt_stack[-1].append(value_73)
                        value_74 = unit_232313f05355.fn_t2p_rt_core_ts_jsStrictEqual_117061____1e7d8e9286(state, value_68, value_73)
                        value_75 = not (value_74)
                        value_76 = value_75
                        value_77 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_76,))
                        _stmt_stack[-1].append(value_77)
                        value_63 = value_77
                    else:
                        value_78 = local_t2p_l1140_d1dba124eb_58
                        value_63 = value_78
                    value_79 = _roots.keep(value_63)
                value_80 = _Cell(value_79)
                _stmt_stack[-1].append(value_80)
                value_81 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_80)
                if value_81:
                    _stmt_stack.append([])
                    try:
                        with _roots.heap.scope_context:
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    value_82 = _Cell("undefined")
                                    _stmt_stack[-1].append(value_82)
                                    value_83 = _Cell(True)
                                    _stmt_stack[-1].append(value_83)
                                    value_84 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_82, value_83)
                                    _stmt_stack[-1].append(value_84)
                                    local_t2p_l1141_7fa8b14fcb_84 = value_84
                                    _roots.scopes[-1].append(local_t2p_l1141_7fa8b14fcb_84)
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
                                    value_86 = state.global____npm_cache_packages_e149b34141797f1bdf_0267c40aaf.get()
                                    _stmt_stack[-1].append(value_86)
                                    value_87 = _Cell(value_86)
                                    _stmt_stack[-1].append(value_87)
                                    value_88 = local_t2p_l1141_7fa8b14fcb_84
                                    value_89 = _Cell(value_88)
                                    _stmt_stack[-1].append(value_89)
                                    value_90 = _Cell(False)
                                    _stmt_stack[-1].append(value_90)
                                    value_91 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleAssign_8091____8a03ad5090(state, value_87, value_89, value_90)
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
                                value_92 = local_t2p_l1141_7fa8b14fcb_84
                                value_93 = value_92
                            value_94 = _roots.keep(value_93)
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
                        value_95 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                        _roots.operands[0].append(value_95)
                        return value_95
                    finally:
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
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_96 = local_t2p_l1132_4570ac54ee_3.get()
                            _stmt_stack[-1].append(value_96)
                            value_97 = _Cell(value_96)
                            _stmt_stack[-1].append(value_97)
                            value_98 = _Cell("_zod")
                            _stmt_stack[-1].append(value_98)
                            value_99 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_97, value_98)
                            _stmt_stack[-1].append(value_99)
                            local_t2p_l1142_1894439895_99 = value_99
                            _roots.scopes[-1].append(local_t2p_l1142_1894439895_99)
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
                            value_101 = state.global____npm_cache_packages_e149b34141797f1bdf_0267c40aaf.get()
                            _stmt_stack[-1].append(value_101)
                            value_102 = _Cell(value_101)
                            _stmt_stack[-1].append(value_102)
                            value_103 = local_t2p_l1142_1894439895_99
                            value_104 = _Cell(value_103)
                            _stmt_stack[-1].append(value_104)
                            value_105 = _Cell(False)
                            _stmt_stack[-1].append(value_105)
                            value_106 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleAssign_8091____8a03ad5090(state, value_102, value_104, value_105)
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
                        value_107 = local_t2p_l1142_1894439895_99
                        value_108 = value_107
                    value_109 = _roots.keep(value_108)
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
                        value_110 = _Cell("Object")
                        _stmt_stack[-1].append(value_110)
                        value_111 = _Cell(True)
                        _stmt_stack[-1].append(value_111)
                        value_112 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_110, value_111)
                        _stmt_stack[-1].append(value_112)
                        local_t2p_l1143_8eebfb4069_112 = value_112
                        _roots.scopes[-1].append(local_t2p_l1143_8eebfb4069_112)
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
                        value_114 = local_t2p_l1143_8eebfb4069_112
                        value_115 = _Cell(value_114)
                        _stmt_stack[-1].append(value_115)
                        value_116 = "defineProperty"
                        value_117 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_116,))
                        _stmt_stack[-1].append(value_117)
                        value_118 = _Cell(value_117)
                        _stmt_stack[-1].append(value_118)
                        value_119 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_115, value_118)
                        _stmt_stack[-1].append(value_119)
                        local_t2p_l1144_c87b11c899_119 = value_119
                        _roots.scopes[-1].append(local_t2p_l1144_c87b11c899_119)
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
                        value_121 = local_t2p_l1143_8eebfb4069_112
                        value_122 = _Cell(value_121)
                        _stmt_stack[-1].append(value_122)
                        value_123 = local_t2p_l1144_c87b11c899_119
                        value_124 = _Cell(value_123)
                        _stmt_stack[-1].append(value_124)
                        value_125 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_122, value_124)
                        _stmt_stack[-1].append(value_125)
                        local_t2p_l1145_410750a4d8_125 = value_125
                        _roots.scopes[-1].append(local_t2p_l1145_410750a4d8_125)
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
                    value_127 = local_t2p_l1145_410750a4d8_125
                    value_128 = _Cell(value_127)
                    _stmt_stack[-1].append(value_128)
                    value_129 = local_t2p_l1143_8eebfb4069_112
                    value_130 = _Cell(value_129)
                    _stmt_stack[-1].append(value_130)
                    value_131 = local_t2p_l1144_c87b11c899_119
                    value_132 = _Cell(value_131)
                    _stmt_stack[-1].append(value_132)
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_133 = local_t2p_l1135_2adecf0759_9
                            value_134 = _Cell(value_133)
                            _stmt_stack[-1].append(value_134)
                            value_135 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_134)
                            _stmt_stack[-1].append(value_135)
                            value_136 = _Cell(value_135)
                            _stmt_stack[-1].append(value_136)
                            value_137 = local_t2p_l1133_0ef4a9882e_4.get()
                            _stmt_stack[-1].append(value_137)
                            value_138 = _Cell(value_137)
                            _stmt_stack[-1].append(value_138)
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    value_139 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsObjectNew_20922____a57459e7b5(state)
                                    _stmt_stack[-1].append(value_139)
                                    local_t2p_l1146_cfff42b6f7_139 = value_139
                                    _roots.scopes[-1].append(local_t2p_l1146_cfff42b6f7_139)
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
                                    value_141 = local_t2p_l1146_cfff42b6f7_139
                                    value_142 = _Cell(value_141)
                                    _stmt_stack[-1].append(value_142)
                                    value_143 = _Cell("configurable")
                                    _stmt_stack[-1].append(value_143)
                                    value_144 = True
                                    value_145 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_144,))
                                    _stmt_stack[-1].append(value_145)
                                    value_146 = _Cell(value_145)
                                    _stmt_stack[-1].append(value_146)
                                    value_147 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_142, value_143, value_146)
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
                                    value_148 = local_t2p_l1146_cfff42b6f7_139
                                    value_149 = _Cell(value_148)
                                    _stmt_stack[-1].append(value_149)
                                    value_150 = _Cell("get")
                                    _stmt_stack[-1].append(value_150)
                                    value_151 = _Cell("get")
                                    _stmt_stack[-1].append(value_151)
                                    value_152 = _Cell(0.0)
                                    _stmt_stack[-1].append(value_152)
                                    value_153 = _Cell("get() {\n            // Shadowed before computing so a re-entrant read from a recursive schema resolves to undefined instead of running the getter again.\n            Object.defineProperty(this, key, breaker);\n            const outer = broke;\n            broke = false;\n            try {\n                const value = compute(this);\n                // A result that resolved through a recursion break is recomputed once the graph is complete; everything else memoizes, undefined included.\n                if (broke)\n                    delete this[key];\n                else\n                    Object.defineProperty(this, key, { configurable: true, writable: true, value });\n                broke = broke || outer;\n                return value;\n            }\n            catch (err) {\n                // A compute that threw memoizes nothing, so a later read runs it again and fails the same way. The shadow goes with it, since leaving it installed would answer undefined for every later read.\n                delete this[key];\n                broke = broke || outer;\n                throw err;\n            }\n        }")
                                    _stmt_stack[-1].append(value_153)
                                    value_154 = _Cell(False)
                                    _stmt_stack[-1].append(value_154)
                                    value_155 = _Cell(True)
                                    _stmt_stack[-1].append(value_155)
                                    value_156 = local_t2p_l1133_0ef4a9882e_4.get()
                                    _stmt_stack[-1].append(value_156)
                                    value_157 = _Cell(value_156)
                                    _stmt_stack[-1].append(value_157)
                                    value_158 = local_t2p_l1134_0760a10d62_5.get()
                                    _stmt_stack[-1].append(value_158)
                                    value_159 = _Cell(value_158)
                                    _stmt_stack[-1].append(value_159)
                                    def value_160(capture0, capture1):
                                        def invoke(argument2, argument3, argument4, argument5):
                                            return unit_8fb20d2375d2.fn____npm_cache_packages_e149b34141797f1bdf_33f247ec92(state, capture0, capture1, _Cell(argument2), _Cell(argument3), _Cell(argument4), _Cell(argument5))
                                        def clone():
                                            value_161 = capture0.get()
                                            value_162 = _storage._copy_e18b50ad06c684(value_161, True)
                                            value_163 = _Cell(value_162)
                                            value_164 = capture1.get()
                                            value_165 = _storage._copy_e18b50ad06c684(value_164, True)
                                            value_166 = _Cell(value_165)
                                            return value_160(value_163, value_166)
                                        return _Function(unit_8fb20d2375d2.fn____npm_cache_packages_e149b34141797f1bdf_33f247ec92, invoke, clone, state._function_code(unit_8fb20d2375d2.fn____npm_cache_packages_e149b34141797f1bdf_33f247ec92), (state, capture0, capture1,))
                                    value_167 = _roots.keep(value_160(value_157, value_159))
                                    value_168 = _Cell(value_167)
                                    _stmt_stack[-1].append(value_168)
                                    value_169 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSourceCallable_69742____9385e20999(state, value_151, value_152, value_153, value_154, value_155, value_168)
                                    _stmt_stack[-1].append(value_169)
                                    value_170 = _Cell(value_169)
                                    _stmt_stack[-1].append(value_170)
                                    value_171 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_149, value_150, value_170)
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
                                    value_172 = local_t2p_l1146_cfff42b6f7_139
                                    value_173 = _Cell(value_172)
                                    _stmt_stack[-1].append(value_173)
                                    value_174 = _Cell("set")
                                    _stmt_stack[-1].append(value_174)
                                    value_175 = _Cell("set")
                                    _stmt_stack[-1].append(value_175)
                                    value_176 = _Cell(1.0)
                                    _stmt_stack[-1].append(value_176)
                                    value_177 = _Cell("set(value) {\n            Object.defineProperty(this, key, { configurable: true, writable: true, value });\n        }")
                                    _stmt_stack[-1].append(value_177)
                                    value_178 = _Cell(False)
                                    _stmt_stack[-1].append(value_178)
                                    value_179 = _Cell(True)
                                    _stmt_stack[-1].append(value_179)
                                    value_180 = local_t2p_l1133_0ef4a9882e_4.get()
                                    _stmt_stack[-1].append(value_180)
                                    value_181 = _Cell(value_180)
                                    _stmt_stack[-1].append(value_181)
                                    def value_182(capture0):
                                        def invoke(argument1, argument2, argument3, argument4):
                                            return unit_46f88973b4bb.fn____npm_cache_packages_e149b34141797f1bdf_4d174503dd(state, capture0, _Cell(argument1), _Cell(argument2), _Cell(argument3), _Cell(argument4))
                                        def clone():
                                            value_183 = capture0.get()
                                            value_184 = _storage._copy_e18b50ad06c684(value_183, True)
                                            value_185 = _Cell(value_184)
                                            return value_182(value_185)
                                        return _Function(unit_46f88973b4bb.fn____npm_cache_packages_e149b34141797f1bdf_4d174503dd, invoke, clone, state._function_code(unit_46f88973b4bb.fn____npm_cache_packages_e149b34141797f1bdf_4d174503dd), (state, capture0,))
                                    value_186 = _roots.keep(value_182(value_181))
                                    value_187 = _Cell(value_186)
                                    _stmt_stack[-1].append(value_187)
                                    value_188 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSourceCallable_69742____9385e20999(state, value_175, value_176, value_177, value_178, value_179, value_187)
                                    _stmt_stack[-1].append(value_188)
                                    value_189 = _Cell(value_188)
                                    _stmt_stack[-1].append(value_189)
                                    value_190 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_173, value_174, value_189)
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
                                value_191 = local_t2p_l1146_cfff42b6f7_139
                                value_192 = value_191
                            value_193 = _Cell(value_192)
                            _stmt_stack[-1].append(value_193)
                            value_194 = _roots.keep(_Vector([value_136, value_138, value_193], 3))
                            local_t2p_l1147_0f0441cc3f_194 = _roots.bind(_Cell(value_194))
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
                        value_196 = _roots.keep(local_t2p_l1147_0f0441cc3f_194)
                        value_197 = value_196
                    value_198 = _Cell(value_197)
                    _stmt_stack[-1].append(value_198)
                    value_199 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_128, value_130, value_132, value_198)
                    _stmt_stack[-1].append(value_199)
                    value_200 = value_199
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
                value_201 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _roots.operands[0].append(value_201)
                return value_201
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_ebcd880291 = False
def fn____npm_cache_packages_e149b34141797f1bdf_ebcd880291(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_ebcd880291"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_ebcd880291, unit_05c5b9600a1d
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_ebcd880291:
        from pcc_npm_zod.units.v4.core import core_16267fbb1d as unit_05c5b9600a1d
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_ebcd880291 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            try:
                value_1 = state.global____npm_cache_packages_e149b34141797f1bdf_63a5eda812.get()
                value_2 = _Cell(value_1)
                value_3 = _Vector([value_2], 1)
                local_t2p_l1193_dbd913d0dd_3 = _roots.bind(_Cell(value_3))
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                value_5 = local_t2p_l1193_dbd913d0dd_3
                _roots.operands[0].append(value_5)
                return value_5
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_31f435b01a = False
def fn____npm_cache_packages_e149b34141797f1bdf_31f435b01a(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_31f435b01a"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_31f435b01a, unit_5f1acd6a945c, unit_a4969f2b5aad
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_31f435b01a:
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from pcc_npm_zod.units.v4.core.util_ddfb7f8cc2.functions import part_f as unit_a4969f2b5aad
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_31f435b01a = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = _Cell("globalConfig")
                _stmt_stack[-1].append(value_1)
                value_2 = _Cell("./core.js")
                _stmt_stack[-1].append(value_2)
                def value_3():
                    def invoke():
                        return unit_a4969f2b5aad.fn____npm_cache_packages_e149b34141797f1bdf_bc4435d895(state)
                    def clone():
                        return value_3()
                    return _Function(unit_a4969f2b5aad.fn____npm_cache_packages_e149b34141797f1bdf_bc4435d895, invoke, clone, state._function_code(unit_a4969f2b5aad.fn____npm_cache_packages_e149b34141797f1bdf_bc4435d895), (state, ))
                value_4 = _roots.keep(value_3())
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleImportB_f4146a38f0(state, value_1, value_2, value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = _roots.keep(_Vector([value_7], 1))
                local_t2p_l1195_3eea0226e0_8 = _roots.bind(_Cell(value_8))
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
                value_10 = local_t2p_l1195_3eea0226e0_8
                _roots.operands[0].append(value_10)
                return value_10
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_ccbfbc9564 = False
def fn____npm_cache_packages_e149b34141797f1bdf_ccbfbc9564(state, local_t2p_l1200_450631a926_0, local_t2p_l1201_bfcf2f5176_1, local_t2p_l1202_1dbed34ea7_2, local_t2p_l1203_39f90e2dc3_3):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_ccbfbc9564"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_ccbfbc9564, unit_8fb20d2375d2, unit_c5fed1039dd5
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_ccbfbc9564:
        from pcc_npm_zod.units.v4.core.util_ddfb7f8cc2.functions import part_1 as unit_8fb20d2375d2
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_ccbfbc9564 = True
    with state._heap.frame(state, (local_t2p_l1200_450631a926_0, local_t2p_l1201_bfcf2f5176_1, local_t2p_l1202_1dbed34ea7_2, local_t2p_l1203_39f90e2dc3_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l1203_39f90e2dc3_3.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l1200_450631a926_0.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l1201_bfcf2f5176_1.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l1203_39f90e2dc3_3.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(0.0)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_12, value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = unit_8fb20d2375d2.fn____npm_cache_packages_e149b34141797f1bdf_976e8b77ef(state, value_6, value_8, value_10, value_15)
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_fea3c1313d = False
def fn____npm_cache_packages_e149b34141797f1bdf_fea3c1313d(state, local_t2p_l1296_9c730cf0af_0, local_t2p_l1297_92a6578337_1, local_t2p_l1298_908198bfe8_2, local_t2p_l1299_edf5fcfe9a_3, local_t2p_l1300_e1827f414e_4, local_t2p_l1301_92099740ff_5):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_fea3c1313d"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_fea3c1313d, unit_232313f05355, unit_27fa1200fdb8, unit_978244ecfe9e, unit_9cf40e83cb9a, unit_a28d0c353178, unit_d79bc5f7d0bd, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_fea3c1313d:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_npm_zod.units.v4.core import util_ddfb7f8cc2 as unit_27fa1200fdb8
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_fea3c1313d = True
    with state._heap.frame(state, (local_t2p_l1296_9c730cf0af_0, local_t2p_l1297_92a6578337_1, local_t2p_l1298_908198bfe8_2, local_t2p_l1299_edf5fcfe9a_3, local_t2p_l1300_e1827f414e_4, local_t2p_l1301_92099740ff_5,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_7 = local_t2p_l1297_92a6578337_1.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = state.global____npm_cache_packages_e149b34141797f1bdf_d251c82728.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell("EVALUATING")
                _stmt_stack[-1].append(value_13)
                value_14 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_12, value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = unit_232313f05355.fn_t2p_rt_core_ts_jsStrictEqual_117061____1e7d8e9286(state, value_10, value_15)
                value_17 = value_16
                value_18 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_17,))
                _stmt_stack[-1].append(value_18)
                value_19 = _Cell(value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_19)
                if value_20:
                    _stmt_stack.append([])
                    try:
                        value_21 = _Cell("undefined")
                        _stmt_stack[-1].append(value_21)
                        value_22 = _Cell(True)
                        _stmt_stack[-1].append(value_22)
                        value_23 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_21, value_22)
                        _stmt_stack[-1].append(value_23)
                        _roots.operands[0].append(value_23)
                        return value_23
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
                value_24 = local_t2p_l1297_92a6578337_1.get()
                _stmt_stack[-1].append(value_24)
                value_25 = _Cell(value_24)
                _stmt_stack[-1].append(value_25)
                value_26 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_25)
                _stmt_stack[-1].append(value_26)
                value_27 = _Cell(value_26)
                _stmt_stack[-1].append(value_27)
                value_28 = _Cell("undefined")
                _stmt_stack[-1].append(value_28)
                value_29 = _Cell(True)
                _stmt_stack[-1].append(value_29)
                value_30 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_28, value_29)
                _stmt_stack[-1].append(value_30)
                value_31 = _Cell(value_30)
                _stmt_stack[-1].append(value_31)
                value_32 = unit_232313f05355.fn_t2p_rt_core_ts_jsStrictEqual_117061____1e7d8e9286(state, value_27, value_31)
                value_33 = value_32
                value_34 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_33,))
                _stmt_stack[-1].append(value_34)
                value_35 = _Cell(value_34)
                _stmt_stack[-1].append(value_35)
                value_36 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_35)
                if value_36:
                    _stmt_stack.append([])
                    try:
                        with _roots.heap.scope_context:
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    value_37 = state.global____npm_cache_packages_e149b34141797f1bdf_d251c82728.get()
                                    _stmt_stack[-1].append(value_37)
                                    value_38 = _Cell(value_37)
                                    _stmt_stack[-1].append(value_38)
                                    value_39 = _Cell("EVALUATING")
                                    _stmt_stack[-1].append(value_39)
                                    value_40 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_38, value_39)
                                    _stmt_stack[-1].append(value_40)
                                    local_t2p_l1302_fa0bc6be84_40 = value_40
                                    _roots.scopes[-1].append(local_t2p_l1302_fa0bc6be84_40)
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
                                    value_42 = local_t2p_l1297_92a6578337_1.get()
                                    _stmt_stack[-1].append(value_42)
                                    value_43 = _Cell(value_42)
                                    _stmt_stack[-1].append(value_43)
                                    value_44 = local_t2p_l1302_fa0bc6be84_40
                                    value_45 = _Cell(value_44)
                                    _stmt_stack[-1].append(value_45)
                                    value_46 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_43, value_45)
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
                                value_47 = local_t2p_l1302_fa0bc6be84_40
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
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    value_50 = local_t2p_l1296_9c730cf0af_0.get()
                                    _stmt_stack[-1].append(value_50)
                                    value_51 = _Cell(value_50)
                                    _stmt_stack[-1].append(value_51)
                                    value_52 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                    _stmt_stack[-1].append(value_52)
                                    value_53 = _Cell(value_52)
                                    _stmt_stack[-1].append(value_53)
                                    with _roots.heap.scope_context:
                                        try:
                                            value_54 = _Vector([], 0)
                                            local_t2p_l1303_885e366366_54 = _roots.bind(_Cell(value_54))
                                        finally:
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        value_56 = _roots.keep(local_t2p_l1303_885e366366_54)
                                        value_57 = value_56
                                    value_58 = _Cell(value_57)
                                    _stmt_stack[-1].append(value_58)
                                    value_59 = _Cell("getter")
                                    _stmt_stack[-1].append(value_59)
                                    value_60 = _Cell(True)
                                    _stmt_stack[-1].append(value_60)
                                    value_61 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_51, value_53, value_58, value_59, value_60)
                                    _stmt_stack[-1].append(value_61)
                                    local_t2p_l1304_72c49bd72d_61 = value_61
                                    _roots.scopes[-1].append(local_t2p_l1304_72c49bd72d_61)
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
                                    value_63 = local_t2p_l1297_92a6578337_1.get()
                                    _stmt_stack[-1].append(value_63)
                                    value_64 = _Cell(value_63)
                                    _stmt_stack[-1].append(value_64)
                                    value_65 = local_t2p_l1304_72c49bd72d_61
                                    value_66 = _Cell(value_65)
                                    _stmt_stack[-1].append(value_66)
                                    value_67 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_64, value_66)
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
                                value_68 = local_t2p_l1304_72c49bd72d_61
                                value_69 = value_68
                            value_70 = _roots.keep(value_69)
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
                value_71 = local_t2p_l1297_92a6578337_1.get()
                _stmt_stack[-1].append(value_71)
                value_72 = _Cell(value_71)
                _stmt_stack[-1].append(value_72)
                value_73 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_72)
                _stmt_stack[-1].append(value_73)
                _roots.operands[0].append(value_73)
                return value_73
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
                value_74 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _roots.operands[0].append(value_74)
                return value_74
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_74e6932584 = False
def fn____npm_cache_packages_e149b34141797f1bdf_74e6932584(state, local_t2p_l1333_9295fcca58_0, local_t2p_l1334_c303ee934b_1, local_t2p_l1335_3202cb875a_2, local_t2p_l1336_2c2947d66e_3):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_74e6932584"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_74e6932584, unit_a6ebd21cccb4, unit_c5fed1039dd5
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_74e6932584:
        from pcc_npm_zod.units.v4.core.util_ddfb7f8cc2.functions import part_3 as unit_a6ebd21cccb4
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_74e6932584 = True
    with state._heap.frame(state, (local_t2p_l1333_9295fcca58_0, local_t2p_l1334_c303ee934b_1, local_t2p_l1335_3202cb875a_2, local_t2p_l1336_2c2947d66e_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l1334_c303ee934b_1.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l1336_2c2947d66e_3.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l1333_9295fcca58_0.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l1336_2c2947d66e_3.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(0.0)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_12, value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = local_t2p_l1336_2c2947d66e_3.get()
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(1.0)
                _stmt_stack[-1].append(value_18)
                value_19 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_17, value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = local_t2p_l1336_2c2947d66e_3.get()
                _stmt_stack[-1].append(value_21)
                value_22 = _Cell(value_21)
                _stmt_stack[-1].append(value_22)
                value_23 = _Cell(2.0)
                _stmt_stack[-1].append(value_23)
                value_24 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_22, value_23)
                _stmt_stack[-1].append(value_24)
                value_25 = _Cell(value_24)
                _stmt_stack[-1].append(value_25)
                value_26 = unit_a6ebd21cccb4.fn____npm_cache_packages_e149b34141797f1bdf_673534484a(state, value_6, value_8, value_10, value_15, value_20, value_25)
                _stmt_stack[-1].append(value_26)
                _roots.operands[0].append(value_26)
                return value_26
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_4d1544377a = False
def fn____npm_cache_packages_e149b34141797f1bdf_4d1544377a(state, local_t2p_l1400_13202c67ed_0, local_t2p_l1401_297f19986d_1, local_t2p_l1402_bacab908d2_2, local_t2p_l1403_a9d081a42f_3):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_4d1544377a"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_4d1544377a, unit_c5fed1039dd5, unit_eff2fff6b687
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_4d1544377a:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_npm_zod.units.v4.core.util_ddfb7f8cc2.functions import part_8 as unit_eff2fff6b687
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_4d1544377a = True
    with state._heap.frame(state, (local_t2p_l1400_13202c67ed_0, local_t2p_l1401_297f19986d_1, local_t2p_l1402_bacab908d2_2, local_t2p_l1403_a9d081a42f_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l1403_a9d081a42f_3.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l1400_13202c67ed_0.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l1401_297f19986d_1.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l1403_a9d081a42f_3.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(0.0)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_12, value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = local_t2p_l1403_a9d081a42f_3.get()
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(1.0)
                _stmt_stack[-1].append(value_18)
                value_19 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_17, value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = unit_eff2fff6b687.fn____npm_cache_packages_e149b34141797f1bdf_cad842aa6b(state, value_6, value_8, value_10, value_15, value_20)
                _stmt_stack[-1].append(value_21)
                _roots.operands[0].append(value_21)
                return value_21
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_289392b10f = False
def fn____npm_cache_packages_e149b34141797f1bdf_289392b10f(state, local_t2p_l1436_130cf73c22_0, local_t2p_l1437_9a268fad33_1, local_t2p_l1438_abc0c0ef06_2, local_t2p_l1439_1cd52adf1f_3):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_289392b10f"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_289392b10f, unit_71a4a3d5067f, unit_de618a50001c
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_289392b10f:
        from pcc_npm_zod.units.v4.core.util_ddfb7f8cc2.functions import part_b as unit_71a4a3d5067f
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_289392b10f = True
    with state._heap.frame(state, (local_t2p_l1436_130cf73c22_0, local_t2p_l1437_9a268fad33_1, local_t2p_l1438_abc0c0ef06_2, local_t2p_l1439_1cd52adf1f_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l1439_1cd52adf1f_3.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l1436_130cf73c22_0.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l1437_9a268fad33_1.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l1439_1cd52adf1f_3.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(0.0)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_de618a50001c.fn_t2p_rt_core_ts_jsArgsFrom_102063____f77b86cb42(state, value_12, value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = unit_71a4a3d5067f.fn____npm_cache_packages_e149b34141797f1bdf_9470cffecf(state, value_6, value_8, value_10, value_15)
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_9ce709d271 = False
def fn____npm_cache_packages_e149b34141797f1bdf_9ce709d271(state, local_t2p_l1594_3dcc330c67_0, local_t2p_l1595_1da9b876fe_1, local_t2p_l1596_c4e2ed7e59_2, local_t2p_l1597_81ec187a82_3, local_t2p_l1598_3960fbc2a8_4, local_t2p_l1599_184872641d_5):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_9ce709d271"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_9ce709d271, unit_a4969f2b5aad, unit_c5fed1039dd5
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_9ce709d271:
        from pcc_npm_zod.units.v4.core.util_ddfb7f8cc2.functions import part_f as unit_a4969f2b5aad
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_9ce709d271 = True
    with state._heap.frame(state, (local_t2p_l1594_3dcc330c67_0, local_t2p_l1595_1da9b876fe_1, local_t2p_l1596_c4e2ed7e59_2, local_t2p_l1597_81ec187a82_3, local_t2p_l1598_3960fbc2a8_4, local_t2p_l1599_184872641d_5,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_7 = local_t2p_l1594_3dcc330c67_0.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l1595_1da9b876fe_1.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l1599_184872641d_5.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = local_t2p_l1596_c4e2ed7e59_2.get()
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = local_t2p_l1597_81ec187a82_3.get()
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = local_t2p_l1598_3960fbc2a8_4.get()
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = local_t2p_l1599_184872641d_5.get()
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell(0.0)
                _stmt_stack[-1].append(value_21)
                value_22 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_20, value_21)
                _stmt_stack[-1].append(value_22)
                value_23 = _Cell(value_22)
                _stmt_stack[-1].append(value_23)
                value_24 = local_t2p_l1599_184872641d_5.get()
                _stmt_stack[-1].append(value_24)
                value_25 = _Cell(value_24)
                _stmt_stack[-1].append(value_25)
                value_26 = _Cell(1.0)
                _stmt_stack[-1].append(value_26)
                value_27 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_25, value_26)
                _stmt_stack[-1].append(value_27)
                value_28 = _Cell(value_27)
                _stmt_stack[-1].append(value_28)
                value_29 = unit_a4969f2b5aad.fn____npm_cache_packages_e149b34141797f1bdf_b293e8f0f5(state, value_8, value_10, value_12, value_14, value_16, value_18, value_23, value_28)
                _stmt_stack[-1].append(value_29)
                _roots.operands[0].append(value_29)
                return value_29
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_b984a409d9 = False
def fn____npm_cache_packages_e149b34141797f1bdf_b984a409d9(state, local_t2p_l1745_aac493346b_0, local_t2p_l1746_0f8e5d6a4a_1, local_t2p_l1747_13cc937230_2, local_t2p_l1748_bf64237973_3, local_t2p_l1749_56fde570e9_4, local_t2p_l1750_e488db930d_5):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_b984a409d9"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_b984a409d9, unit_a6ebd21cccb4, unit_c5fed1039dd5
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_b984a409d9:
        from pcc_npm_zod.units.v4.core.util_ddfb7f8cc2.functions import part_3 as unit_a6ebd21cccb4
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_b984a409d9 = True
    with state._heap.frame(state, (local_t2p_l1745_aac493346b_0, local_t2p_l1746_0f8e5d6a4a_1, local_t2p_l1747_13cc937230_2, local_t2p_l1748_bf64237973_3, local_t2p_l1749_56fde570e9_4, local_t2p_l1750_e488db930d_5,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_7 = local_t2p_l1745_aac493346b_0.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l1746_0f8e5d6a4a_1.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l1750_e488db930d_5.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = local_t2p_l1747_13cc937230_2.get()
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = local_t2p_l1748_bf64237973_3.get()
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = local_t2p_l1750_e488db930d_5.get()
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = _Cell(0.0)
                _stmt_stack[-1].append(value_19)
                value_20 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_18, value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell(value_20)
                _stmt_stack[-1].append(value_21)
                value_22 = local_t2p_l1750_e488db930d_5.get()
                _stmt_stack[-1].append(value_22)
                value_23 = _Cell(value_22)
                _stmt_stack[-1].append(value_23)
                value_24 = _Cell(1.0)
                _stmt_stack[-1].append(value_24)
                value_25 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_23, value_24)
                _stmt_stack[-1].append(value_25)
                value_26 = _Cell(value_25)
                _stmt_stack[-1].append(value_26)
                value_27 = unit_a6ebd21cccb4.fn____npm_cache_packages_e149b34141797f1bdf_857b062dc1(state, value_8, value_10, value_12, value_14, value_16, value_21, value_26)
                _stmt_stack[-1].append(value_27)
                _roots.operands[0].append(value_27)
                return value_27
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_6f8a3f4ce5 = False
def fn____npm_cache_packages_e149b34141797f1bdf_6f8a3f4ce5(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_6f8a3f4ce5"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_6f8a3f4ce5, unit_27fa1200fdb8
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_6f8a3f4ce5:
        from pcc_npm_zod.units.v4.core import util_ddfb7f8cc2 as unit_27fa1200fdb8
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_6f8a3f4ce5 = True
    with state._heap.lock:
        _leaf_result = None
        try:
            value_1 = state.global____npm_cache_packages_e149b34141797f1bdf_c2a4b062bd.get()
            _leaf_result = value_1
            return _leaf_result
        finally:
            state._heap.poll((state, _leaf_result))

_linked_fn____npm_cache_packages_e149b34141797f1bdf_d1d5b7bb9a = False
def fn____npm_cache_packages_e149b34141797f1bdf_d1d5b7bb9a(state, local_t2p_l2064_4787004fb5_0, local_t2p_l2065_f818bd569b_1, local_t2p_l2066_d5a66c5a64_2, local_t2p_l2067_d8eca857ac_3):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_d1d5b7bb9a"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_d1d5b7bb9a, unit_72f18560c671, unit_c5fed1039dd5
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_d1d5b7bb9a:
        from pcc_npm_zod.units.v4.core.util_ddfb7f8cc2.functions import part_e as unit_72f18560c671
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_d1d5b7bb9a = True
    with state._heap.frame(state, (local_t2p_l2064_4787004fb5_0, local_t2p_l2065_f818bd569b_1, local_t2p_l2066_d5a66c5a64_2, local_t2p_l2067_d8eca857ac_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l2065_f818bd569b_1.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l2067_d8eca857ac_3.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l2064_4787004fb5_0.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l2067_d8eca857ac_3.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(0.0)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_12, value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = unit_72f18560c671.fn____npm_cache_packages_e149b34141797f1bdf_bbc14ca752(state, value_6, value_8, value_10, value_15)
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_0c7bdcca25 = False
def fn____npm_cache_packages_e149b34141797f1bdf_0c7bdcca25(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_0c7bdcca25"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_0c7bdcca25, unit_72f18560c671, unit_8bbb157562b1
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_0c7bdcca25:
        from pcc_npm_zod.units.v4.core.util_ddfb7f8cc2.functions import part_e as unit_72f18560c671
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_0c7bdcca25 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = _Cell("___npm_cache_packages_e149b34141797f1bdf7181e56e30667a353ec3e85b0e7585c78692f24071ee73c11dc3b64aa3dba401bcb276dd83e5ec7b8a5179f47df2182316020c088fd484_package_v4_core_util_js:2436")
                _stmt_stack[-1].append(value_1)
                value_2 = _Cell("defineLazy")
                _stmt_stack[-1].append(value_2)
                value_3 = _Cell(3.0)
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell("function defineLazy(object, key, getter) {\n    let value = undefined;\n    Object.defineProperty(object, key, {\n        get() {\n            if (value === EVALUATING) {\n                // Circular reference detected, return undefined to break the cycle\n                return undefined;\n            }\n            if (value === undefined) {\n                value = EVALUATING;\n                value = getter();\n            }\n            return value;\n        },\n        set(v) {\n            Object.defineProperty(object, key, {\n                value: v,\n                // configurable: true,\n            });\n            // object[key] = v;\n        },\n        configurable: true,\n    });\n}")
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(True)
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(True)
                _stmt_stack[-1].append(value_6)
                def value_7():
                    def invoke(argument0, argument1, argument2, argument3):
                        return unit_72f18560c671.fn____npm_cache_packages_e149b34141797f1bdf_bdb01c982d(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                    def clone():
                        return value_7()
                    return _Function(unit_72f18560c671.fn____npm_cache_packages_e149b34141797f1bdf_bdb01c982d, invoke, clone, state._function_code(unit_72f18560c671.fn____npm_cache_packages_e149b34141797f1bdf_bdb01c982d), (state, ))
                value_8 = _roots.keep(value_7())
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_a11e3bfdc4(state, value_1, value_2, value_3, value_4, value_5, value_6, value_9)
                _stmt_stack[-1].append(value_10)
                _roots.operands[0].append(value_10)
                return value_10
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_e7eb2c45d6 = False
def fn____npm_cache_packages_e149b34141797f1bdf_e7eb2c45d6(state, local_t2p_l2112_efb6af0976_0, local_t2p_l2113_72e716c4eb_1, local_t2p_l2114_3c49b0c4ba_2, local_t2p_l2115_20f3613a15_3):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_e7eb2c45d6"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_e7eb2c45d6, unit_62b9d80a1bba, unit_c5fed1039dd5
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_e7eb2c45d6:
        from pcc_npm_zod.units.v4.core.util_ddfb7f8cc2.functions import part_4 as unit_62b9d80a1bba
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_e7eb2c45d6 = True
    with state._heap.frame(state, (local_t2p_l2112_efb6af0976_0, local_t2p_l2113_72e716c4eb_1, local_t2p_l2114_3c49b0c4ba_2, local_t2p_l2115_20f3613a15_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l2113_72e716c4eb_1.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l2115_20f3613a15_3.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l2112_efb6af0976_0.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l2115_20f3613a15_3.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(0.0)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_12, value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = unit_62b9d80a1bba.fn____npm_cache_packages_e149b34141797f1bdf_aefc636950(state, value_6, value_8, value_10, value_15)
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_2db01e9a38 = False
def fn____npm_cache_packages_e149b34141797f1bdf_2db01e9a38(state, local_t2p_l2120_0c71126b93_0, local_t2p_l2121_c76f1d3870_1, local_t2p_l2122_6c96736bc2_2, local_t2p_l2123_8a9aa65f75_3):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_2db01e9a38"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_2db01e9a38, unit_62b9d80a1bba, unit_c5fed1039dd5
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_2db01e9a38:
        from pcc_npm_zod.units.v4.core.util_ddfb7f8cc2.functions import part_4 as unit_62b9d80a1bba
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_2db01e9a38 = True
    with state._heap.frame(state, (local_t2p_l2120_0c71126b93_0, local_t2p_l2121_c76f1d3870_1, local_t2p_l2122_6c96736bc2_2, local_t2p_l2123_8a9aa65f75_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l2121_c76f1d3870_1.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l2123_8a9aa65f75_3.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l2120_0c71126b93_0.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l2123_8a9aa65f75_3.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(0.0)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_12, value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = unit_62b9d80a1bba.fn____npm_cache_packages_e149b34141797f1bdf_eec63efd72(state, value_6, value_8, value_10, value_15)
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_f7aee4158c = False
def fn____npm_cache_packages_e149b34141797f1bdf_f7aee4158c(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_f7aee4158c"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_f7aee4158c, unit_8bbb157562b1, unit_8fb20d2375d2
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_f7aee4158c:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_npm_zod.units.v4.core.util_ddfb7f8cc2.functions import part_1 as unit_8fb20d2375d2
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_f7aee4158c = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = _Cell("___npm_cache_packages_e149b34141797f1bdf7181e56e30667a353ec3e85b0e7585c78692f24071ee73c11dc3b64aa3dba401bcb276dd83e5ec7b8a5179f47df2182316020c088fd484_package_v4_core_util_js:17043")
                _stmt_stack[-1].append(value_1)
                value_2 = _Cell("safeExtend")
                _stmt_stack[-1].append(value_2)
                value_3 = _Cell(2.0)
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell("function safeExtend(schema, shape) {\n    if (!isPlainObject(shape)) {\n        throw new Error(\"Invalid input to safeExtend: expected a plain object\");\n    }\n    return clone(schema, mergeDefs(schema._zod.def, { shape: extended(schema, shape) }));\n}")
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(True)
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(True)
                _stmt_stack[-1].append(value_6)
                def value_7():
                    def invoke(argument0, argument1, argument2, argument3):
                        return unit_8fb20d2375d2.fn____npm_cache_packages_e149b34141797f1bdf_038d53a98e(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                    def clone():
                        return value_7()
                    return _Function(unit_8fb20d2375d2.fn____npm_cache_packages_e149b34141797f1bdf_038d53a98e, invoke, clone, state._function_code(unit_8fb20d2375d2.fn____npm_cache_packages_e149b34141797f1bdf_038d53a98e), (state, ))
                value_8 = _roots.keep(value_7())
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_a11e3bfdc4(state, value_1, value_2, value_3, value_4, value_5, value_6, value_9)
                _stmt_stack[-1].append(value_10)
                _roots.operands[0].append(value_10)
                return value_10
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_24d3eb2406 = False
def fn____npm_cache_packages_e149b34141797f1bdf_24d3eb2406(state, local_t2p_l2188_503b36c4b5_0, local_t2p_l2189_c95ce782d4_1, local_t2p_l2190_68946f6079_2, local_t2p_l2191_fdd3f9dae6_3):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_24d3eb2406"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_24d3eb2406, unit_178ba6e42234, unit_c5fed1039dd5
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_24d3eb2406:
        from pcc_npm_zod.units.v4.core.util_ddfb7f8cc2.functions import part_9 as unit_178ba6e42234
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_24d3eb2406 = True
    with state._heap.frame(state, (local_t2p_l2188_503b36c4b5_0, local_t2p_l2189_c95ce782d4_1, local_t2p_l2190_68946f6079_2, local_t2p_l2191_fdd3f9dae6_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l2189_c95ce782d4_1.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l2191_fdd3f9dae6_3.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l2188_503b36c4b5_0.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l2191_fdd3f9dae6_3.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(0.0)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_12, value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = local_t2p_l2191_fdd3f9dae6_3.get()
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(1.0)
                _stmt_stack[-1].append(value_18)
                value_19 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_17, value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = local_t2p_l2191_fdd3f9dae6_3.get()
                _stmt_stack[-1].append(value_21)
                value_22 = _Cell(value_21)
                _stmt_stack[-1].append(value_22)
                value_23 = _Cell(2.0)
                _stmt_stack[-1].append(value_23)
                value_24 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_22, value_23)
                _stmt_stack[-1].append(value_24)
                value_25 = _Cell(value_24)
                _stmt_stack[-1].append(value_25)
                value_26 = unit_178ba6e42234.fn____npm_cache_packages_e149b34141797f1bdf_3800b6ad9a(state, value_6, value_8, value_10, value_15, value_20, value_25)
                _stmt_stack[-1].append(value_26)
                _roots.operands[0].append(value_26)
                return value_26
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_21d87e4e56 = False
def fn____npm_cache_packages_e149b34141797f1bdf_21d87e4e56(state, local_t2p_l2204_b1cee2ea92_0, local_t2p_l2205_6b8e7f2aa9_1, local_t2p_l2206_50b2a06aa9_2, local_t2p_l2207_7e6b794f58_3):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_21d87e4e56"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_21d87e4e56, unit_b64f2ca93958, unit_c5fed1039dd5
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_21d87e4e56:
        from pcc_npm_zod.units.v4.core.util_ddfb7f8cc2.functions import part_a as unit_b64f2ca93958
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_21d87e4e56 = True
    with state._heap.frame(state, (local_t2p_l2204_b1cee2ea92_0, local_t2p_l2205_6b8e7f2aa9_1, local_t2p_l2206_50b2a06aa9_2, local_t2p_l2207_7e6b794f58_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l2205_6b8e7f2aa9_1.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l2207_7e6b794f58_3.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l2204_b1cee2ea92_0.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l2207_7e6b794f58_3.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(0.0)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_12, value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = unit_b64f2ca93958.fn____npm_cache_packages_e149b34141797f1bdf_882bbb08cb(state, value_6, value_8, value_10, value_15)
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_ddb9be6589 = False
def fn____npm_cache_packages_e149b34141797f1bdf_ddb9be6589(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_ddb9be6589"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_ddb9be6589, unit_27fa1200fdb8
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_ddb9be6589:
        from pcc_npm_zod.units.v4.core import util_ddfb7f8cc2 as unit_27fa1200fdb8
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_ddb9be6589 = True
    with state._heap.lock:
        _leaf_result = None
        try:
            value_1 = state.global____npm_cache_packages_e149b34141797f1bdf_0e9ae3bef3.get()
            _leaf_result = value_1
            return _leaf_result
        finally:
            state._heap.poll((state, _leaf_result))

_linked_fn____npm_cache_packages_e149b34141797f1bdf_9e839f35a9 = False
def fn____npm_cache_packages_e149b34141797f1bdf_9e839f35a9(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_9e839f35a9"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_9e839f35a9, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_9e839f35a9:
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_9e839f35a9 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = _Cell("Cached")
                _stmt_stack[-1].append(value_1)
                value_2 = _Cell(True)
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_a45aba79ff = False
def fn____npm_cache_packages_e149b34141797f1bdf_a45aba79ff(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_a45aba79ff"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_a45aba79ff, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_a45aba79ff:
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_a45aba79ff = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = _Cell("BIGINT_FORMAT_RANGES")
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_e92a68affb = False
def fn____npm_cache_packages_e149b34141797f1bdf_e92a68affb(state) -> None:
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_e92a68affb"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_e92a68affb, unit_8fb20d2375d2
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_e92a68affb:
        from pcc_npm_zod.units.v4.core.util_ddfb7f8cc2.functions import part_1 as unit_8fb20d2375d2
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_e92a68affb = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = unit_8fb20d2375d2.fn____npm_cache_packages_e149b34141797f1bdf_f9cb2a80d9(state)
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
