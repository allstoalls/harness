# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_npm_zod._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_npm_zod import _values as _storage
_linked_fn____npm_cache_packages_e149b34141797f1bdf_da4ae9067b = False
def fn____npm_cache_packages_e149b34141797f1bdf_da4ae9067b(state, local_t2p_l845_203952d32f_0, local_t2p_l846_4f06959680_1, local_t2p_l847_6e7a22aa7c_2, local_t2p_l848_a567c30fd7_3, local_t2p_l849_f06c4e3c00_4):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_da4ae9067b"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_da4ae9067b, unit_7b3fe7ddb961, unit_978244ecfe9e, unit_a3f5c78ce292, unit_ac73ed8aef22, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f3e69b8f1871
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_da4ae9067b:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_da4ae9067b = True
    with state._heap.frame(state, (local_t2p_l845_203952d32f_0, local_t2p_l846_4f06959680_1, local_t2p_l847_6e7a22aa7c_2, local_t2p_l848_a567c30fd7_3, local_t2p_l849_f06c4e3c00_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_6 = local_t2p_l848_a567c30fd7_3.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell("issues")
                _stmt_stack[-1].append(value_8)
                value_9 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_7, value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell("length")
                _stmt_stack[-1].append(value_11)
                value_12 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_10, value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_13)
                if value_14:
                    _stmt_stack.append([])
                    try:
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                value_15 = local_t2p_l849_f06c4e3c00_4.get()
                                _stmt_stack[-1].append(value_15)
                                value_16 = _Cell(value_15)
                                _stmt_stack[-1].append(value_16)
                                value_17 = _Cell("issues")
                                _stmt_stack[-1].append(value_17)
                                value_18 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_16, value_17)
                                _stmt_stack[-1].append(value_18)
                                local_t2p_l850_0b696ecda2_18 = value_18
                                _roots.scopes[-1].append(local_t2p_l850_0b696ecda2_18)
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
                                value_20 = local_t2p_l850_0b696ecda2_18
                                value_21 = _Cell(value_20)
                                _stmt_stack[-1].append(value_21)
                                value_22 = "push"
                                value_23 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_22,))
                                _stmt_stack[-1].append(value_23)
                                value_24 = _Cell(value_23)
                                _stmt_stack[-1].append(value_24)
                                value_25 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_21, value_24)
                                _stmt_stack[-1].append(value_25)
                                local_t2p_l851_e0ba5d4a20_25 = value_25
                                _roots.scopes[-1].append(local_t2p_l851_e0ba5d4a20_25)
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
                                value_27 = local_t2p_l850_0b696ecda2_18
                                value_28 = _Cell(value_27)
                                _stmt_stack[-1].append(value_28)
                                value_29 = local_t2p_l851_e0ba5d4a20_25
                                value_30 = _Cell(value_29)
                                _stmt_stack[-1].append(value_30)
                                value_31 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_28, value_30)
                                _stmt_stack[-1].append(value_31)
                                local_t2p_l852_424eb2d74c_31 = value_31
                                _roots.scopes[-1].append(local_t2p_l852_424eb2d74c_31)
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
                            value_33 = local_t2p_l852_424eb2d74c_31
                            value_34 = _Cell(value_33)
                            _stmt_stack[-1].append(value_34)
                            value_35 = local_t2p_l850_0b696ecda2_18
                            value_36 = _Cell(value_35)
                            _stmt_stack[-1].append(value_36)
                            value_37 = local_t2p_l851_e0ba5d4a20_25
                            value_38 = _Cell(value_37)
                            _stmt_stack[-1].append(value_38)
                            with _roots.heap.scope_context:
                                try:
                                    value_39 = _Vector([], 0)
                                    local_t2p_l853_a16b08583d_39 = _roots.bind(_Cell(value_39))
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_41 = _roots.keep(local_t2p_l853_a16b08583d_39)
                                    value_42 = _Cell(value_41)
                                    _stmt_stack[-1].append(value_42)
                                    value_43 = local_t2p_l848_a567c30fd7_3.get()
                                    _stmt_stack[-1].append(value_43)
                                    value_44 = _Cell(value_43)
                                    _stmt_stack[-1].append(value_44)
                                    value_45 = _Cell("issues")
                                    _stmt_stack[-1].append(value_45)
                                    value_46 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_44, value_45)
                                    _stmt_stack[-1].append(value_46)
                                    value_47 = _Cell(value_46)
                                    _stmt_stack[-1].append(value_47)
                                    value_48 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsSpreadInto_288579____b1ff4e4db0(state, value_42, value_47)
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
                                value_49 = _roots.keep(local_t2p_l853_a16b08583d_39)
                                value_50 = value_49
                            value_51 = _Cell(value_50)
                            _stmt_stack[-1].append(value_51)
                            value_52 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_34, value_36, value_38, value_51)
                            _stmt_stack[-1].append(value_52)
                            value_53 = value_52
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
                        value_54 = local_t2p_l849_f06c4e3c00_4.get()
                        _stmt_stack[-1].append(value_54)
                        value_55 = _Cell(value_54)
                        _stmt_stack[-1].append(value_55)
                        value_56 = _Cell("value")
                        _stmt_stack[-1].append(value_56)
                        value_57 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_55, value_56)
                        _stmt_stack[-1].append(value_57)
                        local_t2p_l854_15d1a88b43_57 = value_57
                        _roots.scopes[-1].append(local_t2p_l854_15d1a88b43_57)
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
                        value_59 = local_t2p_l854_15d1a88b43_57
                        value_60 = _Cell(value_59)
                        _stmt_stack[-1].append(value_60)
                        value_61 = "add"
                        value_62 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_61,))
                        _stmt_stack[-1].append(value_62)
                        value_63 = _Cell(value_62)
                        _stmt_stack[-1].append(value_63)
                        value_64 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_60, value_63)
                        _stmt_stack[-1].append(value_64)
                        local_t2p_l855_9448e4b991_64 = value_64
                        _roots.scopes[-1].append(local_t2p_l855_9448e4b991_64)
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
                        value_66 = local_t2p_l854_15d1a88b43_57
                        value_67 = _Cell(value_66)
                        _stmt_stack[-1].append(value_67)
                        value_68 = local_t2p_l855_9448e4b991_64
                        value_69 = _Cell(value_68)
                        _stmt_stack[-1].append(value_69)
                        value_70 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_67, value_69)
                        _stmt_stack[-1].append(value_70)
                        local_t2p_l856_5b0935ece8_70 = value_70
                        _roots.scopes[-1].append(local_t2p_l856_5b0935ece8_70)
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
                    value_72 = local_t2p_l856_5b0935ece8_70
                    value_73 = _Cell(value_72)
                    _stmt_stack[-1].append(value_73)
                    value_74 = local_t2p_l854_15d1a88b43_57
                    value_75 = _Cell(value_74)
                    _stmt_stack[-1].append(value_75)
                    value_76 = local_t2p_l855_9448e4b991_64
                    value_77 = _Cell(value_76)
                    _stmt_stack[-1].append(value_77)
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_78 = local_t2p_l848_a567c30fd7_3.get()
                            _stmt_stack[-1].append(value_78)
                            value_79 = _Cell(value_78)
                            _stmt_stack[-1].append(value_79)
                            value_80 = _Cell("value")
                            _stmt_stack[-1].append(value_80)
                            value_81 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_79, value_80)
                            _stmt_stack[-1].append(value_81)
                            value_82 = _Cell(value_81)
                            _stmt_stack[-1].append(value_82)
                            value_83 = _roots.keep(_Vector([value_82], 1))
                            local_t2p_l857_d26d744a14_83 = _roots.bind(_Cell(value_83))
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
                        value_85 = _roots.keep(local_t2p_l857_d26d744a14_83)
                        value_86 = value_85
                    value_87 = _Cell(value_86)
                    _stmt_stack[-1].append(value_87)
                    value_88 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_73, value_75, value_77, value_87)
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
            try:
                value_90 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _roots.operands[0].append(value_90)
                return value_90
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_a9b07aca18 = False
def fn____npm_cache_packages_e149b34141797f1bdf_a9b07aca18(state) -> None:
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_a9b07aca18"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_a9b07aca18, unit_5f1acd6a945c, unit_cf4162918c00, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_a9b07aca18:
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from pcc_npm_zod.units.v4.core import schemas_204971f2e2 as unit_cf4162918c00
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_a9b07aca18 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = state.global____npm_cache_packages_e149b34141797f1bdf_b1e0bcd850.get()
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
                value_4 = state.global____npm_cache_packages_e149b34141797f1bdf_b1e0bcd850.get()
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
                value_7 = state.global____npm_cache_packages_e149b34141797f1bdf_b1e0bcd850.get()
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_237dba6535 = False
def fn____npm_cache_packages_e149b34141797f1bdf_237dba6535(state, local_t2p_l1858_9f52d502c9_0) -> None:
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_237dba6535"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_237dba6535, unit_3d8dc11f01f2, unit_a28d0c353178, unit_cf4162918c00, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_237dba6535:
        from pcc_npm_zod.units.v4.core.schemas_204971f2e2.functions import part_5 as unit_3d8dc11f01f2
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_npm_zod.units.v4.core import schemas_204971f2e2 as unit_cf4162918c00
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_237dba6535 = True
    with state._heap.frame(state, (local_t2p_l1858_9f52d502c9_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_2 = local_t2p_l1858_9f52d502c9_0.get()
                _stmt_stack[-1].append(value_2)
                value_3 = _Cell(value_2)
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell("@t2:async:5651:5667:head")
                _stmt_stack[-1].append(value_4)
                value_5 = state.global____npm_cache_packages_e149b34141797f1bdf_f6423941fa.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell("toStandardResult")
                _stmt_stack[-1].append(value_7)
                value_8 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_6, value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncTemp_7517____62f75387a0(state, value_3, value_4, value_9)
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
                value_11 = local_t2p_l1858_9f52d502c9_0.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                def value_13():
                    def invoke(argument0):
                        return unit_3d8dc11f01f2.fn____npm_cache_packages_e149b34141797f1bdf_87edf9c4eb(state, _Cell(argument0))
                    def clone():
                        return value_13()
                    return _Function(unit_3d8dc11f01f2.fn____npm_cache_packages_e149b34141797f1bdf_87edf9c4eb, invoke, clone, state._function_code(unit_3d8dc11f01f2.fn____npm_cache_packages_e149b34141797f1bdf_87edf9c4eb), (state, ))
                value_14 = _roots.keep(value_13())
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_12, value_15)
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_22436b8a0a = False
def fn____npm_cache_packages_e149b34141797f1bdf_22436b8a0a(state, local_t2p_l2032_92ed1c5f80_0, local_t2p_l2033_b77441ff6e_1, local_t2p_l2034_c298b8b38f_2, local_t2p_l2035_adac0e9c46_3):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_22436b8a0a"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_22436b8a0a, unit_31a6101285ef, unit_c5fed1039dd5
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_22436b8a0a:
        from pcc_npm_zod.units.v4.core.schemas_204971f2e2.functions import part_e as unit_31a6101285ef
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_22436b8a0a = True
    with state._heap.frame(state, (local_t2p_l2032_92ed1c5f80_0, local_t2p_l2033_b77441ff6e_1, local_t2p_l2034_c298b8b38f_2, local_t2p_l2035_adac0e9c46_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l2033_b77441ff6e_1.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l2035_adac0e9c46_3.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l2032_92ed1c5f80_0.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l2035_adac0e9c46_3.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(0.0)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_12, value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = local_t2p_l2035_adac0e9c46_3.get()
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(1.0)
                _stmt_stack[-1].append(value_18)
                value_19 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_17, value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = unit_31a6101285ef.fn____npm_cache_packages_e149b34141797f1bdf_ab6ae5437a(state, value_6, value_8, value_10, value_15, value_20)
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_71fab9f2a6 = False
def fn____npm_cache_packages_e149b34141797f1bdf_71fab9f2a6(state, local_t2p_l2040_d7a048bb7f_0, local_t2p_l2041_07167ea18e_1, local_t2p_l2042_9a17d679af_2, local_t2p_l2043_6d6c4dfcc7_3, local_t2p_l2044_452e0118f2_4, local_t2p_l2045_ad1b40c91f_5):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_71fab9f2a6"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_71fab9f2a6, unit_15117e683c2d, unit_2128f912f635, unit_232313f05355, unit_3d0c4d3b503e, unit_6b0841f9b1e1, unit_7b3fe7ddb961, unit_8bbb157562b1, unit_978244ecfe9e, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac73ed8aef22, unit_cf4162918c00, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f3e69b8f1871, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_71fab9f2a6:
        from pcc_npm_zod.units.v4.core.schemas_204971f2e2.functions import part_0 as unit_15117e683c2d
        from pcc_npm_zod.units.v4.core.schemas_204971f2e2.functions import part_c as unit_2128f912f635
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_npm_zod.units.v4.core.schemas_204971f2e2.functions import part_1 as unit_6b0841f9b1e1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_npm_zod.units.v4.core import schemas_204971f2e2 as unit_cf4162918c00
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_71fab9f2a6 = True
    with state._heap.frame(state, (local_t2p_l2040_d7a048bb7f_0, local_t2p_l2041_07167ea18e_1, local_t2p_l2042_9a17d679af_2, local_t2p_l2043_6d6c4dfcc7_3, local_t2p_l2044_452e0118f2_4, local_t2p_l2045_ad1b40c91f_5,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            with _roots.heap.statement_context:
                value_7 = None
                try:
                    try:
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                value_9 = _Cell("trimmed")
                                _stmt_stack[-1].append(value_9)
                                value_10 = _Cell(False)
                                _stmt_stack[-1].append(value_10)
                                value_11 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_9, value_10)
                                _stmt_stack[-1].append(value_11)
                                local_t2p_l2046_ee3d8f2565_11 = _roots.bind(_Cell(value_11))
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
                                value_13 = _Cell("url")
                                _stmt_stack[-1].append(value_13)
                                value_14 = _Cell(False)
                                _stmt_stack[-1].append(value_14)
                                value_15 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_13, value_14)
                                _stmt_stack[-1].append(value_15)
                                local_t2p_l2047_e24c85f04c_15 = _roots.bind(_Cell(value_15))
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
                                value_17 = local_t2p_l2046_ee3d8f2565_11.get()
                                _stmt_stack[-1].append(value_17)
                                value_18 = _Cell(value_17)
                                _stmt_stack[-1].append(value_18)
                                with _roots.heap.scope_context:
                                    _stmt_stack.append([])
                                    try:
                                        value_19 = local_t2p_l2045_ad1b40c91f_5.get()
                                        _stmt_stack[-1].append(value_19)
                                        value_20 = _Cell(value_19)
                                        _stmt_stack[-1].append(value_20)
                                        value_21 = _Cell("value")
                                        _stmt_stack[-1].append(value_21)
                                        value_22 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_20, value_21)
                                        _stmt_stack[-1].append(value_22)
                                        local_t2p_l2048_d7dbde51e2_22 = value_22
                                        _roots.scopes[-1].append(local_t2p_l2048_d7dbde51e2_22)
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
                                        value_24 = local_t2p_l2048_d7dbde51e2_22
                                        value_25 = _Cell(value_24)
                                        _stmt_stack[-1].append(value_25)
                                        value_26 = "trim"
                                        value_27 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_26,))
                                        _stmt_stack[-1].append(value_27)
                                        value_28 = _Cell(value_27)
                                        _stmt_stack[-1].append(value_28)
                                        value_29 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_25, value_28)
                                        _stmt_stack[-1].append(value_29)
                                        local_t2p_l2049_64bdd6372b_29 = value_29
                                        _roots.scopes[-1].append(local_t2p_l2049_64bdd6372b_29)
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
                                        value_31 = local_t2p_l2048_d7dbde51e2_22
                                        value_32 = _Cell(value_31)
                                        _stmt_stack[-1].append(value_32)
                                        value_33 = local_t2p_l2049_64bdd6372b_29
                                        value_34 = _Cell(value_33)
                                        _stmt_stack[-1].append(value_34)
                                        value_35 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_32, value_34)
                                        _stmt_stack[-1].append(value_35)
                                        local_t2p_l2050_4153e5699b_35 = value_35
                                        _roots.scopes[-1].append(local_t2p_l2050_4153e5699b_35)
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
                                    value_37 = local_t2p_l2050_4153e5699b_35
                                    value_38 = _Cell(value_37)
                                    _stmt_stack[-1].append(value_38)
                                    value_39 = local_t2p_l2048_d7dbde51e2_22
                                    value_40 = _Cell(value_39)
                                    _stmt_stack[-1].append(value_40)
                                    value_41 = local_t2p_l2049_64bdd6372b_29
                                    value_42 = _Cell(value_41)
                                    _stmt_stack[-1].append(value_42)
                                    with _roots.heap.scope_context:
                                        try:
                                            value_43 = _Vector([], 0)
                                            local_t2p_l2051_e7ca4a2013_43 = _roots.bind(_Cell(value_43))
                                        finally:
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        value_45 = _roots.keep(local_t2p_l2051_e7ca4a2013_43)
                                        value_46 = value_45
                                    value_47 = _Cell(value_46)
                                    _stmt_stack[-1].append(value_47)
                                    value_48 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_38, value_40, value_42, value_47)
                                    _stmt_stack[-1].append(value_48)
                                    value_49 = value_48
                                value_50 = _Cell(value_49)
                                _stmt_stack[-1].append(value_50)
                                value_51 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_18, value_50)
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
                                value_52 = local_t2p_l2047_e24c85f04c_15.get()
                                _stmt_stack[-1].append(value_52)
                                value_53 = _Cell(value_52)
                                _stmt_stack[-1].append(value_53)
                                value_54 = _Cell("___npm_cache_packages_e149b34141797f1bdf7181e56e30667a353ec3e85b0e7585c78692f24071ee73c11dc3b64aa3dba401bcb276dd83e5ec7b8a5179f47df2182316020c088fd484_package_v4_core_schemas_js:8705")
                                _stmt_stack[-1].append(value_54)
                                value_55 = _Cell("validateURL")
                                _stmt_stack[-1].append(value_55)
                                value_56 = _Cell(2.0)
                                _stmt_stack[-1].append(value_56)
                                value_57 = _Cell("function validateURL(trimmed, def) {\n    if (!(\"normalize\" in def) && !(\"hostname\" in def) && !(\"protocol\" in def)) {\n        return canParseURL(trimmed) || URL_UNPARSEABLE;\n    }\n    return parseURLObject(trimmed, def);\n}")
                                _stmt_stack[-1].append(value_57)
                                value_58 = _Cell(True)
                                _stmt_stack[-1].append(value_58)
                                value_59 = _Cell(True)
                                _stmt_stack[-1].append(value_59)
                                def value_60():
                                    def invoke(argument0, argument1, argument2, argument3):
                                        return unit_2128f912f635.fn____npm_cache_packages_e149b34141797f1bdf_71a0259406(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                                    def clone():
                                        return value_60()
                                    return _Function(unit_2128f912f635.fn____npm_cache_packages_e149b34141797f1bdf_71a0259406, invoke, clone, state._function_code(unit_2128f912f635.fn____npm_cache_packages_e149b34141797f1bdf_71a0259406), (state, ))
                                value_61 = _roots.keep(value_60())
                                value_62 = _Cell(value_61)
                                _stmt_stack[-1].append(value_62)
                                value_63 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_a11e3bfdc4(state, value_54, value_55, value_56, value_57, value_58, value_59, value_62)
                                _stmt_stack[-1].append(value_63)
                                value_64 = _Cell(value_63)
                                _stmt_stack[-1].append(value_64)
                                value_65 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                _stmt_stack[-1].append(value_65)
                                value_66 = _Cell(value_65)
                                _stmt_stack[-1].append(value_66)
                                with _roots.heap.scope_context:
                                    _stmt_stack.append([])
                                    try:
                                        value_67 = local_t2p_l2046_ee3d8f2565_11.get()
                                        _stmt_stack[-1].append(value_67)
                                        value_68 = _Cell(value_67)
                                        _stmt_stack[-1].append(value_68)
                                        value_69 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_68)
                                        _stmt_stack[-1].append(value_69)
                                        value_70 = _Cell(value_69)
                                        _stmt_stack[-1].append(value_70)
                                        value_71 = local_t2p_l2041_07167ea18e_1.get()
                                        _stmt_stack[-1].append(value_71)
                                        value_72 = _Cell(value_71)
                                        _stmt_stack[-1].append(value_72)
                                        value_73 = _roots.keep(_Vector([value_70, value_72], 2))
                                        local_t2p_l2052_3fc2f58468_73 = _roots.bind(_Cell(value_73))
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
                                    value_75 = _roots.keep(local_t2p_l2052_3fc2f58468_73)
                                    value_76 = value_75
                                value_77 = _Cell(value_76)
                                _stmt_stack[-1].append(value_77)
                                value_78 = _Cell("validateURL")
                                _stmt_stack[-1].append(value_78)
                                value_79 = _Cell(True)
                                _stmt_stack[-1].append(value_79)
                                value_80 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_64, value_66, value_77, value_78, value_79)
                                _stmt_stack[-1].append(value_80)
                                value_81 = _Cell(value_80)
                                _stmt_stack[-1].append(value_81)
                                value_82 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_53, value_81)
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
                                value_83 = local_t2p_l2047_e24c85f04c_15.get()
                                _stmt_stack[-1].append(value_83)
                                value_84 = _Cell(value_83)
                                _stmt_stack[-1].append(value_84)
                                value_85 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_84)
                                _stmt_stack[-1].append(value_85)
                                value_86 = _Cell(value_85)
                                _stmt_stack[-1].append(value_86)
                                value_87 = state.global____npm_cache_packages_e149b34141797f1bdf_642e6e5b20.get()
                                _stmt_stack[-1].append(value_87)
                                value_88 = _Cell(value_87)
                                _stmt_stack[-1].append(value_88)
                                value_89 = _Cell("URL_BAD_FORMAT")
                                _stmt_stack[-1].append(value_89)
                                value_90 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_88, value_89)
                                _stmt_stack[-1].append(value_90)
                                value_91 = _Cell(value_90)
                                _stmt_stack[-1].append(value_91)
                                value_92 = unit_232313f05355.fn_t2p_rt_core_ts_jsStrictEqual_117061____1e7d8e9286(state, value_86, value_91)
                                value_93 = value_92
                                value_94 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_93,))
                                _stmt_stack[-1].append(value_94)
                                value_95 = _Cell(value_94)
                                _stmt_stack[-1].append(value_95)
                                value_96 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_95)
                                if value_96:
                                    with _roots.heap.statement_context:
                                        def value_97():
                                            with _roots.heap.scope_context:
                                                _stmt_stack.append([])
                                                try:
                                                    value_98 = local_t2p_l2045_ad1b40c91f_5.get()
                                                    _stmt_stack[-1].append(value_98)
                                                    value_99 = _Cell(value_98)
                                                    _stmt_stack[-1].append(value_99)
                                                    value_100 = _Cell("issues")
                                                    _stmt_stack[-1].append(value_100)
                                                    value_101 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_99, value_100)
                                                    _stmt_stack[-1].append(value_101)
                                                    local_t2p_l2053_417bc2a860_101 = value_101
                                                    _roots.scopes[-1].append(local_t2p_l2053_417bc2a860_101)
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
                                                    value_103 = local_t2p_l2053_417bc2a860_101
                                                    value_104 = _Cell(value_103)
                                                    _stmt_stack[-1].append(value_104)
                                                    value_105 = "push"
                                                    value_106 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_105,))
                                                    _stmt_stack[-1].append(value_106)
                                                    value_107 = _Cell(value_106)
                                                    _stmt_stack[-1].append(value_107)
                                                    value_108 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_104, value_107)
                                                    _stmt_stack[-1].append(value_108)
                                                    local_t2p_l2054_6957ba8b43_108 = value_108
                                                    _roots.scopes[-1].append(local_t2p_l2054_6957ba8b43_108)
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
                                                    value_110 = local_t2p_l2053_417bc2a860_101
                                                    value_111 = _Cell(value_110)
                                                    _stmt_stack[-1].append(value_111)
                                                    value_112 = local_t2p_l2054_6957ba8b43_108
                                                    value_113 = _Cell(value_112)
                                                    _stmt_stack[-1].append(value_113)
                                                    value_114 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_111, value_113)
                                                    _stmt_stack[-1].append(value_114)
                                                    local_t2p_l2055_903339b70d_114 = value_114
                                                    _roots.scopes[-1].append(local_t2p_l2055_903339b70d_114)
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
                                                value_116 = local_t2p_l2055_903339b70d_114
                                                value_117 = _Cell(value_116)
                                                _stmt_stack[-1].append(value_117)
                                                value_118 = local_t2p_l2053_417bc2a860_101
                                                value_119 = _Cell(value_118)
                                                _stmt_stack[-1].append(value_119)
                                                value_120 = local_t2p_l2054_6957ba8b43_108
                                                value_121 = _Cell(value_120)
                                                _stmt_stack[-1].append(value_121)
                                                with _roots.heap.scope_context:
                                                    with _roots.heap.statement_context:
                                                        with _roots.heap.scope_context:
                                                            with _roots.heap.statement_context:
                                                                value_122 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsObjectNew_20922____a57459e7b5(state)
                                                                _stmt_stack[-1].append(value_122)
                                                                local_t2p_l2056_5152425bb9_122 = value_122
                                                                _roots.scopes[-1].append(local_t2p_l2056_5152425bb9_122)
                                                            with _roots.heap.statement_context:
                                                                value_124 = local_t2p_l2056_5152425bb9_122
                                                                value_125 = _Cell(value_124)
                                                                _stmt_stack[-1].append(value_125)
                                                                value_126 = _Cell("code")
                                                                _stmt_stack[-1].append(value_126)
                                                                value_127 = "invalid_format"
                                                                value_128 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_127,))
                                                                _stmt_stack[-1].append(value_128)
                                                                value_129 = _Cell(value_128)
                                                                _stmt_stack[-1].append(value_129)
                                                                value_130 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_125, value_126, value_129)
                                                            with _roots.heap.statement_context:
                                                                value_131 = local_t2p_l2056_5152425bb9_122
                                                                value_132 = _Cell(value_131)
                                                                _stmt_stack[-1].append(value_132)
                                                                value_133 = _Cell("format")
                                                                _stmt_stack[-1].append(value_133)
                                                                value_134 = "url"
                                                                value_135 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_134,))
                                                                _stmt_stack[-1].append(value_135)
                                                                value_136 = _Cell(value_135)
                                                                _stmt_stack[-1].append(value_136)
                                                                value_137 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_132, value_133, value_136)
                                                            with _roots.heap.statement_context:
                                                                value_138 = local_t2p_l2056_5152425bb9_122
                                                                value_139 = _Cell(value_138)
                                                                _stmt_stack[-1].append(value_139)
                                                                value_140 = _Cell("note")
                                                                _stmt_stack[-1].append(value_140)
                                                                value_141 = "Invalid URL format"
                                                                value_142 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_141,))
                                                                _stmt_stack[-1].append(value_142)
                                                                value_143 = _Cell(value_142)
                                                                _stmt_stack[-1].append(value_143)
                                                                value_144 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_139, value_140, value_143)
                                                            with _roots.heap.statement_context:
                                                                value_145 = local_t2p_l2056_5152425bb9_122
                                                                value_146 = _Cell(value_145)
                                                                _stmt_stack[-1].append(value_146)
                                                                value_147 = _Cell("input")
                                                                _stmt_stack[-1].append(value_147)
                                                                value_148 = local_t2p_l2045_ad1b40c91f_5.get()
                                                                _stmt_stack[-1].append(value_148)
                                                                value_149 = _Cell(value_148)
                                                                _stmt_stack[-1].append(value_149)
                                                                value_150 = _Cell("value")
                                                                _stmt_stack[-1].append(value_150)
                                                                value_151 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_149, value_150)
                                                                _stmt_stack[-1].append(value_151)
                                                                value_152 = _Cell(value_151)
                                                                _stmt_stack[-1].append(value_152)
                                                                value_153 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_146, value_147, value_152)
                                                            with _roots.heap.statement_context:
                                                                value_154 = local_t2p_l2056_5152425bb9_122
                                                                value_155 = _Cell(value_154)
                                                                _stmt_stack[-1].append(value_155)
                                                                value_156 = _Cell("inst")
                                                                _stmt_stack[-1].append(value_156)
                                                                value_157 = local_t2p_l2040_d7a048bb7f_0.get()
                                                                _stmt_stack[-1].append(value_157)
                                                                value_158 = _Cell(value_157)
                                                                _stmt_stack[-1].append(value_158)
                                                                value_159 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_155, value_156, value_158)
                                                            with _roots.heap.statement_context:
                                                                value_160 = local_t2p_l2056_5152425bb9_122
                                                                value_161 = _Cell(value_160)
                                                                _stmt_stack[-1].append(value_161)
                                                                value_162 = _Cell("continue")
                                                                _stmt_stack[-1].append(value_162)
                                                                value_163 = local_t2p_l2041_07167ea18e_1.get()
                                                                _stmt_stack[-1].append(value_163)
                                                                value_164 = _Cell(value_163)
                                                                _stmt_stack[-1].append(value_164)
                                                                value_165 = _Cell("abort")
                                                                _stmt_stack[-1].append(value_165)
                                                                value_166 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_164, value_165)
                                                                _stmt_stack[-1].append(value_166)
                                                                value_167 = _Cell(value_166)
                                                                _stmt_stack[-1].append(value_167)
                                                                value_168 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_167)
                                                                value_169 = not (value_168)
                                                                value_170 = value_169
                                                                value_171 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_170,))
                                                                _stmt_stack[-1].append(value_171)
                                                                value_172 = _Cell(value_171)
                                                                _stmt_stack[-1].append(value_172)
                                                                value_173 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_161, value_162, value_172)
                                                            value_174 = local_t2p_l2056_5152425bb9_122
                                                            value_175 = value_174
                                                        value_176 = _Cell(value_175)
                                                        _stmt_stack[-1].append(value_176)
                                                        value_177 = _roots.keep(_Vector([value_176], 1))
                                                        local_t2p_l2057_144e9cf091_177 = _roots.bind(_Cell(value_177))
                                                    value_179 = _roots.keep(local_t2p_l2057_144e9cf091_177)
                                                    value_180 = value_179
                                                value_181 = _Cell(value_180)
                                                _stmt_stack[-1].append(value_181)
                                                value_182 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_117, value_119, value_121, value_181)
                                                _stmt_stack[-1].append(value_182)
                                                value_183 = value_182
                                            return value_183
                                        value_184 = _roots.keep(value_97())
                                    _stmt_stack.append([])
                                    try:
                                        value_185 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                        _stmt_stack[-1].append(value_185)
                                        raise _Return(value_185)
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
                            with _roots.heap.statement_context:
                                value_186 = local_t2p_l2047_e24c85f04c_15.get()
                                _stmt_stack[-1].append(value_186)
                                value_187 = _Cell(value_186)
                                _stmt_stack[-1].append(value_187)
                                value_188 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_187)
                                _stmt_stack[-1].append(value_188)
                                value_189 = _Cell(value_188)
                                _stmt_stack[-1].append(value_189)
                                value_190 = state.global____npm_cache_packages_e149b34141797f1bdf_bfe07b4d66.get()
                                _stmt_stack[-1].append(value_190)
                                value_191 = _Cell(value_190)
                                _stmt_stack[-1].append(value_191)
                                value_192 = _Cell("URL_UNPARSEABLE")
                                _stmt_stack[-1].append(value_192)
                                value_193 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_191, value_192)
                                _stmt_stack[-1].append(value_193)
                                value_194 = _Cell(value_193)
                                _stmt_stack[-1].append(value_194)
                                value_195 = unit_232313f05355.fn_t2p_rt_core_ts_jsStrictEqual_117061____1e7d8e9286(state, value_189, value_194)
                                value_196 = value_195
                                value_197 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_196,))
                                _stmt_stack[-1].append(value_197)
                                value_198 = _Cell(value_197)
                                _stmt_stack[-1].append(value_198)
                                value_199 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_198)
                                if value_199:
                                    with _roots.heap.statement_context:
                                        def value_200():
                                            with _roots.heap.scope_context:
                                                _stmt_stack.append([])
                                                try:
                                                    value_201 = local_t2p_l2045_ad1b40c91f_5.get()
                                                    _stmt_stack[-1].append(value_201)
                                                    value_202 = _Cell(value_201)
                                                    _stmt_stack[-1].append(value_202)
                                                    value_203 = _Cell("issues")
                                                    _stmt_stack[-1].append(value_203)
                                                    value_204 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_202, value_203)
                                                    _stmt_stack[-1].append(value_204)
                                                    local_t2p_l2058_19d22b17ee_204 = value_204
                                                    _roots.scopes[-1].append(local_t2p_l2058_19d22b17ee_204)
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
                                                    value_206 = local_t2p_l2058_19d22b17ee_204
                                                    value_207 = _Cell(value_206)
                                                    _stmt_stack[-1].append(value_207)
                                                    value_208 = "push"
                                                    value_209 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_208,))
                                                    _stmt_stack[-1].append(value_209)
                                                    value_210 = _Cell(value_209)
                                                    _stmt_stack[-1].append(value_210)
                                                    value_211 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_207, value_210)
                                                    _stmt_stack[-1].append(value_211)
                                                    local_t2p_l2059_8a28fed5bd_211 = value_211
                                                    _roots.scopes[-1].append(local_t2p_l2059_8a28fed5bd_211)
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
                                                    value_213 = local_t2p_l2058_19d22b17ee_204
                                                    value_214 = _Cell(value_213)
                                                    _stmt_stack[-1].append(value_214)
                                                    value_215 = local_t2p_l2059_8a28fed5bd_211
                                                    value_216 = _Cell(value_215)
                                                    _stmt_stack[-1].append(value_216)
                                                    value_217 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_214, value_216)
                                                    _stmt_stack[-1].append(value_217)
                                                    local_t2p_l2060_27627d0809_217 = value_217
                                                    _roots.scopes[-1].append(local_t2p_l2060_27627d0809_217)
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
                                                value_219 = local_t2p_l2060_27627d0809_217
                                                value_220 = _Cell(value_219)
                                                _stmt_stack[-1].append(value_220)
                                                value_221 = local_t2p_l2058_19d22b17ee_204
                                                value_222 = _Cell(value_221)
                                                _stmt_stack[-1].append(value_222)
                                                value_223 = local_t2p_l2059_8a28fed5bd_211
                                                value_224 = _Cell(value_223)
                                                _stmt_stack[-1].append(value_224)
                                                with _roots.heap.scope_context:
                                                    with _roots.heap.statement_context:
                                                        with _roots.heap.scope_context:
                                                            with _roots.heap.statement_context:
                                                                value_225 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsObjectNew_20922____a57459e7b5(state)
                                                                _stmt_stack[-1].append(value_225)
                                                                local_t2p_l2061_8bd6a5e5f5_225 = value_225
                                                                _roots.scopes[-1].append(local_t2p_l2061_8bd6a5e5f5_225)
                                                            with _roots.heap.statement_context:
                                                                value_227 = local_t2p_l2061_8bd6a5e5f5_225
                                                                value_228 = _Cell(value_227)
                                                                _stmt_stack[-1].append(value_228)
                                                                value_229 = _Cell("code")
                                                                _stmt_stack[-1].append(value_229)
                                                                value_230 = "invalid_format"
                                                                value_231 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_230,))
                                                                _stmt_stack[-1].append(value_231)
                                                                value_232 = _Cell(value_231)
                                                                _stmt_stack[-1].append(value_232)
                                                                value_233 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_228, value_229, value_232)
                                                            with _roots.heap.statement_context:
                                                                value_234 = local_t2p_l2061_8bd6a5e5f5_225
                                                                value_235 = _Cell(value_234)
                                                                _stmt_stack[-1].append(value_235)
                                                                value_236 = _Cell("format")
                                                                _stmt_stack[-1].append(value_236)
                                                                value_237 = "url"
                                                                value_238 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_237,))
                                                                _stmt_stack[-1].append(value_238)
                                                                value_239 = _Cell(value_238)
                                                                _stmt_stack[-1].append(value_239)
                                                                value_240 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_235, value_236, value_239)
                                                            with _roots.heap.statement_context:
                                                                value_241 = local_t2p_l2061_8bd6a5e5f5_225
                                                                value_242 = _Cell(value_241)
                                                                _stmt_stack[-1].append(value_242)
                                                                value_243 = _Cell("input")
                                                                _stmt_stack[-1].append(value_243)
                                                                value_244 = local_t2p_l2045_ad1b40c91f_5.get()
                                                                _stmt_stack[-1].append(value_244)
                                                                value_245 = _Cell(value_244)
                                                                _stmt_stack[-1].append(value_245)
                                                                value_246 = _Cell("value")
                                                                _stmt_stack[-1].append(value_246)
                                                                value_247 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_245, value_246)
                                                                _stmt_stack[-1].append(value_247)
                                                                value_248 = _Cell(value_247)
                                                                _stmt_stack[-1].append(value_248)
                                                                value_249 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_242, value_243, value_248)
                                                            with _roots.heap.statement_context:
                                                                value_250 = local_t2p_l2061_8bd6a5e5f5_225
                                                                value_251 = _Cell(value_250)
                                                                _stmt_stack[-1].append(value_251)
                                                                value_252 = _Cell("inst")
                                                                _stmt_stack[-1].append(value_252)
                                                                value_253 = local_t2p_l2040_d7a048bb7f_0.get()
                                                                _stmt_stack[-1].append(value_253)
                                                                value_254 = _Cell(value_253)
                                                                _stmt_stack[-1].append(value_254)
                                                                value_255 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_251, value_252, value_254)
                                                            with _roots.heap.statement_context:
                                                                value_256 = local_t2p_l2061_8bd6a5e5f5_225
                                                                value_257 = _Cell(value_256)
                                                                _stmt_stack[-1].append(value_257)
                                                                value_258 = _Cell("continue")
                                                                _stmt_stack[-1].append(value_258)
                                                                value_259 = local_t2p_l2041_07167ea18e_1.get()
                                                                _stmt_stack[-1].append(value_259)
                                                                value_260 = _Cell(value_259)
                                                                _stmt_stack[-1].append(value_260)
                                                                value_261 = _Cell("abort")
                                                                _stmt_stack[-1].append(value_261)
                                                                value_262 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_260, value_261)
                                                                _stmt_stack[-1].append(value_262)
                                                                value_263 = _Cell(value_262)
                                                                _stmt_stack[-1].append(value_263)
                                                                value_264 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_263)
                                                                value_265 = not (value_264)
                                                                value_266 = value_265
                                                                value_267 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_266,))
                                                                _stmt_stack[-1].append(value_267)
                                                                value_268 = _Cell(value_267)
                                                                _stmt_stack[-1].append(value_268)
                                                                value_269 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_257, value_258, value_268)
                                                            value_270 = local_t2p_l2061_8bd6a5e5f5_225
                                                            value_271 = value_270
                                                        value_272 = _Cell(value_271)
                                                        _stmt_stack[-1].append(value_272)
                                                        value_273 = _roots.keep(_Vector([value_272], 1))
                                                        local_t2p_l2062_97c7cb64ef_273 = _roots.bind(_Cell(value_273))
                                                    value_275 = _roots.keep(local_t2p_l2062_97c7cb64ef_273)
                                                    value_276 = value_275
                                                value_277 = _Cell(value_276)
                                                _stmt_stack[-1].append(value_277)
                                                value_278 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_220, value_222, value_224, value_277)
                                                _stmt_stack[-1].append(value_278)
                                                value_279 = value_278
                                            return value_279
                                        value_280 = _roots.keep(value_200())
                                    _stmt_stack.append([])
                                    try:
                                        value_281 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                        _stmt_stack[-1].append(value_281)
                                        raise _Return(value_281)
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
                            with _roots.heap.statement_context:
                                value_282 = local_t2p_l2047_e24c85f04c_15.get()
                                _stmt_stack[-1].append(value_282)
                                value_283 = _Cell(value_282)
                                _stmt_stack[-1].append(value_283)
                                value_284 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_283)
                                _stmt_stack[-1].append(value_284)
                                value_285 = _Cell(value_284)
                                _stmt_stack[-1].append(value_285)
                                value_286 = True
                                value_287 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_286,))
                                _stmt_stack[-1].append(value_287)
                                value_288 = _Cell(value_287)
                                _stmt_stack[-1].append(value_288)
                                value_289 = unit_232313f05355.fn_t2p_rt_core_ts_jsStrictEqual_117061____1e7d8e9286(state, value_285, value_288)
                                value_290 = value_289
                                value_291 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_290,))
                                _stmt_stack[-1].append(value_291)
                                value_292 = _Cell(value_291)
                                _stmt_stack[-1].append(value_292)
                                value_293 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_292)
                                if value_293:
                                    with _roots.heap.statement_context:
                                        def value_294():
                                            with _roots.heap.scope_context:
                                                try:
                                                    value_295 = local_t2p_l2045_ad1b40c91f_5.get()
                                                    local_t2p_l2063_eb7db15486_295 = value_295
                                                    _roots.scopes[-1].append(local_t2p_l2063_eb7db15486_295)
                                                finally:
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                                try:
                                                    value_297 = "value"
                                                    value_298 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_297,))
                                                    local_t2p_l2064_4787004fb5_298 = value_298
                                                    _roots.scopes[-1].append(local_t2p_l2064_4787004fb5_298)
                                                finally:
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                                with _roots.heap.scope_context:
                                                    with _roots.heap.statement_context:
                                                        value_300 = _Cell("___npm_cache_packages_e149b34141797f1bdf7181e56e30667a353ec3e85b0e7585c78692f24071ee73c11dc3b64aa3dba401bcb276dd83e5ec7b8a5179f47df2182316020c088fd484_package_v4_core_schemas_js:10066")
                                                        _stmt_stack[-1].append(value_300)
                                                        value_301 = _Cell("stripTabAndNewline")
                                                        _stmt_stack[-1].append(value_301)
                                                        value_302 = _Cell(1.0)
                                                        _stmt_stack[-1].append(value_302)
                                                        value_303 = _Cell("function stripTabAndNewline(value) {\n    return value.replace(asciiTabOrNewline, \"\");\n}")
                                                        _stmt_stack[-1].append(value_303)
                                                        value_304 = _Cell(True)
                                                        _stmt_stack[-1].append(value_304)
                                                        value_305 = _Cell(True)
                                                        _stmt_stack[-1].append(value_305)
                                                        def value_306():
                                                            def invoke(argument0, argument1, argument2, argument3):
                                                                return unit_6b0841f9b1e1.fn____npm_cache_packages_e149b34141797f1bdf_433572f969(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                                                            def clone():
                                                                return value_306()
                                                            return _Function(unit_6b0841f9b1e1.fn____npm_cache_packages_e149b34141797f1bdf_433572f969, invoke, clone, state._function_code(unit_6b0841f9b1e1.fn____npm_cache_packages_e149b34141797f1bdf_433572f969), (state, ))
                                                        value_307 = _roots.keep(value_306())
                                                        value_308 = _Cell(value_307)
                                                        _stmt_stack[-1].append(value_308)
                                                        value_309 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_a11e3bfdc4(state, value_300, value_301, value_302, value_303, value_304, value_305, value_308)
                                                        _stmt_stack[-1].append(value_309)
                                                        value_310 = _Cell(value_309)
                                                        _stmt_stack[-1].append(value_310)
                                                        value_311 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                                        _stmt_stack[-1].append(value_311)
                                                        value_312 = _Cell(value_311)
                                                        _stmt_stack[-1].append(value_312)
                                                        with _roots.heap.scope_context:
                                                            with _roots.heap.statement_context:
                                                                value_313 = local_t2p_l2046_ee3d8f2565_11.get()
                                                                _stmt_stack[-1].append(value_313)
                                                                value_314 = _Cell(value_313)
                                                                _stmt_stack[-1].append(value_314)
                                                                value_315 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_314)
                                                                _stmt_stack[-1].append(value_315)
                                                                value_316 = _Cell(value_315)
                                                                _stmt_stack[-1].append(value_316)
                                                                value_317 = _roots.keep(_Vector([value_316], 1))
                                                                local_t2p_l2065_f818bd569b_317 = _roots.bind(_Cell(value_317))
                                                            value_319 = _roots.keep(local_t2p_l2065_f818bd569b_317)
                                                            value_320 = value_319
                                                        value_321 = _Cell(value_320)
                                                        _stmt_stack[-1].append(value_321)
                                                        value_322 = _Cell("stripTabAndNewline")
                                                        _stmt_stack[-1].append(value_322)
                                                        value_323 = _Cell(True)
                                                        _stmt_stack[-1].append(value_323)
                                                        value_324 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_310, value_312, value_321, value_322, value_323)
                                                        _stmt_stack[-1].append(value_324)
                                                        local_t2p_l2066_d5a66c5a64_324 = value_324
                                                        _roots.scopes[-1].append(local_t2p_l2066_d5a66c5a64_324)
                                                    with _roots.heap.statement_context:
                                                        value_326 = local_t2p_l2063_eb7db15486_295
                                                        value_327 = _Cell(value_326)
                                                        _stmt_stack[-1].append(value_327)
                                                        value_328 = local_t2p_l2064_4787004fb5_298
                                                        value_329 = _Cell(value_328)
                                                        _stmt_stack[-1].append(value_329)
                                                        value_330 = local_t2p_l2066_d5a66c5a64_324
                                                        value_331 = _Cell(value_330)
                                                        _stmt_stack[-1].append(value_331)
                                                        value_332 = _Cell(True)
                                                        _stmt_stack[-1].append(value_332)
                                                        value_333 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsSetKeyMode_350822____ffe83925bb(state, value_327, value_329, value_331, value_332)
                                                    value_334 = local_t2p_l2066_d5a66c5a64_324
                                                    value_335 = value_334
                                                value_336 = _roots.keep(value_335)
                                            return value_336
                                        value_337 = _roots.keep(value_294())
                                    _stmt_stack.append([])
                                    try:
                                        value_338 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                        _stmt_stack[-1].append(value_338)
                                        raise _Return(value_338)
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
                            with _roots.heap.statement_context:
                                with _roots.heap.scope_context:
                                    _stmt_stack.append([])
                                    try:
                                        value_339 = local_t2p_l2041_07167ea18e_1.get()
                                        _stmt_stack[-1].append(value_339)
                                        value_340 = _Cell(value_339)
                                        _stmt_stack[-1].append(value_340)
                                        value_341 = _Cell("hostname")
                                        _stmt_stack[-1].append(value_341)
                                        value_342 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_340, value_341)
                                        _stmt_stack[-1].append(value_342)
                                        local_t2p_l2067_d8eca857ac_342 = value_342
                                        _roots.scopes[-1].append(local_t2p_l2067_d8eca857ac_342)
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
                                    value_344 = local_t2p_l2067_d8eca857ac_342
                                    value_345 = _Cell(value_344)
                                    _stmt_stack[-1].append(value_345)
                                    value_346 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_345)
                                    if value_346:
                                        value_348 = _Cell("___npm_cache_packages_e149b34141797f1bdf7181e56e30667a353ec3e85b0e7585c78692f24071ee73c11dc3b64aa3dba401bcb276dd83e5ec7b8a5179f47df2182316020c088fd484_package_v4_core_schemas_js:10161")
                                        _stmt_stack[-1].append(value_348)
                                        value_349 = _Cell("urlHostnameOk")
                                        _stmt_stack[-1].append(value_349)
                                        value_350 = _Cell(2.0)
                                        _stmt_stack[-1].append(value_350)
                                        value_351 = _Cell("function urlHostnameOk(url, hostname) {\n    hostname.lastIndex = 0;\n    return hostname.test(url.hostname);\n}")
                                        _stmt_stack[-1].append(value_351)
                                        value_352 = _Cell(True)
                                        _stmt_stack[-1].append(value_352)
                                        value_353 = _Cell(True)
                                        _stmt_stack[-1].append(value_353)
                                        def value_354():
                                            def invoke(argument0, argument1, argument2, argument3):
                                                return fn____npm_cache_packages_e149b34141797f1bdf_22436b8a0a(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                                            def clone():
                                                return value_354()
                                            return _Function(fn____npm_cache_packages_e149b34141797f1bdf_22436b8a0a, invoke, clone, state._function_code(fn____npm_cache_packages_e149b34141797f1bdf_22436b8a0a), (state, ))
                                        value_355 = _roots.keep(value_354())
                                        value_356 = _Cell(value_355)
                                        _stmt_stack[-1].append(value_356)
                                        value_357 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_a11e3bfdc4(state, value_348, value_349, value_350, value_351, value_352, value_353, value_356)
                                        _stmt_stack[-1].append(value_357)
                                        value_358 = _Cell(value_357)
                                        _stmt_stack[-1].append(value_358)
                                        value_359 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                        _stmt_stack[-1].append(value_359)
                                        value_360 = _Cell(value_359)
                                        _stmt_stack[-1].append(value_360)
                                        def value_361():
                                            with _roots.heap.scope_context:
                                                _stmt_stack.append([])
                                                try:
                                                    value_362 = local_t2p_l2047_e24c85f04c_15.get()
                                                    _stmt_stack[-1].append(value_362)
                                                    value_363 = _Cell(value_362)
                                                    _stmt_stack[-1].append(value_363)
                                                    value_364 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_363)
                                                    _stmt_stack[-1].append(value_364)
                                                    value_365 = _Cell(value_364)
                                                    _stmt_stack[-1].append(value_365)
                                                    value_366 = local_t2p_l2041_07167ea18e_1.get()
                                                    _stmt_stack[-1].append(value_366)
                                                    value_367 = _Cell(value_366)
                                                    _stmt_stack[-1].append(value_367)
                                                    value_368 = _Cell("hostname")
                                                    _stmt_stack[-1].append(value_368)
                                                    value_369 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_367, value_368)
                                                    _stmt_stack[-1].append(value_369)
                                                    value_370 = _Cell(value_369)
                                                    _stmt_stack[-1].append(value_370)
                                                    value_371 = _roots.keep(_Vector([value_365, value_370], 2))
                                                    local_t2p_l2068_5377bab668_371 = _roots.bind(_Cell(value_371))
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
                                                value_373 = _roots.keep(local_t2p_l2068_5377bab668_371)
                                                value_374 = value_373
                                            return value_374
                                        value_375 = _roots.keep(value_361())
                                        value_376 = _Cell(value_375)
                                        _stmt_stack[-1].append(value_376)
                                        value_377 = _Cell("urlHostnameOk")
                                        _stmt_stack[-1].append(value_377)
                                        value_378 = _Cell(True)
                                        _stmt_stack[-1].append(value_378)
                                        value_379 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_358, value_360, value_376, value_377, value_378)
                                        _stmt_stack[-1].append(value_379)
                                        value_380 = _Cell(value_379)
                                        _stmt_stack[-1].append(value_380)
                                        value_381 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_380)
                                        value_382 = not (value_381)
                                        value_383 = value_382
                                        value_384 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_383,))
                                        _stmt_stack[-1].append(value_384)
                                        value_347 = value_384
                                    else:
                                        value_385 = local_t2p_l2067_d8eca857ac_342
                                        value_347 = value_385
                                    value_386 = _roots.keep(value_347)
                                value_387 = _Cell(value_386)
                                _stmt_stack[-1].append(value_387)
                                value_388 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_387)
                                if value_388:
                                    with _roots.heap.statement_context:
                                        def value_389():
                                            with _roots.heap.scope_context:
                                                _stmt_stack.append([])
                                                try:
                                                    value_390 = local_t2p_l2045_ad1b40c91f_5.get()
                                                    _stmt_stack[-1].append(value_390)
                                                    value_391 = _Cell(value_390)
                                                    _stmt_stack[-1].append(value_391)
                                                    value_392 = _Cell("issues")
                                                    _stmt_stack[-1].append(value_392)
                                                    value_393 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_391, value_392)
                                                    _stmt_stack[-1].append(value_393)
                                                    local_t2p_l2069_8a3b829e20_393 = value_393
                                                    _roots.scopes[-1].append(local_t2p_l2069_8a3b829e20_393)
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
                                                    value_395 = local_t2p_l2069_8a3b829e20_393
                                                    value_396 = _Cell(value_395)
                                                    _stmt_stack[-1].append(value_396)
                                                    value_397 = "push"
                                                    value_398 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_397,))
                                                    _stmt_stack[-1].append(value_398)
                                                    value_399 = _Cell(value_398)
                                                    _stmt_stack[-1].append(value_399)
                                                    value_400 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_396, value_399)
                                                    _stmt_stack[-1].append(value_400)
                                                    local_t2p_l2070_dfad6d69bb_400 = value_400
                                                    _roots.scopes[-1].append(local_t2p_l2070_dfad6d69bb_400)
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
                                                    value_402 = local_t2p_l2069_8a3b829e20_393
                                                    value_403 = _Cell(value_402)
                                                    _stmt_stack[-1].append(value_403)
                                                    value_404 = local_t2p_l2070_dfad6d69bb_400
                                                    value_405 = _Cell(value_404)
                                                    _stmt_stack[-1].append(value_405)
                                                    value_406 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_403, value_405)
                                                    _stmt_stack[-1].append(value_406)
                                                    local_t2p_l2071_b6da5a1728_406 = value_406
                                                    _roots.scopes[-1].append(local_t2p_l2071_b6da5a1728_406)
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
                                                value_408 = local_t2p_l2071_b6da5a1728_406
                                                value_409 = _Cell(value_408)
                                                _stmt_stack[-1].append(value_409)
                                                value_410 = local_t2p_l2069_8a3b829e20_393
                                                value_411 = _Cell(value_410)
                                                _stmt_stack[-1].append(value_411)
                                                value_412 = local_t2p_l2070_dfad6d69bb_400
                                                value_413 = _Cell(value_412)
                                                _stmt_stack[-1].append(value_413)
                                                with _roots.heap.scope_context:
                                                    with _roots.heap.statement_context:
                                                        with _roots.heap.scope_context:
                                                            with _roots.heap.statement_context:
                                                                value_414 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsObjectNew_20922____a57459e7b5(state)
                                                                _stmt_stack[-1].append(value_414)
                                                                local_t2p_l2072_1a51a01082_414 = value_414
                                                                _roots.scopes[-1].append(local_t2p_l2072_1a51a01082_414)
                                                            with _roots.heap.statement_context:
                                                                value_416 = local_t2p_l2072_1a51a01082_414
                                                                value_417 = _Cell(value_416)
                                                                _stmt_stack[-1].append(value_417)
                                                                value_418 = _Cell("code")
                                                                _stmt_stack[-1].append(value_418)
                                                                value_419 = "invalid_format"
                                                                value_420 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_419,))
                                                                _stmt_stack[-1].append(value_420)
                                                                value_421 = _Cell(value_420)
                                                                _stmt_stack[-1].append(value_421)
                                                                value_422 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_417, value_418, value_421)
                                                            with _roots.heap.statement_context:
                                                                value_423 = local_t2p_l2072_1a51a01082_414
                                                                value_424 = _Cell(value_423)
                                                                _stmt_stack[-1].append(value_424)
                                                                value_425 = _Cell("format")
                                                                _stmt_stack[-1].append(value_425)
                                                                value_426 = "url"
                                                                value_427 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_426,))
                                                                _stmt_stack[-1].append(value_427)
                                                                value_428 = _Cell(value_427)
                                                                _stmt_stack[-1].append(value_428)
                                                                value_429 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_424, value_425, value_428)
                                                            with _roots.heap.statement_context:
                                                                value_430 = local_t2p_l2072_1a51a01082_414
                                                                value_431 = _Cell(value_430)
                                                                _stmt_stack[-1].append(value_431)
                                                                value_432 = _Cell("note")
                                                                _stmt_stack[-1].append(value_432)
                                                                value_433 = "Invalid hostname"
                                                                value_434 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_433,))
                                                                _stmt_stack[-1].append(value_434)
                                                                value_435 = _Cell(value_434)
                                                                _stmt_stack[-1].append(value_435)
                                                                value_436 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_431, value_432, value_435)
                                                            with _roots.heap.statement_context:
                                                                value_437 = local_t2p_l2072_1a51a01082_414
                                                                value_438 = _Cell(value_437)
                                                                _stmt_stack[-1].append(value_438)
                                                                value_439 = _Cell("pattern")
                                                                _stmt_stack[-1].append(value_439)
                                                                value_440 = local_t2p_l2041_07167ea18e_1.get()
                                                                _stmt_stack[-1].append(value_440)
                                                                value_441 = _Cell(value_440)
                                                                _stmt_stack[-1].append(value_441)
                                                                value_442 = _Cell("hostname")
                                                                _stmt_stack[-1].append(value_442)
                                                                value_443 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_441, value_442)
                                                                _stmt_stack[-1].append(value_443)
                                                                value_444 = _Cell(value_443)
                                                                _stmt_stack[-1].append(value_444)
                                                                value_445 = _Cell("source")
                                                                _stmt_stack[-1].append(value_445)
                                                                value_446 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_444, value_445)
                                                                _stmt_stack[-1].append(value_446)
                                                                value_447 = _Cell(value_446)
                                                                _stmt_stack[-1].append(value_447)
                                                                value_448 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_438, value_439, value_447)
                                                            with _roots.heap.statement_context:
                                                                value_449 = local_t2p_l2072_1a51a01082_414
                                                                value_450 = _Cell(value_449)
                                                                _stmt_stack[-1].append(value_450)
                                                                value_451 = _Cell("input")
                                                                _stmt_stack[-1].append(value_451)
                                                                value_452 = local_t2p_l2045_ad1b40c91f_5.get()
                                                                _stmt_stack[-1].append(value_452)
                                                                value_453 = _Cell(value_452)
                                                                _stmt_stack[-1].append(value_453)
                                                                value_454 = _Cell("value")
                                                                _stmt_stack[-1].append(value_454)
                                                                value_455 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_453, value_454)
                                                                _stmt_stack[-1].append(value_455)
                                                                value_456 = _Cell(value_455)
                                                                _stmt_stack[-1].append(value_456)
                                                                value_457 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_450, value_451, value_456)
                                                            with _roots.heap.statement_context:
                                                                value_458 = local_t2p_l2072_1a51a01082_414
                                                                value_459 = _Cell(value_458)
                                                                _stmt_stack[-1].append(value_459)
                                                                value_460 = _Cell("inst")
                                                                _stmt_stack[-1].append(value_460)
                                                                value_461 = local_t2p_l2040_d7a048bb7f_0.get()
                                                                _stmt_stack[-1].append(value_461)
                                                                value_462 = _Cell(value_461)
                                                                _stmt_stack[-1].append(value_462)
                                                                value_463 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_459, value_460, value_462)
                                                            with _roots.heap.statement_context:
                                                                value_464 = local_t2p_l2072_1a51a01082_414
                                                                value_465 = _Cell(value_464)
                                                                _stmt_stack[-1].append(value_465)
                                                                value_466 = _Cell("continue")
                                                                _stmt_stack[-1].append(value_466)
                                                                value_467 = local_t2p_l2041_07167ea18e_1.get()
                                                                _stmt_stack[-1].append(value_467)
                                                                value_468 = _Cell(value_467)
                                                                _stmt_stack[-1].append(value_468)
                                                                value_469 = _Cell("abort")
                                                                _stmt_stack[-1].append(value_469)
                                                                value_470 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_468, value_469)
                                                                _stmt_stack[-1].append(value_470)
                                                                value_471 = _Cell(value_470)
                                                                _stmt_stack[-1].append(value_471)
                                                                value_472 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_471)
                                                                value_473 = not (value_472)
                                                                value_474 = value_473
                                                                value_475 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_474,))
                                                                _stmt_stack[-1].append(value_475)
                                                                value_476 = _Cell(value_475)
                                                                _stmt_stack[-1].append(value_476)
                                                                value_477 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_465, value_466, value_476)
                                                            value_478 = local_t2p_l2072_1a51a01082_414
                                                            value_479 = value_478
                                                        value_480 = _Cell(value_479)
                                                        _stmt_stack[-1].append(value_480)
                                                        value_481 = _roots.keep(_Vector([value_480], 1))
                                                        local_t2p_l2073_d9ae32f1cd_481 = _roots.bind(_Cell(value_481))
                                                    value_483 = _roots.keep(local_t2p_l2073_d9ae32f1cd_481)
                                                    value_484 = value_483
                                                value_485 = _Cell(value_484)
                                                _stmt_stack[-1].append(value_485)
                                                value_486 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_409, value_411, value_413, value_485)
                                                _stmt_stack[-1].append(value_486)
                                                value_487 = value_486
                                            return value_487
                                        value_488 = _roots.keep(value_389())
                                else:
                                    pass
                            with _roots.heap.statement_context:
                                with _roots.heap.scope_context:
                                    _stmt_stack.append([])
                                    try:
                                        value_489 = local_t2p_l2041_07167ea18e_1.get()
                                        _stmt_stack[-1].append(value_489)
                                        value_490 = _Cell(value_489)
                                        _stmt_stack[-1].append(value_490)
                                        value_491 = _Cell("protocol")
                                        _stmt_stack[-1].append(value_491)
                                        value_492 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_490, value_491)
                                        _stmt_stack[-1].append(value_492)
                                        local_t2p_l2074_aa09c032c7_492 = value_492
                                        _roots.scopes[-1].append(local_t2p_l2074_aa09c032c7_492)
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
                                    value_494 = local_t2p_l2074_aa09c032c7_492
                                    value_495 = _Cell(value_494)
                                    _stmt_stack[-1].append(value_495)
                                    value_496 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_495)
                                    if value_496:
                                        value_498 = _Cell("___npm_cache_packages_e149b34141797f1bdf7181e56e30667a353ec3e85b0e7585c78692f24071ee73c11dc3b64aa3dba401bcb276dd83e5ec7b8a5179f47df2182316020c088fd484_package_v4_core_schemas_js:10278")
                                        _stmt_stack[-1].append(value_498)
                                        value_499 = _Cell("urlProtocolOk")
                                        _stmt_stack[-1].append(value_499)
                                        value_500 = _Cell(2.0)
                                        _stmt_stack[-1].append(value_500)
                                        value_501 = _Cell("function urlProtocolOk(url, protocol) {\n    protocol.lastIndex = 0;\n    return protocol.test(url.protocol.endsWith(\":\") ? url.protocol.slice(0, -1) : url.protocol);\n}")
                                        _stmt_stack[-1].append(value_501)
                                        value_502 = _Cell(True)
                                        _stmt_stack[-1].append(value_502)
                                        value_503 = _Cell(True)
                                        _stmt_stack[-1].append(value_503)
                                        def value_504():
                                            def invoke(argument0, argument1, argument2, argument3):
                                                return unit_15117e683c2d.fn____npm_cache_packages_e149b34141797f1bdf_8f9c24cde4(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                                            def clone():
                                                return value_504()
                                            return _Function(unit_15117e683c2d.fn____npm_cache_packages_e149b34141797f1bdf_8f9c24cde4, invoke, clone, state._function_code(unit_15117e683c2d.fn____npm_cache_packages_e149b34141797f1bdf_8f9c24cde4), (state, ))
                                        value_505 = _roots.keep(value_504())
                                        value_506 = _Cell(value_505)
                                        _stmt_stack[-1].append(value_506)
                                        value_507 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_a11e3bfdc4(state, value_498, value_499, value_500, value_501, value_502, value_503, value_506)
                                        _stmt_stack[-1].append(value_507)
                                        value_508 = _Cell(value_507)
                                        _stmt_stack[-1].append(value_508)
                                        value_509 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                        _stmt_stack[-1].append(value_509)
                                        value_510 = _Cell(value_509)
                                        _stmt_stack[-1].append(value_510)
                                        def value_511():
                                            with _roots.heap.scope_context:
                                                _stmt_stack.append([])
                                                try:
                                                    value_512 = local_t2p_l2047_e24c85f04c_15.get()
                                                    _stmt_stack[-1].append(value_512)
                                                    value_513 = _Cell(value_512)
                                                    _stmt_stack[-1].append(value_513)
                                                    value_514 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_513)
                                                    _stmt_stack[-1].append(value_514)
                                                    value_515 = _Cell(value_514)
                                                    _stmt_stack[-1].append(value_515)
                                                    value_516 = local_t2p_l2041_07167ea18e_1.get()
                                                    _stmt_stack[-1].append(value_516)
                                                    value_517 = _Cell(value_516)
                                                    _stmt_stack[-1].append(value_517)
                                                    value_518 = _Cell("protocol")
                                                    _stmt_stack[-1].append(value_518)
                                                    value_519 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_517, value_518)
                                                    _stmt_stack[-1].append(value_519)
                                                    value_520 = _Cell(value_519)
                                                    _stmt_stack[-1].append(value_520)
                                                    value_521 = _roots.keep(_Vector([value_515, value_520], 2))
                                                    local_t2p_l2075_a1551d4a7a_521 = _roots.bind(_Cell(value_521))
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
                                                value_523 = _roots.keep(local_t2p_l2075_a1551d4a7a_521)
                                                value_524 = value_523
                                            return value_524
                                        value_525 = _roots.keep(value_511())
                                        value_526 = _Cell(value_525)
                                        _stmt_stack[-1].append(value_526)
                                        value_527 = _Cell("urlProtocolOk")
                                        _stmt_stack[-1].append(value_527)
                                        value_528 = _Cell(True)
                                        _stmt_stack[-1].append(value_528)
                                        value_529 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_508, value_510, value_526, value_527, value_528)
                                        _stmt_stack[-1].append(value_529)
                                        value_530 = _Cell(value_529)
                                        _stmt_stack[-1].append(value_530)
                                        value_531 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_530)
                                        value_532 = not (value_531)
                                        value_533 = value_532
                                        value_534 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_533,))
                                        _stmt_stack[-1].append(value_534)
                                        value_497 = value_534
                                    else:
                                        value_535 = local_t2p_l2074_aa09c032c7_492
                                        value_497 = value_535
                                    value_536 = _roots.keep(value_497)
                                value_537 = _Cell(value_536)
                                _stmt_stack[-1].append(value_537)
                                value_538 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_537)
                                if value_538:
                                    with _roots.heap.statement_context:
                                        def value_539():
                                            with _roots.heap.scope_context:
                                                _stmt_stack.append([])
                                                try:
                                                    value_540 = local_t2p_l2045_ad1b40c91f_5.get()
                                                    _stmt_stack[-1].append(value_540)
                                                    value_541 = _Cell(value_540)
                                                    _stmt_stack[-1].append(value_541)
                                                    value_542 = _Cell("issues")
                                                    _stmt_stack[-1].append(value_542)
                                                    value_543 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_541, value_542)
                                                    _stmt_stack[-1].append(value_543)
                                                    local_t2p_l2076_9111a9729a_543 = value_543
                                                    _roots.scopes[-1].append(local_t2p_l2076_9111a9729a_543)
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
                                                    value_545 = local_t2p_l2076_9111a9729a_543
                                                    value_546 = _Cell(value_545)
                                                    _stmt_stack[-1].append(value_546)
                                                    value_547 = "push"
                                                    value_548 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_547,))
                                                    _stmt_stack[-1].append(value_548)
                                                    value_549 = _Cell(value_548)
                                                    _stmt_stack[-1].append(value_549)
                                                    value_550 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_546, value_549)
                                                    _stmt_stack[-1].append(value_550)
                                                    local_t2p_l2077_098d73c45b_550 = value_550
                                                    _roots.scopes[-1].append(local_t2p_l2077_098d73c45b_550)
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
                                                    value_552 = local_t2p_l2076_9111a9729a_543
                                                    value_553 = _Cell(value_552)
                                                    _stmt_stack[-1].append(value_553)
                                                    value_554 = local_t2p_l2077_098d73c45b_550
                                                    value_555 = _Cell(value_554)
                                                    _stmt_stack[-1].append(value_555)
                                                    value_556 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_553, value_555)
                                                    _stmt_stack[-1].append(value_556)
                                                    local_t2p_l2078_8b5896a18e_556 = value_556
                                                    _roots.scopes[-1].append(local_t2p_l2078_8b5896a18e_556)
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
                                                value_558 = local_t2p_l2078_8b5896a18e_556
                                                value_559 = _Cell(value_558)
                                                _stmt_stack[-1].append(value_559)
                                                value_560 = local_t2p_l2076_9111a9729a_543
                                                value_561 = _Cell(value_560)
                                                _stmt_stack[-1].append(value_561)
                                                value_562 = local_t2p_l2077_098d73c45b_550
                                                value_563 = _Cell(value_562)
                                                _stmt_stack[-1].append(value_563)
                                                with _roots.heap.scope_context:
                                                    with _roots.heap.statement_context:
                                                        with _roots.heap.scope_context:
                                                            with _roots.heap.statement_context:
                                                                value_564 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsObjectNew_20922____a57459e7b5(state)
                                                                _stmt_stack[-1].append(value_564)
                                                                local_t2p_l2079_8512047026_564 = value_564
                                                                _roots.scopes[-1].append(local_t2p_l2079_8512047026_564)
                                                            with _roots.heap.statement_context:
                                                                value_566 = local_t2p_l2079_8512047026_564
                                                                value_567 = _Cell(value_566)
                                                                _stmt_stack[-1].append(value_567)
                                                                value_568 = _Cell("code")
                                                                _stmt_stack[-1].append(value_568)
                                                                value_569 = "invalid_format"
                                                                value_570 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_569,))
                                                                _stmt_stack[-1].append(value_570)
                                                                value_571 = _Cell(value_570)
                                                                _stmt_stack[-1].append(value_571)
                                                                value_572 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_567, value_568, value_571)
                                                            with _roots.heap.statement_context:
                                                                value_573 = local_t2p_l2079_8512047026_564
                                                                value_574 = _Cell(value_573)
                                                                _stmt_stack[-1].append(value_574)
                                                                value_575 = _Cell("format")
                                                                _stmt_stack[-1].append(value_575)
                                                                value_576 = "url"
                                                                value_577 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_576,))
                                                                _stmt_stack[-1].append(value_577)
                                                                value_578 = _Cell(value_577)
                                                                _stmt_stack[-1].append(value_578)
                                                                value_579 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_574, value_575, value_578)
                                                            with _roots.heap.statement_context:
                                                                value_580 = local_t2p_l2079_8512047026_564
                                                                value_581 = _Cell(value_580)
                                                                _stmt_stack[-1].append(value_581)
                                                                value_582 = _Cell("note")
                                                                _stmt_stack[-1].append(value_582)
                                                                value_583 = "Invalid protocol"
                                                                value_584 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_583,))
                                                                _stmt_stack[-1].append(value_584)
                                                                value_585 = _Cell(value_584)
                                                                _stmt_stack[-1].append(value_585)
                                                                value_586 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_581, value_582, value_585)
                                                            with _roots.heap.statement_context:
                                                                value_587 = local_t2p_l2079_8512047026_564
                                                                value_588 = _Cell(value_587)
                                                                _stmt_stack[-1].append(value_588)
                                                                value_589 = _Cell("pattern")
                                                                _stmt_stack[-1].append(value_589)
                                                                value_590 = local_t2p_l2041_07167ea18e_1.get()
                                                                _stmt_stack[-1].append(value_590)
                                                                value_591 = _Cell(value_590)
                                                                _stmt_stack[-1].append(value_591)
                                                                value_592 = _Cell("protocol")
                                                                _stmt_stack[-1].append(value_592)
                                                                value_593 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_591, value_592)
                                                                _stmt_stack[-1].append(value_593)
                                                                value_594 = _Cell(value_593)
                                                                _stmt_stack[-1].append(value_594)
                                                                value_595 = _Cell("source")
                                                                _stmt_stack[-1].append(value_595)
                                                                value_596 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_594, value_595)
                                                                _stmt_stack[-1].append(value_596)
                                                                value_597 = _Cell(value_596)
                                                                _stmt_stack[-1].append(value_597)
                                                                value_598 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_588, value_589, value_597)
                                                            with _roots.heap.statement_context:
                                                                value_599 = local_t2p_l2079_8512047026_564
                                                                value_600 = _Cell(value_599)
                                                                _stmt_stack[-1].append(value_600)
                                                                value_601 = _Cell("input")
                                                                _stmt_stack[-1].append(value_601)
                                                                value_602 = local_t2p_l2045_ad1b40c91f_5.get()
                                                                _stmt_stack[-1].append(value_602)
                                                                value_603 = _Cell(value_602)
                                                                _stmt_stack[-1].append(value_603)
                                                                value_604 = _Cell("value")
                                                                _stmt_stack[-1].append(value_604)
                                                                value_605 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_603, value_604)
                                                                _stmt_stack[-1].append(value_605)
                                                                value_606 = _Cell(value_605)
                                                                _stmt_stack[-1].append(value_606)
                                                                value_607 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_600, value_601, value_606)
                                                            with _roots.heap.statement_context:
                                                                value_608 = local_t2p_l2079_8512047026_564
                                                                value_609 = _Cell(value_608)
                                                                _stmt_stack[-1].append(value_609)
                                                                value_610 = _Cell("inst")
                                                                _stmt_stack[-1].append(value_610)
                                                                value_611 = local_t2p_l2040_d7a048bb7f_0.get()
                                                                _stmt_stack[-1].append(value_611)
                                                                value_612 = _Cell(value_611)
                                                                _stmt_stack[-1].append(value_612)
                                                                value_613 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_609, value_610, value_612)
                                                            with _roots.heap.statement_context:
                                                                value_614 = local_t2p_l2079_8512047026_564
                                                                value_615 = _Cell(value_614)
                                                                _stmt_stack[-1].append(value_615)
                                                                value_616 = _Cell("continue")
                                                                _stmt_stack[-1].append(value_616)
                                                                value_617 = local_t2p_l2041_07167ea18e_1.get()
                                                                _stmt_stack[-1].append(value_617)
                                                                value_618 = _Cell(value_617)
                                                                _stmt_stack[-1].append(value_618)
                                                                value_619 = _Cell("abort")
                                                                _stmt_stack[-1].append(value_619)
                                                                value_620 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_618, value_619)
                                                                _stmt_stack[-1].append(value_620)
                                                                value_621 = _Cell(value_620)
                                                                _stmt_stack[-1].append(value_621)
                                                                value_622 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_621)
                                                                value_623 = not (value_622)
                                                                value_624 = value_623
                                                                value_625 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_624,))
                                                                _stmt_stack[-1].append(value_625)
                                                                value_626 = _Cell(value_625)
                                                                _stmt_stack[-1].append(value_626)
                                                                value_627 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_615, value_616, value_626)
                                                            value_628 = local_t2p_l2079_8512047026_564
                                                            value_629 = value_628
                                                        value_630 = _Cell(value_629)
                                                        _stmt_stack[-1].append(value_630)
                                                        value_631 = _roots.keep(_Vector([value_630], 1))
                                                        local_t2p_l2080_34b6c3a29c_631 = _roots.bind(_Cell(value_631))
                                                    value_633 = _roots.keep(local_t2p_l2080_34b6c3a29c_631)
                                                    value_634 = value_633
                                                value_635 = _Cell(value_634)
                                                _stmt_stack[-1].append(value_635)
                                                value_636 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_559, value_561, value_563, value_635)
                                                _stmt_stack[-1].append(value_636)
                                                value_637 = value_636
                                            return value_637
                                        value_638 = _roots.keep(value_539())
                                else:
                                    pass
                            with _roots.heap.statement_context:
                                with _roots.heap.scope_context:
                                    try:
                                        value_639 = local_t2p_l2045_ad1b40c91f_5.get()
                                        local_t2p_l2081_91e746e817_639 = value_639
                                        _roots.scopes[-1].append(local_t2p_l2081_91e746e817_639)
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    try:
                                        value_641 = "value"
                                        value_642 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_641,))
                                        local_t2p_l2082_b133ec412f_642 = value_642
                                        _roots.scopes[-1].append(local_t2p_l2082_b133ec412f_642)
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    with _roots.heap.scope_context:
                                        with _roots.heap.statement_context:
                                            value_644 = local_t2p_l2041_07167ea18e_1.get()
                                            _stmt_stack[-1].append(value_644)
                                            value_645 = _Cell(value_644)
                                            _stmt_stack[-1].append(value_645)
                                            value_646 = _Cell("normalize")
                                            _stmt_stack[-1].append(value_646)
                                            value_647 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_645, value_646)
                                            _stmt_stack[-1].append(value_647)
                                            value_648 = _Cell(value_647)
                                            _stmt_stack[-1].append(value_648)
                                            value_649 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_648)
                                            if value_649:
                                                value_651 = local_t2p_l2047_e24c85f04c_15.get()
                                                _stmt_stack[-1].append(value_651)
                                                value_652 = _Cell(value_651)
                                                _stmt_stack[-1].append(value_652)
                                                value_653 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_652)
                                                _stmt_stack[-1].append(value_653)
                                                value_654 = _Cell(value_653)
                                                _stmt_stack[-1].append(value_654)
                                                value_655 = _Cell("href")
                                                _stmt_stack[-1].append(value_655)
                                                value_656 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_654, value_655)
                                                _stmt_stack[-1].append(value_656)
                                                value_650 = value_656
                                            else:
                                                value_657 = _Cell("___npm_cache_packages_e149b34141797f1bdf7181e56e30667a353ec3e85b0e7585c78692f24071ee73c11dc3b64aa3dba401bcb276dd83e5ec7b8a5179f47df2182316020c088fd484_package_v4_core_schemas_js:10066")
                                                _stmt_stack[-1].append(value_657)
                                                value_658 = _Cell("stripTabAndNewline")
                                                _stmt_stack[-1].append(value_658)
                                                value_659 = _Cell(1.0)
                                                _stmt_stack[-1].append(value_659)
                                                value_660 = _Cell("function stripTabAndNewline(value) {\n    return value.replace(asciiTabOrNewline, \"\");\n}")
                                                _stmt_stack[-1].append(value_660)
                                                value_661 = _Cell(True)
                                                _stmt_stack[-1].append(value_661)
                                                value_662 = _Cell(True)
                                                _stmt_stack[-1].append(value_662)
                                                def value_663():
                                                    def invoke(argument0, argument1, argument2, argument3):
                                                        return unit_6b0841f9b1e1.fn____npm_cache_packages_e149b34141797f1bdf_433572f969(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                                                    def clone():
                                                        return value_663()
                                                    return _Function(unit_6b0841f9b1e1.fn____npm_cache_packages_e149b34141797f1bdf_433572f969, invoke, clone, state._function_code(unit_6b0841f9b1e1.fn____npm_cache_packages_e149b34141797f1bdf_433572f969), (state, ))
                                                value_664 = _roots.keep(value_663())
                                                value_665 = _Cell(value_664)
                                                _stmt_stack[-1].append(value_665)
                                                value_666 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_a11e3bfdc4(state, value_657, value_658, value_659, value_660, value_661, value_662, value_665)
                                                _stmt_stack[-1].append(value_666)
                                                value_667 = _Cell(value_666)
                                                _stmt_stack[-1].append(value_667)
                                                value_668 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                                _stmt_stack[-1].append(value_668)
                                                value_669 = _Cell(value_668)
                                                _stmt_stack[-1].append(value_669)
                                                def value_670():
                                                    with _roots.heap.scope_context:
                                                        with _roots.heap.statement_context:
                                                            value_671 = local_t2p_l2046_ee3d8f2565_11.get()
                                                            _stmt_stack[-1].append(value_671)
                                                            value_672 = _Cell(value_671)
                                                            _stmt_stack[-1].append(value_672)
                                                            value_673 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_672)
                                                            _stmt_stack[-1].append(value_673)
                                                            value_674 = _Cell(value_673)
                                                            _stmt_stack[-1].append(value_674)
                                                            value_675 = _roots.keep(_Vector([value_674], 1))
                                                            local_t2p_l2083_eb28528119_675 = _roots.bind(_Cell(value_675))
                                                        value_677 = _roots.keep(local_t2p_l2083_eb28528119_675)
                                                        value_678 = value_677
                                                    return value_678
                                                value_679 = _roots.keep(value_670())
                                                value_680 = _Cell(value_679)
                                                _stmt_stack[-1].append(value_680)
                                                value_681 = _Cell("stripTabAndNewline")
                                                _stmt_stack[-1].append(value_681)
                                                value_682 = _Cell(True)
                                                _stmt_stack[-1].append(value_682)
                                                value_683 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_667, value_669, value_680, value_681, value_682)
                                                _stmt_stack[-1].append(value_683)
                                                value_650 = value_683
                                            local_t2p_l2084_d8c24e59da_683 = value_650
                                            _roots.scopes[-1].append(local_t2p_l2084_d8c24e59da_683)
                                        _stmt_stack.append([])
                                        try:
                                            value_685 = local_t2p_l2081_91e746e817_639
                                            value_686 = _Cell(value_685)
                                            _stmt_stack[-1].append(value_686)
                                            value_687 = local_t2p_l2082_b133ec412f_642
                                            value_688 = _Cell(value_687)
                                            _stmt_stack[-1].append(value_688)
                                            value_689 = local_t2p_l2084_d8c24e59da_683
                                            value_690 = _Cell(value_689)
                                            _stmt_stack[-1].append(value_690)
                                            value_691 = _Cell(True)
                                            _stmt_stack[-1].append(value_691)
                                            value_692 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsSetKeyMode_350822____ffe83925bb(state, value_686, value_688, value_690, value_691)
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
                                        value_693 = local_t2p_l2084_d8c24e59da_683
                                        value_694 = value_693
                                    value_695 = _roots.keep(value_694)
                            _stmt_stack.append([])
                            try:
                                value_696 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                _stmt_stack[-1].append(value_696)
                                raise _Return(value_696)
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
                    except _Thrown as value_8:
                        if value_8.type_key == "_exception_e18b50ad06c684":
                            with _roots.heap.scope_context:
                                local_t2p_l2085_1636a98ccb_696 = _roots.bind(_Cell(value_8.value))
                                with _roots.heap.statement_context:
                                    with _roots.heap.scope_context:
                                        _stmt_stack.append([])
                                        try:
                                            value_698 = local_t2p_l2045_ad1b40c91f_5.get()
                                            _stmt_stack[-1].append(value_698)
                                            value_699 = _Cell(value_698)
                                            _stmt_stack[-1].append(value_699)
                                            value_700 = _Cell("issues")
                                            _stmt_stack[-1].append(value_700)
                                            value_701 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_699, value_700)
                                            _stmt_stack[-1].append(value_701)
                                            local_t2p_l2086_1afdb1e639_701 = value_701
                                            _roots.scopes[-1].append(local_t2p_l2086_1afdb1e639_701)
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
                                            value_703 = local_t2p_l2086_1afdb1e639_701
                                            value_704 = _Cell(value_703)
                                            _stmt_stack[-1].append(value_704)
                                            value_705 = "push"
                                            value_706 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_705,))
                                            _stmt_stack[-1].append(value_706)
                                            value_707 = _Cell(value_706)
                                            _stmt_stack[-1].append(value_707)
                                            value_708 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_704, value_707)
                                            _stmt_stack[-1].append(value_708)
                                            local_t2p_l2087_7ab6240dc0_708 = value_708
                                            _roots.scopes[-1].append(local_t2p_l2087_7ab6240dc0_708)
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
                                            value_710 = local_t2p_l2086_1afdb1e639_701
                                            value_711 = _Cell(value_710)
                                            _stmt_stack[-1].append(value_711)
                                            value_712 = local_t2p_l2087_7ab6240dc0_708
                                            value_713 = _Cell(value_712)
                                            _stmt_stack[-1].append(value_713)
                                            value_714 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_711, value_713)
                                            _stmt_stack[-1].append(value_714)
                                            local_t2p_l2088_c9c74dd12a_714 = value_714
                                            _roots.scopes[-1].append(local_t2p_l2088_c9c74dd12a_714)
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
                                        value_716 = local_t2p_l2088_c9c74dd12a_714
                                        value_717 = _Cell(value_716)
                                        _stmt_stack[-1].append(value_717)
                                        value_718 = local_t2p_l2086_1afdb1e639_701
                                        value_719 = _Cell(value_718)
                                        _stmt_stack[-1].append(value_719)
                                        value_720 = local_t2p_l2087_7ab6240dc0_708
                                        value_721 = _Cell(value_720)
                                        _stmt_stack[-1].append(value_721)
                                        def value_722():
                                            with _roots.heap.scope_context:
                                                with _roots.heap.statement_context:
                                                    with _roots.heap.scope_context:
                                                        with _roots.heap.statement_context:
                                                            value_723 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsObjectNew_20922____a57459e7b5(state)
                                                            _stmt_stack[-1].append(value_723)
                                                            local_t2p_l2089_45b0b1a2e8_723 = value_723
                                                            _roots.scopes[-1].append(local_t2p_l2089_45b0b1a2e8_723)
                                                        with _roots.heap.statement_context:
                                                            value_725 = local_t2p_l2089_45b0b1a2e8_723
                                                            value_726 = _Cell(value_725)
                                                            _stmt_stack[-1].append(value_726)
                                                            value_727 = _Cell("code")
                                                            _stmt_stack[-1].append(value_727)
                                                            value_728 = "invalid_format"
                                                            value_729 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_728,))
                                                            _stmt_stack[-1].append(value_729)
                                                            value_730 = _Cell(value_729)
                                                            _stmt_stack[-1].append(value_730)
                                                            value_731 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_726, value_727, value_730)
                                                        with _roots.heap.statement_context:
                                                            value_732 = local_t2p_l2089_45b0b1a2e8_723
                                                            value_733 = _Cell(value_732)
                                                            _stmt_stack[-1].append(value_733)
                                                            value_734 = _Cell("format")
                                                            _stmt_stack[-1].append(value_734)
                                                            value_735 = "url"
                                                            value_736 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_735,))
                                                            _stmt_stack[-1].append(value_736)
                                                            value_737 = _Cell(value_736)
                                                            _stmt_stack[-1].append(value_737)
                                                            value_738 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_733, value_734, value_737)
                                                        with _roots.heap.statement_context:
                                                            value_739 = local_t2p_l2089_45b0b1a2e8_723
                                                            value_740 = _Cell(value_739)
                                                            _stmt_stack[-1].append(value_740)
                                                            value_741 = _Cell("input")
                                                            _stmt_stack[-1].append(value_741)
                                                            value_742 = local_t2p_l2045_ad1b40c91f_5.get()
                                                            _stmt_stack[-1].append(value_742)
                                                            value_743 = _Cell(value_742)
                                                            _stmt_stack[-1].append(value_743)
                                                            value_744 = _Cell("value")
                                                            _stmt_stack[-1].append(value_744)
                                                            value_745 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_743, value_744)
                                                            _stmt_stack[-1].append(value_745)
                                                            value_746 = _Cell(value_745)
                                                            _stmt_stack[-1].append(value_746)
                                                            value_747 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_740, value_741, value_746)
                                                        with _roots.heap.statement_context:
                                                            value_748 = local_t2p_l2089_45b0b1a2e8_723
                                                            value_749 = _Cell(value_748)
                                                            _stmt_stack[-1].append(value_749)
                                                            value_750 = _Cell("inst")
                                                            _stmt_stack[-1].append(value_750)
                                                            value_751 = local_t2p_l2040_d7a048bb7f_0.get()
                                                            _stmt_stack[-1].append(value_751)
                                                            value_752 = _Cell(value_751)
                                                            _stmt_stack[-1].append(value_752)
                                                            value_753 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_749, value_750, value_752)
                                                        with _roots.heap.statement_context:
                                                            value_754 = local_t2p_l2089_45b0b1a2e8_723
                                                            value_755 = _Cell(value_754)
                                                            _stmt_stack[-1].append(value_755)
                                                            value_756 = _Cell("continue")
                                                            _stmt_stack[-1].append(value_756)
                                                            value_757 = local_t2p_l2041_07167ea18e_1.get()
                                                            _stmt_stack[-1].append(value_757)
                                                            value_758 = _Cell(value_757)
                                                            _stmt_stack[-1].append(value_758)
                                                            value_759 = _Cell("abort")
                                                            _stmt_stack[-1].append(value_759)
                                                            value_760 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_758, value_759)
                                                            _stmt_stack[-1].append(value_760)
                                                            value_761 = _Cell(value_760)
                                                            _stmt_stack[-1].append(value_761)
                                                            value_762 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_761)
                                                            value_763 = not (value_762)
                                                            value_764 = value_763
                                                            value_765 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_764,))
                                                            _stmt_stack[-1].append(value_765)
                                                            value_766 = _Cell(value_765)
                                                            _stmt_stack[-1].append(value_766)
                                                            value_767 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_755, value_756, value_766)
                                                        value_768 = local_t2p_l2089_45b0b1a2e8_723
                                                        value_769 = value_768
                                                    value_770 = _Cell(value_769)
                                                    _stmt_stack[-1].append(value_770)
                                                    value_771 = _roots.keep(_Vector([value_770], 1))
                                                    local_t2p_l2090_40d09093cb_771 = _roots.bind(_Cell(value_771))
                                                value_773 = _roots.keep(local_t2p_l2090_40d09093cb_771)
                                                value_774 = value_773
                                            return value_774
                                        value_775 = _roots.keep(value_722())
                                        value_776 = _Cell(value_775)
                                        _stmt_stack[-1].append(value_776)
                                        value_777 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_717, value_719, value_721, value_776)
                                        _stmt_stack[-1].append(value_777)
                                        value_778 = value_777
                        else:
                            raise
                except BaseException as value_8:
                    value_7 = value_8
                if not isinstance(value_7, (_Exit, _Abort)):
                    try:
                        with _Unwinding(state, value_7):
                            pass
                    except BaseException as value_8:
                        value_7 = value_8
                if value_7 is not None:
                    raise value_7
            _stmt_stack.append([])
            try:
                value_779 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_779)
                raise _Return(value_779)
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_6756b3b3db = False
def fn____npm_cache_packages_e149b34141797f1bdf_6756b3b3db(state, local_t2p_l2091_43a546c83e_0, local_t2p_l2092_76ee652a21_1, local_t2p_l2093_ff2a4a20bf_2, local_t2p_l2094_42c33c169c_3, local_t2p_l2095_3d3e3e9249_4, local_t2p_l2096_4af9f99203_5):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_6756b3b3db"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_6756b3b3db, unit_c5fed1039dd5
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_6756b3b3db:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_6756b3b3db = True
    with state._heap.frame(state, (local_t2p_l2091_43a546c83e_0, local_t2p_l2092_76ee652a21_1, local_t2p_l2093_ff2a4a20bf_2, local_t2p_l2094_42c33c169c_3, local_t2p_l2095_3d3e3e9249_4, local_t2p_l2096_4af9f99203_5,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_7 = local_t2p_l2091_43a546c83e_0.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l2092_76ee652a21_1.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l2096_4af9f99203_5.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = local_t2p_l2093_ff2a4a20bf_2.get()
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = local_t2p_l2094_42c33c169c_3.get()
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = local_t2p_l2096_4af9f99203_5.get()
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = _Cell(0.0)
                _stmt_stack[-1].append(value_19)
                value_20 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_18, value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell(value_20)
                _stmt_stack[-1].append(value_21)
                value_22 = fn____npm_cache_packages_e149b34141797f1bdf_71fab9f2a6(state, value_8, value_10, value_12, value_14, value_16, value_21)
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_eb1f149c18 = False
def fn____npm_cache_packages_e149b34141797f1bdf_eb1f149c18(state, local_t2p_l2109_5d405c40ec_0, local_t2p_l2110_cc7109ba0f_1, local_t2p_l2111_6ade49251f_2, local_t2p_l2112_efb6af0976_3):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_eb1f149c18"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_eb1f149c18, unit_c5fed1039dd5, unit_ed7ded5195a6
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_eb1f149c18:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_npm_zod.units.v4.core.schemas_204971f2e2.functions import part_4 as unit_ed7ded5195a6
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_eb1f149c18 = True
    with state._heap.frame(state, (local_t2p_l2109_5d405c40ec_0, local_t2p_l2110_cc7109ba0f_1, local_t2p_l2111_6ade49251f_2, local_t2p_l2112_efb6af0976_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l2112_efb6af0976_3.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l2109_5d405c40ec_0.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l2110_cc7109ba0f_1.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l2112_efb6af0976_3.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(0.0)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_12, value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = local_t2p_l2112_efb6af0976_3.get()
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(1.0)
                _stmt_stack[-1].append(value_18)
                value_19 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_17, value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = unit_ed7ded5195a6.fn____npm_cache_packages_e149b34141797f1bdf_e616158c65(state, value_6, value_8, value_10, value_15, value_20)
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_2908f73270 = False
def fn____npm_cache_packages_e149b34141797f1bdf_2908f73270(state, local_t2p_l2130_58ab0aff0d_0, local_t2p_l2131_81d0144348_1, local_t2p_l2132_a3de062bdb_2, local_t2p_l2133_a1f614e70a_3):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_2908f73270"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_2908f73270, unit_c5fed1039dd5, unit_f22fe843b75e
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_2908f73270:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_npm_zod.units.v4.core.schemas_204971f2e2.functions import part_f as unit_f22fe843b75e
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_2908f73270 = True
    with state._heap.frame(state, (local_t2p_l2130_58ab0aff0d_0, local_t2p_l2131_81d0144348_1, local_t2p_l2132_a3de062bdb_2, local_t2p_l2133_a1f614e70a_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l2133_a1f614e70a_3.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l2130_58ab0aff0d_0.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l2131_81d0144348_1.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l2133_a1f614e70a_3.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(0.0)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_12, value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = local_t2p_l2133_a1f614e70a_3.get()
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(1.0)
                _stmt_stack[-1].append(value_18)
                value_19 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_17, value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = unit_f22fe843b75e.fn____npm_cache_packages_e149b34141797f1bdf_5cd7502876(state, value_6, value_8, value_10, value_15, value_20)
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_94bf5c4eb4 = False
def fn____npm_cache_packages_e149b34141797f1bdf_94bf5c4eb4(state, local_t2p_l2158_8e8c6bef3e_0, local_t2p_l2159_dafe2c5c42_1, local_t2p_l2160_492c193f66_2, local_t2p_l2161_f4c16a19cc_3):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_94bf5c4eb4"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_94bf5c4eb4, unit_571c9e1ba29a, unit_c5fed1039dd5
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_94bf5c4eb4:
        from pcc_npm_zod.units.v4.core.schemas_204971f2e2.functions import part_2 as unit_571c9e1ba29a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_94bf5c4eb4 = True
    with state._heap.frame(state, (local_t2p_l2158_8e8c6bef3e_0, local_t2p_l2159_dafe2c5c42_1, local_t2p_l2160_492c193f66_2, local_t2p_l2161_f4c16a19cc_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l2161_f4c16a19cc_3.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l2158_8e8c6bef3e_0.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l2159_dafe2c5c42_1.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l2161_f4c16a19cc_3.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(0.0)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_12, value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = local_t2p_l2161_f4c16a19cc_3.get()
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(1.0)
                _stmt_stack[-1].append(value_18)
                value_19 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_17, value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = unit_571c9e1ba29a.fn____npm_cache_packages_e149b34141797f1bdf_bc14522cb4(state, value_6, value_8, value_10, value_15, value_20)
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_d818fa5475 = False
def fn____npm_cache_packages_e149b34141797f1bdf_d818fa5475(state, local_t2p_l2306_b959f12cc5_0, local_t2p_l2307_84702502d9_1, local_t2p_l2308_5d6e7580c6_2, local_t2p_l2309_38f76ef0db_3, local_t2p_l2310_c8dde78b63_4):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_d818fa5475"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_d818fa5475, unit_0fd696333616, unit_5f1acd6a945c, unit_7b3fe7ddb961, unit_a3f5c78ce292, unit_ac73ed8aef22, unit_cf4162918c00, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f3e69b8f1871, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_d818fa5475:
        from pcc_npm_zod.units.v4.core import regexes_101d5256ec as unit_0fd696333616
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_npm_zod.units.v4.core import schemas_204971f2e2 as unit_cf4162918c00
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_d818fa5475 = True
    with state._heap.frame(state, (local_t2p_l2306_b959f12cc5_0, local_t2p_l2307_84702502d9_1, local_t2p_l2308_5d6e7580c6_2, local_t2p_l2309_38f76ef0db_3, local_t2p_l2310_c8dde78b63_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_6 = local_t2p_l2310_c8dde78b63_4.get()
                        _stmt_stack[-1].append(value_6)
                        value_7 = _Cell(value_6)
                        _stmt_stack[-1].append(value_7)
                        value_8 = _Cell("pattern")
                        _stmt_stack[-1].append(value_8)
                        value_9 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_7, value_8)
                        _stmt_stack[-1].append(value_9)
                        local_t2p_l2311_e24e86dba7_9 = value_9
                        _roots.scopes[-1].append(local_t2p_l2311_e24e86dba7_9)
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
                    value_11 = local_t2p_l2311_e24e86dba7_9
                    value_12 = value_11.tag
                    value_13 = value_12 == 0
                    value_14 = value_13
                    if not value_13:
                        value_15 = local_t2p_l2311_e24e86dba7_9
                        value_16 = value_15.tag
                        value_17 = value_16 == 1
                        value_14 = value_17
                    if value_14:
                        with _roots.heap.scope_context:
                            try:
                                value_19 = local_t2p_l2310_c8dde78b63_4.get()
                                local_t2p_l2312_39f143f72d_19 = value_19
                                _roots.scopes[-1].append(local_t2p_l2312_39f143f72d_19)
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            try:
                                value_21 = "pattern"
                                value_22 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_21,))
                                local_t2p_l2313_f76e56e56b_22 = value_22
                                _roots.scopes[-1].append(local_t2p_l2313_f76e56e56b_22)
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    value_24 = state.global____npm_cache_packages_e149b34141797f1bdf_9c2d3e7814.get()
                                    _stmt_stack[-1].append(value_24)
                                    value_25 = _Cell(value_24)
                                    _stmt_stack[-1].append(value_25)
                                    value_26 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleGetName_7e1a8f3bbb(state, value_25)
                                    _stmt_stack[-1].append(value_26)
                                    value_27 = _Cell(value_26)
                                    _stmt_stack[-1].append(value_27)
                                    value_28 = _Cell("duration")
                                    _stmt_stack[-1].append(value_28)
                                    value_29 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_27, value_28)
                                    _stmt_stack[-1].append(value_29)
                                    local_t2p_l2314_7dab02c903_29 = value_29
                                    _roots.scopes[-1].append(local_t2p_l2314_7dab02c903_29)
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
                                    value_31 = local_t2p_l2312_39f143f72d_19
                                    value_32 = _Cell(value_31)
                                    _stmt_stack[-1].append(value_32)
                                    value_33 = local_t2p_l2313_f76e56e56b_22
                                    value_34 = _Cell(value_33)
                                    _stmt_stack[-1].append(value_34)
                                    value_35 = local_t2p_l2314_7dab02c903_29
                                    value_36 = _Cell(value_35)
                                    _stmt_stack[-1].append(value_36)
                                    value_37 = _Cell(True)
                                    _stmt_stack[-1].append(value_37)
                                    value_38 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsSetKeyMode_350822____ffe83925bb(state, value_32, value_34, value_36, value_37)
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
                                value_39 = local_t2p_l2314_7dab02c903_29
                                value_40 = value_39
                            value_41 = _roots.keep(value_40)
                        value_18 = value_41
                    else:
                        value_42 = local_t2p_l2311_e24e86dba7_9
                        value_18 = value_42
                    value_43 = _roots.keep(value_18)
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
                        value_44 = state.global____npm_cache_packages_e149b34141797f1bdf_5ea312309b.get()
                        _stmt_stack[-1].append(value_44)
                        value_45 = _Cell(value_44)
                        _stmt_stack[-1].append(value_45)
                        value_46 = _Cell("$ZodStringFormat")
                        _stmt_stack[-1].append(value_46)
                        value_47 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_45, value_46)
                        _stmt_stack[-1].append(value_47)
                        local_t2p_l2315_05af16211f_47 = value_47
                        _roots.scopes[-1].append(local_t2p_l2315_05af16211f_47)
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
                        value_49 = local_t2p_l2315_05af16211f_47
                        value_50 = _Cell(value_49)
                        _stmt_stack[-1].append(value_50)
                        value_51 = "init"
                        value_52 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_51,))
                        _stmt_stack[-1].append(value_52)
                        value_53 = _Cell(value_52)
                        _stmt_stack[-1].append(value_53)
                        value_54 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_50, value_53)
                        _stmt_stack[-1].append(value_54)
                        local_t2p_l2316_c84f0e425d_54 = value_54
                        _roots.scopes[-1].append(local_t2p_l2316_c84f0e425d_54)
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
                        value_56 = local_t2p_l2315_05af16211f_47
                        value_57 = _Cell(value_56)
                        _stmt_stack[-1].append(value_57)
                        value_58 = local_t2p_l2316_c84f0e425d_54
                        value_59 = _Cell(value_58)
                        _stmt_stack[-1].append(value_59)
                        value_60 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_57, value_59)
                        _stmt_stack[-1].append(value_60)
                        local_t2p_l2317_ae34ba79f8_60 = value_60
                        _roots.scopes[-1].append(local_t2p_l2317_ae34ba79f8_60)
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
                    value_62 = local_t2p_l2317_ae34ba79f8_60
                    value_63 = _Cell(value_62)
                    _stmt_stack[-1].append(value_63)
                    value_64 = local_t2p_l2315_05af16211f_47
                    value_65 = _Cell(value_64)
                    _stmt_stack[-1].append(value_65)
                    value_66 = local_t2p_l2316_c84f0e425d_54
                    value_67 = _Cell(value_66)
                    _stmt_stack[-1].append(value_67)
                    with _roots.heap.scope_context:
                        try:
                            value_68 = local_t2p_l2309_38f76ef0db_3.get()
                            value_69 = _Cell(value_68)
                            value_70 = local_t2p_l2310_c8dde78b63_4.get()
                            value_71 = _Cell(value_70)
                            value_72 = _Vector([value_69, value_71], 2)
                            local_t2p_l2318_98d28950ba_72 = _roots.bind(_Cell(value_72))
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_74 = _roots.keep(local_t2p_l2318_98d28950ba_72)
                        value_75 = value_74
                    value_76 = _Cell(value_75)
                    _stmt_stack[-1].append(value_76)
                    value_77 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_63, value_65, value_67, value_76)
                    _stmt_stack[-1].append(value_77)
                    value_78 = value_77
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_dd5e5025ec = False
def fn____npm_cache_packages_e149b34141797f1bdf_dd5e5025ec(state, local_t2p_l2403_13502bb314_0, local_t2p_l2404_3c43f612dd_1, local_t2p_l2405_4b627aeded_2, local_t2p_l2406_fa14c38769_3, local_t2p_l2407_7f7a6a023f_4):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_dd5e5025ec"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_dd5e5025ec, unit_0fd696333616, unit_5f1acd6a945c, unit_7b3fe7ddb961, unit_a3f5c78ce292, unit_ac73ed8aef22, unit_cf4162918c00, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f3e69b8f1871, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_dd5e5025ec:
        from pcc_npm_zod.units.v4.core import regexes_101d5256ec as unit_0fd696333616
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_npm_zod.units.v4.core import schemas_204971f2e2 as unit_cf4162918c00
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_dd5e5025ec = True
    with state._heap.frame(state, (local_t2p_l2403_13502bb314_0, local_t2p_l2404_3c43f612dd_1, local_t2p_l2405_4b627aeded_2, local_t2p_l2406_fa14c38769_3, local_t2p_l2407_7f7a6a023f_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_6 = local_t2p_l2407_7f7a6a023f_4.get()
                        _stmt_stack[-1].append(value_6)
                        value_7 = _Cell(value_6)
                        _stmt_stack[-1].append(value_7)
                        value_8 = _Cell("pattern")
                        _stmt_stack[-1].append(value_8)
                        value_9 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_7, value_8)
                        _stmt_stack[-1].append(value_9)
                        local_t2p_l2408_d4fd08d81c_9 = value_9
                        _roots.scopes[-1].append(local_t2p_l2408_d4fd08d81c_9)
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
                    value_11 = local_t2p_l2408_d4fd08d81c_9
                    value_12 = value_11.tag
                    value_13 = value_12 == 0
                    value_14 = value_13
                    if not value_13:
                        value_15 = local_t2p_l2408_d4fd08d81c_9
                        value_16 = value_15.tag
                        value_17 = value_16 == 1
                        value_14 = value_17
                    if value_14:
                        with _roots.heap.scope_context:
                            try:
                                value_19 = local_t2p_l2407_7f7a6a023f_4.get()
                                local_t2p_l2409_3809eed3a7_19 = value_19
                                _roots.scopes[-1].append(local_t2p_l2409_3809eed3a7_19)
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            try:
                                value_21 = "pattern"
                                value_22 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_21,))
                                local_t2p_l2410_073e2042a6_22 = value_22
                                _roots.scopes[-1].append(local_t2p_l2410_073e2042a6_22)
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    value_24 = state.global____npm_cache_packages_e149b34141797f1bdf_9c2d3e7814.get()
                                    _stmt_stack[-1].append(value_24)
                                    value_25 = _Cell(value_24)
                                    _stmt_stack[-1].append(value_25)
                                    value_26 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleGetName_7e1a8f3bbb(state, value_25)
                                    _stmt_stack[-1].append(value_26)
                                    value_27 = _Cell(value_26)
                                    _stmt_stack[-1].append(value_27)
                                    value_28 = _Cell("cidrv4")
                                    _stmt_stack[-1].append(value_28)
                                    value_29 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_27, value_28)
                                    _stmt_stack[-1].append(value_29)
                                    local_t2p_l2411_6b69dab564_29 = value_29
                                    _roots.scopes[-1].append(local_t2p_l2411_6b69dab564_29)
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
                                    value_31 = local_t2p_l2409_3809eed3a7_19
                                    value_32 = _Cell(value_31)
                                    _stmt_stack[-1].append(value_32)
                                    value_33 = local_t2p_l2410_073e2042a6_22
                                    value_34 = _Cell(value_33)
                                    _stmt_stack[-1].append(value_34)
                                    value_35 = local_t2p_l2411_6b69dab564_29
                                    value_36 = _Cell(value_35)
                                    _stmt_stack[-1].append(value_36)
                                    value_37 = _Cell(True)
                                    _stmt_stack[-1].append(value_37)
                                    value_38 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsSetKeyMode_350822____ffe83925bb(state, value_32, value_34, value_36, value_37)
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
                                value_39 = local_t2p_l2411_6b69dab564_29
                                value_40 = value_39
                            value_41 = _roots.keep(value_40)
                        value_18 = value_41
                    else:
                        value_42 = local_t2p_l2408_d4fd08d81c_9
                        value_18 = value_42
                    value_43 = _roots.keep(value_18)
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
                        value_44 = state.global____npm_cache_packages_e149b34141797f1bdf_5ea312309b.get()
                        _stmt_stack[-1].append(value_44)
                        value_45 = _Cell(value_44)
                        _stmt_stack[-1].append(value_45)
                        value_46 = _Cell("$ZodStringFormat")
                        _stmt_stack[-1].append(value_46)
                        value_47 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_45, value_46)
                        _stmt_stack[-1].append(value_47)
                        local_t2p_l2412_688feffcb4_47 = value_47
                        _roots.scopes[-1].append(local_t2p_l2412_688feffcb4_47)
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
                        value_49 = local_t2p_l2412_688feffcb4_47
                        value_50 = _Cell(value_49)
                        _stmt_stack[-1].append(value_50)
                        value_51 = "init"
                        value_52 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_51,))
                        _stmt_stack[-1].append(value_52)
                        value_53 = _Cell(value_52)
                        _stmt_stack[-1].append(value_53)
                        value_54 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_50, value_53)
                        _stmt_stack[-1].append(value_54)
                        local_t2p_l2413_9752f6d49a_54 = value_54
                        _roots.scopes[-1].append(local_t2p_l2413_9752f6d49a_54)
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
                        value_56 = local_t2p_l2412_688feffcb4_47
                        value_57 = _Cell(value_56)
                        _stmt_stack[-1].append(value_57)
                        value_58 = local_t2p_l2413_9752f6d49a_54
                        value_59 = _Cell(value_58)
                        _stmt_stack[-1].append(value_59)
                        value_60 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_57, value_59)
                        _stmt_stack[-1].append(value_60)
                        local_t2p_l2414_3b0b36a685_60 = value_60
                        _roots.scopes[-1].append(local_t2p_l2414_3b0b36a685_60)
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
                    value_62 = local_t2p_l2414_3b0b36a685_60
                    value_63 = _Cell(value_62)
                    _stmt_stack[-1].append(value_63)
                    value_64 = local_t2p_l2412_688feffcb4_47
                    value_65 = _Cell(value_64)
                    _stmt_stack[-1].append(value_65)
                    value_66 = local_t2p_l2413_9752f6d49a_54
                    value_67 = _Cell(value_66)
                    _stmt_stack[-1].append(value_67)
                    with _roots.heap.scope_context:
                        try:
                            value_68 = local_t2p_l2406_fa14c38769_3.get()
                            value_69 = _Cell(value_68)
                            value_70 = local_t2p_l2407_7f7a6a023f_4.get()
                            value_71 = _Cell(value_70)
                            value_72 = _Vector([value_69, value_71], 2)
                            local_t2p_l2415_94af04defd_72 = _roots.bind(_Cell(value_72))
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_74 = _roots.keep(local_t2p_l2415_94af04defd_72)
                        value_75 = value_74
                    value_76 = _Cell(value_75)
                    _stmt_stack[-1].append(value_76)
                    value_77 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_63, value_65, value_67, value_76)
                    _stmt_stack[-1].append(value_77)
                    value_78 = value_77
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_312554776f = False
def fn____npm_cache_packages_e149b34141797f1bdf_312554776f(state, local_t2p_l2478_b2fda79303_0, local_t2p_l2479_deeb509f92_1, local_t2p_l2480_39ca7350e3_2, local_t2p_l2481_fb58b9ced0_3, local_t2p_l2482_0eba94ae0f_4, local_t2p_l2483_0218ec63cd_5):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_312554776f"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_312554776f, unit_15117e683c2d, unit_c5fed1039dd5
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_312554776f:
        from pcc_npm_zod.units.v4.core.schemas_204971f2e2.functions import part_0 as unit_15117e683c2d
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_312554776f = True
    with state._heap.frame(state, (local_t2p_l2478_b2fda79303_0, local_t2p_l2479_deeb509f92_1, local_t2p_l2480_39ca7350e3_2, local_t2p_l2481_fb58b9ced0_3, local_t2p_l2482_0eba94ae0f_4, local_t2p_l2483_0218ec63cd_5,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_7 = local_t2p_l2478_b2fda79303_0.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l2479_deeb509f92_1.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l2483_0218ec63cd_5.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = local_t2p_l2480_39ca7350e3_2.get()
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = local_t2p_l2481_fb58b9ced0_3.get()
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = local_t2p_l2483_0218ec63cd_5.get()
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = _Cell(0.0)
                _stmt_stack[-1].append(value_19)
                value_20 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_18, value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell(value_20)
                _stmt_stack[-1].append(value_21)
                value_22 = unit_15117e683c2d.fn____npm_cache_packages_e149b34141797f1bdf_072e219176(state, value_8, value_10, value_12, value_14, value_16, value_21)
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_eae1920e8f = False
def fn____npm_cache_packages_e149b34141797f1bdf_eae1920e8f(state, local_t2p_l2579_b61526281f_0, local_t2p_l2580_19b44a1460_1, local_t2p_l2581_f154437e68_2, local_t2p_l2582_efe31122bf_3, local_t2p_l2583_dabd083a48_4, local_t2p_l2584_b154e8de5a_5):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_eae1920e8f"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_eae1920e8f, unit_2128f912f635, unit_232313f05355, unit_3d0c4d3b503e, unit_8bbb157562b1, unit_978244ecfe9e, unit_a3f5c78ce292, unit_ac73ed8aef22, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f3e69b8f1871
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_eae1920e8f:
        from pcc_npm_zod.units.v4.core.schemas_204971f2e2.functions import part_c as unit_2128f912f635
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_eae1920e8f = True
    with state._heap.frame(state, (local_t2p_l2579_b61526281f_0, local_t2p_l2580_19b44a1460_1, local_t2p_l2581_f154437e68_2, local_t2p_l2582_efe31122bf_3, local_t2p_l2583_dabd083a48_4, local_t2p_l2584_b154e8de5a_5,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_7 = _Cell("___npm_cache_packages_e149b34141797f1bdf7181e56e30667a353ec3e85b0e7585c78692f24071ee73c11dc3b64aa3dba401bcb276dd83e5ec7b8a5179f47df2182316020c088fd484_package_v4_core_schemas_js:20746")
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell("isValidCreditCard")
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(1.0)
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell("function isValidCreditCard(input) {\n    if (!regexes.creditCard.test(input))\n        return false;\n    return isLuhnAlgo(input.replace(CC_SANITIZE, \"\"));\n}")
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(True)
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(True)
                _stmt_stack[-1].append(value_12)
                def value_13():
                    def invoke(argument0, argument1, argument2, argument3):
                        return unit_2128f912f635.fn____npm_cache_packages_e149b34141797f1bdf_e5981fe557(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                    def clone():
                        return value_13()
                    return _Function(unit_2128f912f635.fn____npm_cache_packages_e149b34141797f1bdf_e5981fe557, invoke, clone, state._function_code(unit_2128f912f635.fn____npm_cache_packages_e149b34141797f1bdf_e5981fe557), (state, ))
                value_14 = _roots.keep(value_13())
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_a11e3bfdc4(state, value_7, value_8, value_9, value_10, value_11, value_12, value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_18)
                value_19 = _Cell(value_18)
                _stmt_stack[-1].append(value_19)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_20 = local_t2p_l2584_b154e8de5a_5.get()
                        _stmt_stack[-1].append(value_20)
                        value_21 = _Cell(value_20)
                        _stmt_stack[-1].append(value_21)
                        value_22 = _Cell("value")
                        _stmt_stack[-1].append(value_22)
                        value_23 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_21, value_22)
                        _stmt_stack[-1].append(value_23)
                        value_24 = _Cell(value_23)
                        _stmt_stack[-1].append(value_24)
                        value_25 = _roots.keep(_Vector([value_24], 1))
                        local_t2p_l2585_fc2b3daa9a_25 = _roots.bind(_Cell(value_25))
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
                    value_27 = _roots.keep(local_t2p_l2585_fc2b3daa9a_25)
                    value_28 = value_27
                value_29 = _Cell(value_28)
                _stmt_stack[-1].append(value_29)
                value_30 = _Cell("isValidCreditCard")
                _stmt_stack[-1].append(value_30)
                value_31 = _Cell(True)
                _stmt_stack[-1].append(value_31)
                value_32 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_17, value_19, value_29, value_30, value_31)
                _stmt_stack[-1].append(value_32)
                value_33 = _Cell(value_32)
                _stmt_stack[-1].append(value_33)
                value_34 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_33)
                if value_34:
                    try:
                        value_35 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                        _roots.operands[0].append(value_35)
                        return value_35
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
                    _stmt_stack.append([])
                    try:
                        value_36 = local_t2p_l2584_b154e8de5a_5.get()
                        _stmt_stack[-1].append(value_36)
                        value_37 = _Cell(value_36)
                        _stmt_stack[-1].append(value_37)
                        value_38 = _Cell("issues")
                        _stmt_stack[-1].append(value_38)
                        value_39 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_37, value_38)
                        _stmt_stack[-1].append(value_39)
                        local_t2p_l2586_cf1c9b0c7a_39 = value_39
                        _roots.scopes[-1].append(local_t2p_l2586_cf1c9b0c7a_39)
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
                        value_41 = local_t2p_l2586_cf1c9b0c7a_39
                        value_42 = _Cell(value_41)
                        _stmt_stack[-1].append(value_42)
                        value_43 = "push"
                        value_44 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_43,))
                        _stmt_stack[-1].append(value_44)
                        value_45 = _Cell(value_44)
                        _stmt_stack[-1].append(value_45)
                        value_46 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_42, value_45)
                        _stmt_stack[-1].append(value_46)
                        local_t2p_l2587_8e0a1c6a47_46 = value_46
                        _roots.scopes[-1].append(local_t2p_l2587_8e0a1c6a47_46)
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
                        value_48 = local_t2p_l2586_cf1c9b0c7a_39
                        value_49 = _Cell(value_48)
                        _stmt_stack[-1].append(value_49)
                        value_50 = local_t2p_l2587_8e0a1c6a47_46
                        value_51 = _Cell(value_50)
                        _stmt_stack[-1].append(value_51)
                        value_52 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_49, value_51)
                        _stmt_stack[-1].append(value_52)
                        local_t2p_l2588_fa62c119a8_52 = value_52
                        _roots.scopes[-1].append(local_t2p_l2588_fa62c119a8_52)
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
                    value_54 = local_t2p_l2588_fa62c119a8_52
                    value_55 = _Cell(value_54)
                    _stmt_stack[-1].append(value_55)
                    value_56 = local_t2p_l2586_cf1c9b0c7a_39
                    value_57 = _Cell(value_56)
                    _stmt_stack[-1].append(value_57)
                    value_58 = local_t2p_l2587_8e0a1c6a47_46
                    value_59 = _Cell(value_58)
                    _stmt_stack[-1].append(value_59)
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    value_60 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsObjectNew_20922____a57459e7b5(state)
                                    _stmt_stack[-1].append(value_60)
                                    local_t2p_l2589_df2f43f6e6_60 = value_60
                                    _roots.scopes[-1].append(local_t2p_l2589_df2f43f6e6_60)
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
                                    value_62 = local_t2p_l2589_df2f43f6e6_60
                                    value_63 = _Cell(value_62)
                                    _stmt_stack[-1].append(value_63)
                                    value_64 = _Cell("code")
                                    _stmt_stack[-1].append(value_64)
                                    value_65 = "invalid_format"
                                    value_66 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_65,))
                                    _stmt_stack[-1].append(value_66)
                                    value_67 = _Cell(value_66)
                                    _stmt_stack[-1].append(value_67)
                                    value_68 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_63, value_64, value_67)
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
                                    value_69 = local_t2p_l2589_df2f43f6e6_60
                                    value_70 = _Cell(value_69)
                                    _stmt_stack[-1].append(value_70)
                                    value_71 = _Cell("format")
                                    _stmt_stack[-1].append(value_71)
                                    value_72 = "credit_card"
                                    value_73 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_72,))
                                    _stmt_stack[-1].append(value_73)
                                    value_74 = _Cell(value_73)
                                    _stmt_stack[-1].append(value_74)
                                    value_75 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_70, value_71, value_74)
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
                                    value_76 = local_t2p_l2589_df2f43f6e6_60
                                    value_77 = _Cell(value_76)
                                    _stmt_stack[-1].append(value_77)
                                    value_78 = _Cell("input")
                                    _stmt_stack[-1].append(value_78)
                                    value_79 = local_t2p_l2584_b154e8de5a_5.get()
                                    _stmt_stack[-1].append(value_79)
                                    value_80 = _Cell(value_79)
                                    _stmt_stack[-1].append(value_80)
                                    value_81 = _Cell("value")
                                    _stmt_stack[-1].append(value_81)
                                    value_82 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_80, value_81)
                                    _stmt_stack[-1].append(value_82)
                                    value_83 = _Cell(value_82)
                                    _stmt_stack[-1].append(value_83)
                                    value_84 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_77, value_78, value_83)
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
                                    value_85 = local_t2p_l2589_df2f43f6e6_60
                                    value_86 = _Cell(value_85)
                                    _stmt_stack[-1].append(value_86)
                                    value_87 = _Cell("inst")
                                    _stmt_stack[-1].append(value_87)
                                    value_88 = local_t2p_l2579_b61526281f_0.get()
                                    _stmt_stack[-1].append(value_88)
                                    value_89 = _Cell(value_88)
                                    _stmt_stack[-1].append(value_89)
                                    value_90 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_86, value_87, value_89)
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
                                    value_91 = local_t2p_l2589_df2f43f6e6_60
                                    value_92 = _Cell(value_91)
                                    _stmt_stack[-1].append(value_92)
                                    value_93 = _Cell("continue")
                                    _stmt_stack[-1].append(value_93)
                                    value_94 = local_t2p_l2580_19b44a1460_1.get()
                                    _stmt_stack[-1].append(value_94)
                                    value_95 = _Cell(value_94)
                                    _stmt_stack[-1].append(value_95)
                                    value_96 = _Cell("abort")
                                    _stmt_stack[-1].append(value_96)
                                    value_97 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_95, value_96)
                                    _stmt_stack[-1].append(value_97)
                                    value_98 = _Cell(value_97)
                                    _stmt_stack[-1].append(value_98)
                                    value_99 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_98)
                                    value_100 = not (value_99)
                                    value_101 = value_100
                                    value_102 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_101,))
                                    _stmt_stack[-1].append(value_102)
                                    value_103 = _Cell(value_102)
                                    _stmt_stack[-1].append(value_103)
                                    value_104 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_92, value_93, value_103)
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
                                value_105 = local_t2p_l2589_df2f43f6e6_60
                                value_106 = value_105
                            value_107 = _Cell(value_106)
                            _stmt_stack[-1].append(value_107)
                            value_108 = _roots.keep(_Vector([value_107], 1))
                            local_t2p_l2590_bb4a26d32c_108 = _roots.bind(_Cell(value_108))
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
                        value_110 = _roots.keep(local_t2p_l2590_bb4a26d32c_108)
                        value_111 = value_110
                    value_112 = _Cell(value_111)
                    _stmt_stack[-1].append(value_112)
                    value_113 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_55, value_57, value_59, value_112)
                    _stmt_stack[-1].append(value_113)
                    value_114 = value_113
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
                value_115 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _roots.operands[0].append(value_115)
                return value_115
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_ee5164d90b = False
def fn____npm_cache_packages_e149b34141797f1bdf_ee5164d90b(state, local_t2p_l2597_9d3a32059e_0, local_t2p_l2598_5110a52ad7_1, local_t2p_l2599_945dfb595f_2, local_t2p_l2600_2d595c7e9d_3, local_t2p_l2601_3d6a60b0eb_4):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_ee5164d90b"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_ee5164d90b, unit_0fd696333616, unit_31a6101285ef, unit_4d89f1d7a209, unit_5f1acd6a945c, unit_7b3fe7ddb961, unit_a3f5c78ce292, unit_ac73ed8aef22, unit_cf4162918c00, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f3e69b8f1871, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_ee5164d90b:
        from pcc_npm_zod.units.v4.core import regexes_101d5256ec as unit_0fd696333616
        from pcc_npm_zod.units.v4.core.schemas_204971f2e2.functions import part_e as unit_31a6101285ef
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_npm_zod.units.v4.core import schemas_204971f2e2 as unit_cf4162918c00
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_ee5164d90b = True
    with state._heap.frame(state, (local_t2p_l2597_9d3a32059e_0, local_t2p_l2598_5110a52ad7_1, local_t2p_l2599_945dfb595f_2, local_t2p_l2600_2d595c7e9d_3, local_t2p_l2601_3d6a60b0eb_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_6 = local_t2p_l2601_3d6a60b0eb_4.get()
                        _stmt_stack[-1].append(value_6)
                        value_7 = _Cell(value_6)
                        _stmt_stack[-1].append(value_7)
                        value_8 = _Cell("pattern")
                        _stmt_stack[-1].append(value_8)
                        value_9 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_7, value_8)
                        _stmt_stack[-1].append(value_9)
                        local_t2p_l2602_68ee85f8b3_9 = value_9
                        _roots.scopes[-1].append(local_t2p_l2602_68ee85f8b3_9)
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
                    value_11 = local_t2p_l2602_68ee85f8b3_9
                    value_12 = value_11.tag
                    value_13 = value_12 == 0
                    value_14 = value_13
                    if not value_13:
                        value_15 = local_t2p_l2602_68ee85f8b3_9
                        value_16 = value_15.tag
                        value_17 = value_16 == 1
                        value_14 = value_17
                    if value_14:
                        with _roots.heap.scope_context:
                            try:
                                value_19 = local_t2p_l2601_3d6a60b0eb_4.get()
                                local_t2p_l2603_084089738a_19 = value_19
                                _roots.scopes[-1].append(local_t2p_l2603_084089738a_19)
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            try:
                                value_21 = "pattern"
                                value_22 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_21,))
                                local_t2p_l2604_3f0dd93e69_22 = value_22
                                _roots.scopes[-1].append(local_t2p_l2604_3f0dd93e69_22)
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    value_24 = state.global____npm_cache_packages_e149b34141797f1bdf_9c2d3e7814.get()
                                    _stmt_stack[-1].append(value_24)
                                    value_25 = _Cell(value_24)
                                    _stmt_stack[-1].append(value_25)
                                    value_26 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleGetName_7e1a8f3bbb(state, value_25)
                                    _stmt_stack[-1].append(value_26)
                                    value_27 = _Cell(value_26)
                                    _stmt_stack[-1].append(value_27)
                                    value_28 = _Cell("creditCard")
                                    _stmt_stack[-1].append(value_28)
                                    value_29 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_27, value_28)
                                    _stmt_stack[-1].append(value_29)
                                    local_t2p_l2605_62ffa0b13a_29 = value_29
                                    _roots.scopes[-1].append(local_t2p_l2605_62ffa0b13a_29)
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
                                    value_31 = local_t2p_l2603_084089738a_19
                                    value_32 = _Cell(value_31)
                                    _stmt_stack[-1].append(value_32)
                                    value_33 = local_t2p_l2604_3f0dd93e69_22
                                    value_34 = _Cell(value_33)
                                    _stmt_stack[-1].append(value_34)
                                    value_35 = local_t2p_l2605_62ffa0b13a_29
                                    value_36 = _Cell(value_35)
                                    _stmt_stack[-1].append(value_36)
                                    value_37 = _Cell(True)
                                    _stmt_stack[-1].append(value_37)
                                    value_38 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsSetKeyMode_350822____ffe83925bb(state, value_32, value_34, value_36, value_37)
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
                                value_39 = local_t2p_l2605_62ffa0b13a_29
                                value_40 = value_39
                            value_41 = _roots.keep(value_40)
                        value_18 = value_41
                    else:
                        value_42 = local_t2p_l2602_68ee85f8b3_9
                        value_18 = value_42
                    value_43 = _roots.keep(value_18)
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
                        value_44 = state.global____npm_cache_packages_e149b34141797f1bdf_5ea312309b.get()
                        _stmt_stack[-1].append(value_44)
                        value_45 = _Cell(value_44)
                        _stmt_stack[-1].append(value_45)
                        value_46 = _Cell("$ZodStringFormat")
                        _stmt_stack[-1].append(value_46)
                        value_47 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_45, value_46)
                        _stmt_stack[-1].append(value_47)
                        local_t2p_l2606_482246a2f6_47 = value_47
                        _roots.scopes[-1].append(local_t2p_l2606_482246a2f6_47)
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
                        value_49 = local_t2p_l2606_482246a2f6_47
                        value_50 = _Cell(value_49)
                        _stmt_stack[-1].append(value_50)
                        value_51 = "init"
                        value_52 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_51,))
                        _stmt_stack[-1].append(value_52)
                        value_53 = _Cell(value_52)
                        _stmt_stack[-1].append(value_53)
                        value_54 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_50, value_53)
                        _stmt_stack[-1].append(value_54)
                        local_t2p_l2607_9cdcf8c05f_54 = value_54
                        _roots.scopes[-1].append(local_t2p_l2607_9cdcf8c05f_54)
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
                        value_56 = local_t2p_l2606_482246a2f6_47
                        value_57 = _Cell(value_56)
                        _stmt_stack[-1].append(value_57)
                        value_58 = local_t2p_l2607_9cdcf8c05f_54
                        value_59 = _Cell(value_58)
                        _stmt_stack[-1].append(value_59)
                        value_60 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_57, value_59)
                        _stmt_stack[-1].append(value_60)
                        local_t2p_l2608_4d9e846211_60 = value_60
                        _roots.scopes[-1].append(local_t2p_l2608_4d9e846211_60)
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
                    value_62 = local_t2p_l2608_4d9e846211_60
                    value_63 = _Cell(value_62)
                    _stmt_stack[-1].append(value_63)
                    value_64 = local_t2p_l2606_482246a2f6_47
                    value_65 = _Cell(value_64)
                    _stmt_stack[-1].append(value_65)
                    value_66 = local_t2p_l2607_9cdcf8c05f_54
                    value_67 = _Cell(value_66)
                    _stmt_stack[-1].append(value_67)
                    with _roots.heap.scope_context:
                        try:
                            value_68 = local_t2p_l2600_2d595c7e9d_3.get()
                            value_69 = _Cell(value_68)
                            value_70 = local_t2p_l2601_3d6a60b0eb_4.get()
                            value_71 = _Cell(value_70)
                            value_72 = _Vector([value_69, value_71], 2)
                            local_t2p_l2609_de61bbf02c_72 = _roots.bind(_Cell(value_72))
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_74 = _roots.keep(local_t2p_l2609_de61bbf02c_72)
                        value_75 = value_74
                    value_76 = _Cell(value_75)
                    _stmt_stack[-1].append(value_76)
                    value_77 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_63, value_65, value_67, value_76)
                    _stmt_stack[-1].append(value_77)
                    value_78 = value_77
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
                        value_79 = local_t2p_l2600_2d595c7e9d_3.get()
                        _stmt_stack[-1].append(value_79)
                        value_80 = _Cell(value_79)
                        _stmt_stack[-1].append(value_80)
                        value_81 = _Cell("_zod")
                        _stmt_stack[-1].append(value_81)
                        value_82 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_80, value_81)
                        _stmt_stack[-1].append(value_82)
                        local_t2p_l2610_fca7191765_82 = value_82
                        _roots.scopes[-1].append(local_t2p_l2610_fca7191765_82)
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
                        value_84 = "check"
                        value_85 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_84,))
                        local_t2p_l2611_006dd8deff_85 = value_85
                        _roots.scopes[-1].append(local_t2p_l2611_006dd8deff_85)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_87 = _Cell("")
                            _stmt_stack[-1].append(value_87)
                            value_88 = _Cell(1.0)
                            _stmt_stack[-1].append(value_88)
                            value_89 = _Cell("(payload) => {\n        if (isValidCreditCard(payload.value))\n            return;\n        payload.issues.push({\n            code: \"invalid_format\",\n            format: \"credit_card\",\n            input: payload.value,\n            inst,\n            continue: !def.abort,\n        });\n    }")
                            _stmt_stack[-1].append(value_89)
                            value_90 = _Cell(False)
                            _stmt_stack[-1].append(value_90)
                            value_91 = _Cell(True)
                            _stmt_stack[-1].append(value_91)
                            value_92 = local_t2p_l2600_2d595c7e9d_3.get()
                            _stmt_stack[-1].append(value_92)
                            value_93 = _Cell(value_92)
                            _stmt_stack[-1].append(value_93)
                            value_94 = local_t2p_l2601_3d6a60b0eb_4.get()
                            _stmt_stack[-1].append(value_94)
                            value_95 = _Cell(value_94)
                            _stmt_stack[-1].append(value_95)
                            def value_96(capture0, capture1):
                                def invoke(argument2, argument3, argument4, argument5):
                                    return unit_31a6101285ef.fn____npm_cache_packages_e149b34141797f1bdf_f85237da1d(state, capture0, capture1, _Cell(argument2), _Cell(argument3), _Cell(argument4), _Cell(argument5))
                                def clone():
                                    value_97 = capture0.get()
                                    value_98 = _storage._copy_e18b50ad06c684(value_97, True)
                                    value_99 = _Cell(value_98)
                                    value_100 = capture1.get()
                                    value_101 = _storage._copy_e18b50ad06c684(value_100, True)
                                    value_102 = _Cell(value_101)
                                    return value_96(value_99, value_102)
                                return _Function(unit_31a6101285ef.fn____npm_cache_packages_e149b34141797f1bdf_f85237da1d, invoke, clone, state._function_code(unit_31a6101285ef.fn____npm_cache_packages_e149b34141797f1bdf_f85237da1d), (state, capture0, capture1,))
                            value_103 = _roots.keep(value_96(value_93, value_95))
                            value_104 = _Cell(value_103)
                            _stmt_stack[-1].append(value_104)
                            value_105 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSourceCallable_69742____9385e20999(state, value_87, value_88, value_89, value_90, value_91, value_104)
                            _stmt_stack[-1].append(value_105)
                            local_t2p_l2612_d68874409b_105 = value_105
                            _roots.scopes[-1].append(local_t2p_l2612_d68874409b_105)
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
                            value_107 = local_t2p_l2610_fca7191765_82
                            value_108 = _Cell(value_107)
                            _stmt_stack[-1].append(value_108)
                            value_109 = local_t2p_l2611_006dd8deff_85
                            value_110 = _Cell(value_109)
                            _stmt_stack[-1].append(value_110)
                            value_111 = local_t2p_l2612_d68874409b_105
                            value_112 = _Cell(value_111)
                            _stmt_stack[-1].append(value_112)
                            value_113 = _Cell(True)
                            _stmt_stack[-1].append(value_113)
                            value_114 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsSetKeyMode_350822____ffe83925bb(state, value_108, value_110, value_112, value_113)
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
                        value_115 = local_t2p_l2612_d68874409b_105
                        value_116 = value_115
                    value_117 = _roots.keep(value_116)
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
                value_118 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _roots.operands[0].append(value_118)
                return value_118
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_8c057f6b09 = False
def fn____npm_cache_packages_e149b34141797f1bdf_8c057f6b09(state, local_t2p_l2621_c967de8961_0, local_t2p_l2622_3b5bba7ef5_1, local_t2p_l2623_4d66d539eb_2, local_t2p_l2624_5b39513ebe_3):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_8c057f6b09"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_8c057f6b09, unit_af5bb352bec5, unit_c5fed1039dd5
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_8c057f6b09:
        from pcc_npm_zod.units.v4.core.schemas_204971f2e2.functions import part_6 as unit_af5bb352bec5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_8c057f6b09 = True
    with state._heap.frame(state, (local_t2p_l2621_c967de8961_0, local_t2p_l2622_3b5bba7ef5_1, local_t2p_l2623_4d66d539eb_2, local_t2p_l2624_5b39513ebe_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l2622_3b5bba7ef5_1.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l2624_5b39513ebe_3.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l2621_c967de8961_0.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l2624_5b39513ebe_3.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(0.0)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_12, value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = unit_af5bb352bec5.fn____npm_cache_packages_e149b34141797f1bdf_93bbad8180(state, value_6, value_8, value_10, value_15)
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_ddc1113487 = False
def fn____npm_cache_packages_e149b34141797f1bdf_ddc1113487(state, local_t2p_l2734_635ad4ada6_0, local_t2p_l2735_c034ba3038_1, local_t2p_l2736_cb9a03fa13_2, local_t2p_l2737_844783ef6a_3):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_ddc1113487"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_ddc1113487, unit_af5bb352bec5, unit_c5fed1039dd5
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_ddc1113487:
        from pcc_npm_zod.units.v4.core.schemas_204971f2e2.functions import part_6 as unit_af5bb352bec5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_ddc1113487 = True
    with state._heap.frame(state, (local_t2p_l2734_635ad4ada6_0, local_t2p_l2735_c034ba3038_1, local_t2p_l2736_cb9a03fa13_2, local_t2p_l2737_844783ef6a_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l2737_844783ef6a_3.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l2734_635ad4ada6_0.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l2735_c034ba3038_1.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l2737_844783ef6a_3.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(0.0)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_12, value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = local_t2p_l2737_844783ef6a_3.get()
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(1.0)
                _stmt_stack[-1].append(value_18)
                value_19 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_17, value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = unit_af5bb352bec5.fn____npm_cache_packages_e149b34141797f1bdf_98b303ad36(state, value_6, value_8, value_10, value_15, value_20)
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_e3c6ba6a15 = False
def fn____npm_cache_packages_e149b34141797f1bdf_e3c6ba6a15(state, local_t2p_l3032_3e7ef5a2b5_0, local_t2p_l3033_914104506e_1, local_t2p_l3034_9f4bb6f805_2, local_t2p_l3035_32874fe6b3_3):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_e3c6ba6a15"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_e3c6ba6a15, unit_4232b63ffcb1, unit_c5fed1039dd5
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_e3c6ba6a15:
        from pcc_npm_zod.units.v4.core.schemas_204971f2e2.functions import part_b as unit_4232b63ffcb1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_e3c6ba6a15 = True
    with state._heap.frame(state, (local_t2p_l3032_3e7ef5a2b5_0, local_t2p_l3033_914104506e_1, local_t2p_l3034_9f4bb6f805_2, local_t2p_l3035_32874fe6b3_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l3035_32874fe6b3_3.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l3032_3e7ef5a2b5_0.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l3033_914104506e_1.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l3035_32874fe6b3_3.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(0.0)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_12, value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = local_t2p_l3035_32874fe6b3_3.get()
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(1.0)
                _stmt_stack[-1].append(value_18)
                value_19 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_17, value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = unit_4232b63ffcb1.fn____npm_cache_packages_e149b34141797f1bdf_fc9b382ad1(state, value_6, value_8, value_10, value_15, value_20)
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_46f42a51ad = False
def fn____npm_cache_packages_e149b34141797f1bdf_46f42a51ad(state, local_t2p_l3084_f685f97cf2_0, local_t2p_l3085_63f9d12ae0_1, local_t2p_l3086_892418af40_2, local_t2p_l3087_7b0a48139a_3, local_t2p_l3088_7b8e00f3dc_4, local_t2p_l3089_6c67b09c7d_5):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_46f42a51ad"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_46f42a51ad, unit_3d0c4d3b503e, unit_a3f5c78ce292, unit_ac73ed8aef22, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f3e69b8f1871
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_46f42a51ad:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_46f42a51ad = True
    with state._heap.frame(state, (local_t2p_l3084_f685f97cf2_0, local_t2p_l3085_63f9d12ae0_1, local_t2p_l3086_892418af40_2, local_t2p_l3087_7b0a48139a_3, local_t2p_l3088_7b8e00f3dc_4, local_t2p_l3089_6c67b09c7d_5,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_7 = local_t2p_l3088_7b8e00f3dc_4.get()
                        _stmt_stack[-1].append(value_7)
                        value_8 = _Cell(value_7)
                        _stmt_stack[-1].append(value_8)
                        value_9 = _Cell("issues")
                        _stmt_stack[-1].append(value_9)
                        value_10 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_8, value_9)
                        _stmt_stack[-1].append(value_10)
                        local_t2p_l3090_17efc0000e_10 = value_10
                        _roots.scopes[-1].append(local_t2p_l3090_17efc0000e_10)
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
                        value_12 = local_t2p_l3090_17efc0000e_10
                        value_13 = _Cell(value_12)
                        _stmt_stack[-1].append(value_13)
                        value_14 = "push"
                        value_15 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_14,))
                        _stmt_stack[-1].append(value_15)
                        value_16 = _Cell(value_15)
                        _stmt_stack[-1].append(value_16)
                        value_17 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_13, value_16)
                        _stmt_stack[-1].append(value_17)
                        local_t2p_l3091_0ba2c82943_17 = value_17
                        _roots.scopes[-1].append(local_t2p_l3091_0ba2c82943_17)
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
                        value_19 = local_t2p_l3090_17efc0000e_10
                        value_20 = _Cell(value_19)
                        _stmt_stack[-1].append(value_20)
                        value_21 = local_t2p_l3091_0ba2c82943_17
                        value_22 = _Cell(value_21)
                        _stmt_stack[-1].append(value_22)
                        value_23 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_20, value_22)
                        _stmt_stack[-1].append(value_23)
                        local_t2p_l3092_494ca6ec88_23 = value_23
                        _roots.scopes[-1].append(local_t2p_l3092_494ca6ec88_23)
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
                    value_25 = local_t2p_l3092_494ca6ec88_23
                    value_26 = _Cell(value_25)
                    _stmt_stack[-1].append(value_26)
                    value_27 = local_t2p_l3090_17efc0000e_10
                    value_28 = _Cell(value_27)
                    _stmt_stack[-1].append(value_28)
                    value_29 = local_t2p_l3091_0ba2c82943_17
                    value_30 = _Cell(value_29)
                    _stmt_stack[-1].append(value_30)
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    value_31 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsObjectNew_20922____a57459e7b5(state)
                                    _stmt_stack[-1].append(value_31)
                                    local_t2p_l3093_cf4d473430_31 = value_31
                                    _roots.scopes[-1].append(local_t2p_l3093_cf4d473430_31)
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
                                    value_33 = local_t2p_l3093_cf4d473430_31
                                    value_34 = _Cell(value_33)
                                    _stmt_stack[-1].append(value_34)
                                    value_35 = _Cell("expected")
                                    _stmt_stack[-1].append(value_35)
                                    value_36 = "never"
                                    value_37 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_36,))
                                    _stmt_stack[-1].append(value_37)
                                    value_38 = _Cell(value_37)
                                    _stmt_stack[-1].append(value_38)
                                    value_39 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_34, value_35, value_38)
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
                                    value_40 = local_t2p_l3093_cf4d473430_31
                                    value_41 = _Cell(value_40)
                                    _stmt_stack[-1].append(value_41)
                                    value_42 = _Cell("code")
                                    _stmt_stack[-1].append(value_42)
                                    value_43 = "invalid_type"
                                    value_44 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_43,))
                                    _stmt_stack[-1].append(value_44)
                                    value_45 = _Cell(value_44)
                                    _stmt_stack[-1].append(value_45)
                                    value_46 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_41, value_42, value_45)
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
                                    value_47 = local_t2p_l3093_cf4d473430_31
                                    value_48 = _Cell(value_47)
                                    _stmt_stack[-1].append(value_48)
                                    value_49 = _Cell("input")
                                    _stmt_stack[-1].append(value_49)
                                    value_50 = local_t2p_l3088_7b8e00f3dc_4.get()
                                    _stmt_stack[-1].append(value_50)
                                    value_51 = _Cell(value_50)
                                    _stmt_stack[-1].append(value_51)
                                    value_52 = _Cell("value")
                                    _stmt_stack[-1].append(value_52)
                                    value_53 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_51, value_52)
                                    _stmt_stack[-1].append(value_53)
                                    value_54 = _Cell(value_53)
                                    _stmt_stack[-1].append(value_54)
                                    value_55 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_48, value_49, value_54)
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
                                    value_56 = local_t2p_l3093_cf4d473430_31
                                    value_57 = _Cell(value_56)
                                    _stmt_stack[-1].append(value_57)
                                    value_58 = _Cell("inst")
                                    _stmt_stack[-1].append(value_58)
                                    value_59 = local_t2p_l3084_f685f97cf2_0.get()
                                    _stmt_stack[-1].append(value_59)
                                    value_60 = _Cell(value_59)
                                    _stmt_stack[-1].append(value_60)
                                    value_61 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_57, value_58, value_60)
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
                                value_62 = local_t2p_l3093_cf4d473430_31
                                value_63 = value_62
                            value_64 = _Cell(value_63)
                            _stmt_stack[-1].append(value_64)
                            value_65 = _roots.keep(_Vector([value_64], 1))
                            local_t2p_l3094_66de9611a2_65 = _roots.bind(_Cell(value_65))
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
                        value_67 = _roots.keep(local_t2p_l3094_66de9611a2_65)
                        value_68 = value_67
                    value_69 = _Cell(value_68)
                    _stmt_stack[-1].append(value_69)
                    value_70 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_26, value_28, value_30, value_69)
                    _stmt_stack[-1].append(value_70)
                    value_71 = value_70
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
                value_72 = local_t2p_l3088_7b8e00f3dc_4.get()
                _roots.operands[0].append(value_72)
                return value_72
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                value_73 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _roots.operands[0].append(value_73)
                return value_73
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_8af9aab6f7 = False
def fn____npm_cache_packages_e149b34141797f1bdf_8af9aab6f7(state, local_t2p_l3202_703f550d76_0, local_t2p_l3203_dc7cdf746b_1, local_t2p_l3204_6d3c2657b4_2, local_t2p_l3205_57510d8be1_3):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_8af9aab6f7"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_8af9aab6f7, unit_ac73ed8aef22, unit_d79bc5f7d0bd
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_8af9aab6f7:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_8af9aab6f7 = True
    with state._heap.frame(state, (local_t2p_l3202_703f550d76_0, local_t2p_l3203_dc7cdf746b_1, local_t2p_l3204_6d3c2657b4_2, local_t2p_l3205_57510d8be1_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l3205_57510d8be1_3.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = 0.0
                value_8 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_7,))
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGetKey_355090____bdef24c7ca(state, value_6, value_9)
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

def fn____npm_cache_packages_e149b34141797f1bdf_83bacb3cde(state, local_t2p_l3314_2cf82e7b8c_0, local_t2p_l3315_861362f56d_1, local_t2p_l3316_a145409be9_2, local_t2p_l3317_e2ce9b9b63_3):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_83bacb3cde"
    with state._heap.lock:
        _leaf_result = None
        try:
            value_5 = local_t2p_l3314_2cf82e7b8c_0.get()
            _leaf_result = value_5
            return _leaf_result
        finally:
            state._heap.poll((state, local_t2p_l3314_2cf82e7b8c_0, local_t2p_l3315_861362f56d_1, local_t2p_l3316_a145409be9_2, local_t2p_l3317_e2ce9b9b63_3, _leaf_result))

_linked_fn____npm_cache_packages_e149b34141797f1bdf_752e2aa630 = False
def fn____npm_cache_packages_e149b34141797f1bdf_752e2aa630(state, local_t2p_l3469_9b2211ab75_0, local_t2p_l3470_fcc3c1e2c8_1, local_t2p_l3471_cc85743ba9_2, local_t2p_l3472_a9e5dc2c64_3, local_t2p_l3473_7292f3eb38_4, local_t2p_l3474_a584154a04_5, local_t2p_l3475_2c9769854e_6):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_752e2aa630"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_752e2aa630, unit_fb61c2c6814e
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_752e2aa630:
        from pcc_npm_zod.units.v4.core.schemas_204971f2e2.functions import part_7 as unit_fb61c2c6814e
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_752e2aa630 = True
    with state._heap.frame(state, (local_t2p_l3469_9b2211ab75_0, local_t2p_l3470_fcc3c1e2c8_1, local_t2p_l3471_cc85743ba9_2, local_t2p_l3472_a9e5dc2c64_3, local_t2p_l3473_7292f3eb38_4, local_t2p_l3474_a584154a04_5, local_t2p_l3475_2c9769854e_6,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_8 = local_t2p_l3469_9b2211ab75_0.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = local_t2p_l3470_fcc3c1e2c8_1.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = local_t2p_l3471_cc85743ba9_2.get()
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = local_t2p_l3475_2c9769854e_6.get()
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = local_t2p_l3472_a9e5dc2c64_3.get()
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = local_t2p_l3473_7292f3eb38_4.get()
                _stmt_stack[-1].append(value_18)
                value_19 = _Cell(value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = unit_fb61c2c6814e.fn____npm_cache_packages_e149b34141797f1bdf_3e2e70f79e(state, value_9, value_11, value_13, value_15, value_17, value_19)
                _stmt_stack[-1].append(value_20)
                _roots.operands[0].append(value_20)
                return value_20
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_3ce7ae039c = False
def fn____npm_cache_packages_e149b34141797f1bdf_3ce7ae039c(state, local_t2p_l3869_0722a4e760_0, local_t2p_l3870_f0ca896722_1, local_t2p_l3871_512b1a6e06_2, local_t2p_l3872_e74b92c07b_3, local_t2p_l3873_eddbc3eac8_4, local_t2p_l3874_b49b831bde_5, local_t2p_l3875_7d3782a292_6, local_t2p_l3876_9e67303504_7, local_t2p_l3877_898598f1f3_8, local_t2p_l3878_0b55a940d4_9, local_t2p_l3879_8f0a91fd1c_10, local_t2p_l3880_8562d86ede_11, local_t2p_l3881_7c32a11c9d_12, local_t2p_l3882_dec969d01c_13, local_t2p_l3883_43b2620de2_14):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_3ce7ae039c"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_3ce7ae039c, unit_c5fed1039dd5, unit_ed7ded5195a6
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_3ce7ae039c:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_npm_zod.units.v4.core.schemas_204971f2e2.functions import part_4 as unit_ed7ded5195a6
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_3ce7ae039c = True
    with state._heap.frame(state, (local_t2p_l3869_0722a4e760_0, local_t2p_l3870_f0ca896722_1, local_t2p_l3871_512b1a6e06_2, local_t2p_l3872_e74b92c07b_3, local_t2p_l3873_eddbc3eac8_4, local_t2p_l3874_b49b831bde_5, local_t2p_l3875_7d3782a292_6, local_t2p_l3876_9e67303504_7, local_t2p_l3877_898598f1f3_8, local_t2p_l3878_0b55a940d4_9, local_t2p_l3879_8f0a91fd1c_10, local_t2p_l3880_8562d86ede_11, local_t2p_l3881_7c32a11c9d_12, local_t2p_l3882_dec969d01c_13, local_t2p_l3883_43b2620de2_14,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_16 = local_t2p_l3869_0722a4e760_0.get()
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = local_t2p_l3870_f0ca896722_1.get()
                _stmt_stack[-1].append(value_18)
                value_19 = _Cell(value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = local_t2p_l3871_512b1a6e06_2.get()
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell(value_20)
                _stmt_stack[-1].append(value_21)
                value_22 = local_t2p_l3872_e74b92c07b_3.get()
                _stmt_stack[-1].append(value_22)
                value_23 = _Cell(value_22)
                _stmt_stack[-1].append(value_23)
                value_24 = local_t2p_l3873_eddbc3eac8_4.get()
                _stmt_stack[-1].append(value_24)
                value_25 = _Cell(value_24)
                _stmt_stack[-1].append(value_25)
                value_26 = local_t2p_l3874_b49b831bde_5.get()
                _stmt_stack[-1].append(value_26)
                value_27 = _Cell(value_26)
                _stmt_stack[-1].append(value_27)
                value_28 = local_t2p_l3875_7d3782a292_6.get()
                _stmt_stack[-1].append(value_28)
                value_29 = _Cell(value_28)
                _stmt_stack[-1].append(value_29)
                value_30 = local_t2p_l3876_9e67303504_7.get()
                _stmt_stack[-1].append(value_30)
                value_31 = _Cell(value_30)
                _stmt_stack[-1].append(value_31)
                value_32 = local_t2p_l3877_898598f1f3_8.get()
                _stmt_stack[-1].append(value_32)
                value_33 = _Cell(value_32)
                _stmt_stack[-1].append(value_33)
                value_34 = local_t2p_l3878_0b55a940d4_9.get()
                _stmt_stack[-1].append(value_34)
                value_35 = _Cell(value_34)
                _stmt_stack[-1].append(value_35)
                value_36 = local_t2p_l3879_8f0a91fd1c_10.get()
                _stmt_stack[-1].append(value_36)
                value_37 = _Cell(value_36)
                _stmt_stack[-1].append(value_37)
                value_38 = local_t2p_l3883_43b2620de2_14.get()
                _stmt_stack[-1].append(value_38)
                value_39 = _Cell(value_38)
                _stmt_stack[-1].append(value_39)
                value_40 = local_t2p_l3880_8562d86ede_11.get()
                _stmt_stack[-1].append(value_40)
                value_41 = _Cell(value_40)
                _stmt_stack[-1].append(value_41)
                value_42 = local_t2p_l3881_7c32a11c9d_12.get()
                _stmt_stack[-1].append(value_42)
                value_43 = _Cell(value_42)
                _stmt_stack[-1].append(value_43)
                value_44 = local_t2p_l3883_43b2620de2_14.get()
                _stmt_stack[-1].append(value_44)
                value_45 = _Cell(value_44)
                _stmt_stack[-1].append(value_45)
                value_46 = _Cell(0.0)
                _stmt_stack[-1].append(value_46)
                value_47 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_45, value_46)
                _stmt_stack[-1].append(value_47)
                value_48 = _Cell(value_47)
                _stmt_stack[-1].append(value_48)
                value_49 = local_t2p_l3883_43b2620de2_14.get()
                _stmt_stack[-1].append(value_49)
                value_50 = _Cell(value_49)
                _stmt_stack[-1].append(value_50)
                value_51 = _Cell(1.0)
                _stmt_stack[-1].append(value_51)
                value_52 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_50, value_51)
                _stmt_stack[-1].append(value_52)
                value_53 = _Cell(value_52)
                _stmt_stack[-1].append(value_53)
                value_54 = unit_ed7ded5195a6.fn____npm_cache_packages_e149b34141797f1bdf_a7e73f40b3(state, value_17, value_19, value_21, value_23, value_25, value_27, value_29, value_31, value_33, value_35, value_37, value_39, value_41, value_43, value_48, value_53)
                _stmt_stack[-1].append(value_54)
                _roots.operands[0].append(value_54)
                return value_54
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_89d5747e3c = False
def fn____npm_cache_packages_e149b34141797f1bdf_89d5747e3c(state, local_t2p_l3916_7db7851cf3_0, local_t2p_l3917_4b74573181_1, local_t2p_l3918_19034430cf_2, local_t2p_l3919_3be00460d1_3):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_89d5747e3c"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_89d5747e3c, unit_27fa1200fdb8, unit_5f1acd6a945c, unit_978244ecfe9e, unit_a3f5c78ce292, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f3e69b8f1871
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_89d5747e3c:
        from pcc_npm_zod.units.v4.core import util_ddfb7f8cc2 as unit_27fa1200fdb8
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_89d5747e3c = True
    with state._heap.frame(state, (local_t2p_l3916_7db7851cf3_0, local_t2p_l3917_4b74573181_1, local_t2p_l3918_19034430cf_2, local_t2p_l3919_3be00460d1_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_5 = state.global____npm_cache_packages_e149b34141797f1bdf_c2a4b062bd.get()
                        _stmt_stack[-1].append(value_5)
                        value_6 = _Cell(value_5)
                        _stmt_stack[-1].append(value_6)
                        value_7 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleGetName_7e1a8f3bbb(state, value_6)
                        _stmt_stack[-1].append(value_7)
                        local_t2p_l3920_6a8fe6e781_7 = value_7
                        _roots.scopes[-1].append(local_t2p_l3920_6a8fe6e781_7)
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
                        value_9 = local_t2p_l3920_6a8fe6e781_7
                        value_10 = _Cell(value_9)
                        _stmt_stack[-1].append(value_10)
                        value_11 = "aborted"
                        value_12 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_11,))
                        _stmt_stack[-1].append(value_12)
                        value_13 = _Cell(value_12)
                        _stmt_stack[-1].append(value_13)
                        value_14 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_10, value_13)
                        _stmt_stack[-1].append(value_14)
                        local_t2p_l3921_6d73e42237_14 = value_14
                        _roots.scopes[-1].append(local_t2p_l3921_6d73e42237_14)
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
                        value_16 = local_t2p_l3920_6a8fe6e781_7
                        value_17 = _Cell(value_16)
                        _stmt_stack[-1].append(value_17)
                        value_18 = local_t2p_l3921_6d73e42237_14
                        value_19 = _Cell(value_18)
                        _stmt_stack[-1].append(value_19)
                        value_20 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_17, value_19)
                        _stmt_stack[-1].append(value_20)
                        local_t2p_l3922_792b88b390_20 = value_20
                        _roots.scopes[-1].append(local_t2p_l3922_792b88b390_20)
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
                    value_22 = local_t2p_l3922_792b88b390_20
                    value_23 = _Cell(value_22)
                    _stmt_stack[-1].append(value_23)
                    value_24 = local_t2p_l3920_6a8fe6e781_7
                    value_25 = _Cell(value_24)
                    _stmt_stack[-1].append(value_25)
                    value_26 = local_t2p_l3921_6d73e42237_14
                    value_27 = _Cell(value_26)
                    _stmt_stack[-1].append(value_27)
                    with _roots.heap.scope_context:
                        try:
                            value_28 = local_t2p_l3919_3be00460d1_3.get()
                            value_29 = _Cell(value_28)
                            value_30 = _Vector([value_29], 1)
                            local_t2p_l3923_2cd0086d05_30 = _roots.bind(_Cell(value_30))
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_32 = _roots.keep(local_t2p_l3923_2cd0086d05_30)
                        value_33 = value_32
                    value_34 = _Cell(value_33)
                    _stmt_stack[-1].append(value_34)
                    value_35 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_23, value_25, value_27, value_34)
                    _stmt_stack[-1].append(value_35)
                    value_36 = value_35
                value_37 = _Cell(value_36)
                _stmt_stack[-1].append(value_37)
                value_38 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_37)
                value_39 = not (value_38)
                value_40 = value_39
                value_41 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_40,))
                _stmt_stack[-1].append(value_41)
                _roots.operands[0].append(value_41)
                return value_41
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_19fae01045 = False
def fn____npm_cache_packages_e149b34141797f1bdf_19fae01045(state, local_t2p_l4171_68c8411e73_0, local_t2p_l4172_856d0072eb_1, local_t2p_l4173_52b6423e01_2, local_t2p_l4174_f3975c7735_3, local_t2p_l4175_535f7753a5_4):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_19fae01045"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_19fae01045, unit_232313f05355, unit_27fa1200fdb8, unit_31a6101285ef, unit_31bab27ef392, unit_3d8dc11f01f2, unit_4d89f1d7a209, unit_5f1acd6a945c, unit_7b3fe7ddb961, unit_978244ecfe9e, unit_a3f5c78ce292, unit_ac73ed8aef22, unit_cf4162918c00, unit_d2a563a02b60, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_ed7ded5195a6, unit_f3e69b8f1871, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_19fae01045:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_npm_zod.units.v4.core import util_ddfb7f8cc2 as unit_27fa1200fdb8
        from pcc_npm_zod.units.v4.core.schemas_204971f2e2.functions import part_e as unit_31a6101285ef
        from pcc_npm_zod.units.v4.core.schemas_204971f2e2.functions import part_d as unit_31bab27ef392
        from pcc_npm_zod.units.v4.core.schemas_204971f2e2.functions import part_5 as unit_3d8dc11f01f2
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_npm_zod.units.v4.core import schemas_204971f2e2 as unit_cf4162918c00
        from pcc_npm_zod.units.v4.core.schemas_204971f2e2.functions import part_9 as unit_d2a563a02b60
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_npm_zod.units.v4.core.schemas_204971f2e2.functions import part_4 as unit_ed7ded5195a6
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_19fae01045 = True
    with state._heap.frame(state, (local_t2p_l4171_68c8411e73_0, local_t2p_l4172_856d0072eb_1, local_t2p_l4173_52b6423e01_2, local_t2p_l4174_f3975c7735_3, local_t2p_l4175_535f7753a5_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_6 = _Cell("first")
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(False)
                _stmt_stack[-1].append(value_7)
                value_8 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_6, value_7)
                _stmt_stack[-1].append(value_8)
                local_t2p_l4176_2c010a75e2_8 = value_8
                _roots.scopes[-1].append(local_t2p_l4176_2c010a75e2_8)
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
                        value_10 = state.global____npm_cache_packages_e149b34141797f1bdf_89a613e8f2.get()
                        _stmt_stack[-1].append(value_10)
                        value_11 = _Cell(value_10)
                        _stmt_stack[-1].append(value_11)
                        value_12 = _Cell("$ZodType")
                        _stmt_stack[-1].append(value_12)
                        value_13 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_11, value_12)
                        _stmt_stack[-1].append(value_13)
                        local_t2p_l4177_5b6026507c_13 = value_13
                        _roots.scopes[-1].append(local_t2p_l4177_5b6026507c_13)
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
                        value_15 = local_t2p_l4177_5b6026507c_13
                        value_16 = _Cell(value_15)
                        _stmt_stack[-1].append(value_16)
                        value_17 = "init"
                        value_18 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_17,))
                        _stmt_stack[-1].append(value_18)
                        value_19 = _Cell(value_18)
                        _stmt_stack[-1].append(value_19)
                        value_20 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_16, value_19)
                        _stmt_stack[-1].append(value_20)
                        local_t2p_l4178_84265dcc3b_20 = value_20
                        _roots.scopes[-1].append(local_t2p_l4178_84265dcc3b_20)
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
                        value_22 = local_t2p_l4177_5b6026507c_13
                        value_23 = _Cell(value_22)
                        _stmt_stack[-1].append(value_23)
                        value_24 = local_t2p_l4178_84265dcc3b_20
                        value_25 = _Cell(value_24)
                        _stmt_stack[-1].append(value_25)
                        value_26 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_23, value_25)
                        _stmt_stack[-1].append(value_26)
                        local_t2p_l4179_ded4bc8d5d_26 = value_26
                        _roots.scopes[-1].append(local_t2p_l4179_ded4bc8d5d_26)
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
                    value_28 = local_t2p_l4179_ded4bc8d5d_26
                    value_29 = _Cell(value_28)
                    _stmt_stack[-1].append(value_29)
                    value_30 = local_t2p_l4177_5b6026507c_13
                    value_31 = _Cell(value_30)
                    _stmt_stack[-1].append(value_31)
                    value_32 = local_t2p_l4178_84265dcc3b_20
                    value_33 = _Cell(value_32)
                    _stmt_stack[-1].append(value_33)
                    with _roots.heap.scope_context:
                        try:
                            value_34 = local_t2p_l4174_f3975c7735_3.get()
                            value_35 = _Cell(value_34)
                            value_36 = local_t2p_l4175_535f7753a5_4.get()
                            value_37 = _Cell(value_36)
                            value_38 = _Vector([value_35, value_37], 2)
                            local_t2p_l4180_df8b8fd982_38 = _roots.bind(_Cell(value_38))
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_40 = _roots.keep(local_t2p_l4180_df8b8fd982_38)
                        value_41 = value_40
                    value_42 = _Cell(value_41)
                    _stmt_stack[-1].append(value_42)
                    value_43 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_29, value_31, value_33, value_42)
                    _stmt_stack[-1].append(value_43)
                    value_44 = value_43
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
                        value_45 = state.global____npm_cache_packages_e149b34141797f1bdf_c2a4b062bd.get()
                        _stmt_stack[-1].append(value_45)
                        value_46 = _Cell(value_45)
                        _stmt_stack[-1].append(value_46)
                        value_47 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleGetName_7e1a8f3bbb(state, value_46)
                        _stmt_stack[-1].append(value_47)
                        local_t2p_l4181_a0673abf6f_47 = value_47
                        _roots.scopes[-1].append(local_t2p_l4181_a0673abf6f_47)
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
                        value_49 = local_t2p_l4181_a0673abf6f_47
                        value_50 = _Cell(value_49)
                        _stmt_stack[-1].append(value_50)
                        value_51 = "defineLazyInternal"
                        value_52 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_51,))
                        _stmt_stack[-1].append(value_52)
                        value_53 = _Cell(value_52)
                        _stmt_stack[-1].append(value_53)
                        value_54 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_50, value_53)
                        _stmt_stack[-1].append(value_54)
                        local_t2p_l4182_87862a8851_54 = value_54
                        _roots.scopes[-1].append(local_t2p_l4182_87862a8851_54)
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
                        value_56 = local_t2p_l4181_a0673abf6f_47
                        value_57 = _Cell(value_56)
                        _stmt_stack[-1].append(value_57)
                        value_58 = local_t2p_l4182_87862a8851_54
                        value_59 = _Cell(value_58)
                        _stmt_stack[-1].append(value_59)
                        value_60 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_57, value_59)
                        _stmt_stack[-1].append(value_60)
                        local_t2p_l4183_916ea17806_60 = value_60
                        _roots.scopes[-1].append(local_t2p_l4183_916ea17806_60)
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
                    value_62 = local_t2p_l4183_916ea17806_60
                    value_63 = _Cell(value_62)
                    _stmt_stack[-1].append(value_63)
                    value_64 = local_t2p_l4181_a0673abf6f_47
                    value_65 = _Cell(value_64)
                    _stmt_stack[-1].append(value_65)
                    value_66 = local_t2p_l4182_87862a8851_54
                    value_67 = _Cell(value_66)
                    _stmt_stack[-1].append(value_67)
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_68 = local_t2p_l4174_f3975c7735_3.get()
                            _stmt_stack[-1].append(value_68)
                            value_69 = _Cell(value_68)
                            _stmt_stack[-1].append(value_69)
                            value_70 = "optin"
                            value_71 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_70,))
                            _stmt_stack[-1].append(value_71)
                            value_72 = _Cell(value_71)
                            _stmt_stack[-1].append(value_72)
                            value_73 = _Cell("")
                            _stmt_stack[-1].append(value_73)
                            value_74 = _Cell(1.0)
                            _stmt_stack[-1].append(value_74)
                            value_75 = _Cell("(zod) => zod.def.options.some((o) => o._zod.optin === \"defaulted\")\n        ? \"defaulted\"\n        : zod.def.options.some((o) => o._zod.optin !== undefined)\n            ? \"optional\"\n            : undefined")
                            _stmt_stack[-1].append(value_75)
                            value_76 = _Cell(False)
                            _stmt_stack[-1].append(value_76)
                            value_77 = _Cell(True)
                            _stmt_stack[-1].append(value_77)
                            def value_78():
                                def invoke(argument0, argument1, argument2, argument3):
                                    return unit_31bab27ef392.fn____npm_cache_packages_e149b34141797f1bdf_c27ac2dd32(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                                def clone():
                                    return value_78()
                                return _Function(unit_31bab27ef392.fn____npm_cache_packages_e149b34141797f1bdf_c27ac2dd32, invoke, clone, state._function_code(unit_31bab27ef392.fn____npm_cache_packages_e149b34141797f1bdf_c27ac2dd32), (state, ))
                            value_79 = _roots.keep(value_78())
                            value_80 = _Cell(value_79)
                            _stmt_stack[-1].append(value_80)
                            value_81 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSourceCallable_69742____9385e20999(state, value_73, value_74, value_75, value_76, value_77, value_80)
                            _stmt_stack[-1].append(value_81)
                            value_82 = _Cell(value_81)
                            _stmt_stack[-1].append(value_82)
                            value_83 = _roots.keep(_Vector([value_69, value_72, value_82], 3))
                            local_t2p_l4184_63dc3320e4_83 = _roots.bind(_Cell(value_83))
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
                        value_85 = _roots.keep(local_t2p_l4184_63dc3320e4_83)
                        value_86 = value_85
                    value_87 = _Cell(value_86)
                    _stmt_stack[-1].append(value_87)
                    value_88 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_63, value_65, value_67, value_87)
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
                        value_90 = state.global____npm_cache_packages_e149b34141797f1bdf_c2a4b062bd.get()
                        _stmt_stack[-1].append(value_90)
                        value_91 = _Cell(value_90)
                        _stmt_stack[-1].append(value_91)
                        value_92 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleGetName_7e1a8f3bbb(state, value_91)
                        _stmt_stack[-1].append(value_92)
                        local_t2p_l4185_80fcf13c7b_92 = value_92
                        _roots.scopes[-1].append(local_t2p_l4185_80fcf13c7b_92)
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
                        value_94 = local_t2p_l4185_80fcf13c7b_92
                        value_95 = _Cell(value_94)
                        _stmt_stack[-1].append(value_95)
                        value_96 = "defineLazyInternal"
                        value_97 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_96,))
                        _stmt_stack[-1].append(value_97)
                        value_98 = _Cell(value_97)
                        _stmt_stack[-1].append(value_98)
                        value_99 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_95, value_98)
                        _stmt_stack[-1].append(value_99)
                        local_t2p_l4186_0db3545368_99 = value_99
                        _roots.scopes[-1].append(local_t2p_l4186_0db3545368_99)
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
                        value_101 = local_t2p_l4185_80fcf13c7b_92
                        value_102 = _Cell(value_101)
                        _stmt_stack[-1].append(value_102)
                        value_103 = local_t2p_l4186_0db3545368_99
                        value_104 = _Cell(value_103)
                        _stmt_stack[-1].append(value_104)
                        value_105 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_102, value_104)
                        _stmt_stack[-1].append(value_105)
                        local_t2p_l4187_3975e7154c_105 = value_105
                        _roots.scopes[-1].append(local_t2p_l4187_3975e7154c_105)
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
                    value_107 = local_t2p_l4187_3975e7154c_105
                    value_108 = _Cell(value_107)
                    _stmt_stack[-1].append(value_108)
                    value_109 = local_t2p_l4185_80fcf13c7b_92
                    value_110 = _Cell(value_109)
                    _stmt_stack[-1].append(value_110)
                    value_111 = local_t2p_l4186_0db3545368_99
                    value_112 = _Cell(value_111)
                    _stmt_stack[-1].append(value_112)
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_113 = local_t2p_l4174_f3975c7735_3.get()
                            _stmt_stack[-1].append(value_113)
                            value_114 = _Cell(value_113)
                            _stmt_stack[-1].append(value_114)
                            value_115 = "optout"
                            value_116 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_115,))
                            _stmt_stack[-1].append(value_116)
                            value_117 = _Cell(value_116)
                            _stmt_stack[-1].append(value_117)
                            value_118 = _Cell("")
                            _stmt_stack[-1].append(value_118)
                            value_119 = _Cell(1.0)
                            _stmt_stack[-1].append(value_119)
                            value_120 = _Cell("(zod) => zod.def.options.some((o) => o._zod.optout === \"optional\") ? \"optional\" : undefined")
                            _stmt_stack[-1].append(value_120)
                            value_121 = _Cell(False)
                            _stmt_stack[-1].append(value_121)
                            value_122 = _Cell(True)
                            _stmt_stack[-1].append(value_122)
                            def value_123():
                                def invoke(argument0, argument1, argument2, argument3):
                                    return unit_d2a563a02b60.fn____npm_cache_packages_e149b34141797f1bdf_835fd51e6b(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                                def clone():
                                    return value_123()
                                return _Function(unit_d2a563a02b60.fn____npm_cache_packages_e149b34141797f1bdf_835fd51e6b, invoke, clone, state._function_code(unit_d2a563a02b60.fn____npm_cache_packages_e149b34141797f1bdf_835fd51e6b), (state, ))
                            value_124 = _roots.keep(value_123())
                            value_125 = _Cell(value_124)
                            _stmt_stack[-1].append(value_125)
                            value_126 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSourceCallable_69742____9385e20999(state, value_118, value_119, value_120, value_121, value_122, value_125)
                            _stmt_stack[-1].append(value_126)
                            value_127 = _Cell(value_126)
                            _stmt_stack[-1].append(value_127)
                            value_128 = _roots.keep(_Vector([value_114, value_117, value_127], 3))
                            local_t2p_l4188_57a07224e6_128 = _roots.bind(_Cell(value_128))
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
                        value_130 = _roots.keep(local_t2p_l4188_57a07224e6_128)
                        value_131 = value_130
                    value_132 = _Cell(value_131)
                    _stmt_stack[-1].append(value_132)
                    value_133 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_108, value_110, value_112, value_132)
                    _stmt_stack[-1].append(value_133)
                    value_134 = value_133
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
                        value_135 = state.global____npm_cache_packages_e149b34141797f1bdf_c2a4b062bd.get()
                        _stmt_stack[-1].append(value_135)
                        value_136 = _Cell(value_135)
                        _stmt_stack[-1].append(value_136)
                        value_137 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleGetName_7e1a8f3bbb(state, value_136)
                        _stmt_stack[-1].append(value_137)
                        local_t2p_l4189_d29c797048_137 = value_137
                        _roots.scopes[-1].append(local_t2p_l4189_d29c797048_137)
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
                        value_139 = local_t2p_l4189_d29c797048_137
                        value_140 = _Cell(value_139)
                        _stmt_stack[-1].append(value_140)
                        value_141 = "defineLazyInternal"
                        value_142 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_141,))
                        _stmt_stack[-1].append(value_142)
                        value_143 = _Cell(value_142)
                        _stmt_stack[-1].append(value_143)
                        value_144 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_140, value_143)
                        _stmt_stack[-1].append(value_144)
                        local_t2p_l4190_c6f3de03d6_144 = value_144
                        _roots.scopes[-1].append(local_t2p_l4190_c6f3de03d6_144)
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
                        value_146 = local_t2p_l4189_d29c797048_137
                        value_147 = _Cell(value_146)
                        _stmt_stack[-1].append(value_147)
                        value_148 = local_t2p_l4190_c6f3de03d6_144
                        value_149 = _Cell(value_148)
                        _stmt_stack[-1].append(value_149)
                        value_150 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_147, value_149)
                        _stmt_stack[-1].append(value_150)
                        local_t2p_l4191_8fe4024c4d_150 = value_150
                        _roots.scopes[-1].append(local_t2p_l4191_8fe4024c4d_150)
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
                    value_152 = local_t2p_l4191_8fe4024c4d_150
                    value_153 = _Cell(value_152)
                    _stmt_stack[-1].append(value_153)
                    value_154 = local_t2p_l4189_d29c797048_137
                    value_155 = _Cell(value_154)
                    _stmt_stack[-1].append(value_155)
                    value_156 = local_t2p_l4190_c6f3de03d6_144
                    value_157 = _Cell(value_156)
                    _stmt_stack[-1].append(value_157)
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_158 = local_t2p_l4174_f3975c7735_3.get()
                            _stmt_stack[-1].append(value_158)
                            value_159 = _Cell(value_158)
                            _stmt_stack[-1].append(value_159)
                            value_160 = "values"
                            value_161 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_160,))
                            _stmt_stack[-1].append(value_161)
                            value_162 = _Cell(value_161)
                            _stmt_stack[-1].append(value_162)
                            value_163 = _Cell("")
                            _stmt_stack[-1].append(value_163)
                            value_164 = _Cell(1.0)
                            _stmt_stack[-1].append(value_164)
                            value_165 = _Cell("(zod) => {\n        if (zod.def.options.every((o) => o._zod.values)) {\n            return new Set(zod.def.options.flatMap((option) => Array.from(option._zod.values)));\n        }\n        return undefined;\n    }")
                            _stmt_stack[-1].append(value_165)
                            value_166 = _Cell(False)
                            _stmt_stack[-1].append(value_166)
                            value_167 = _Cell(True)
                            _stmt_stack[-1].append(value_167)
                            def value_168():
                                def invoke(argument0, argument1, argument2, argument3):
                                    return unit_3d8dc11f01f2.fn____npm_cache_packages_e149b34141797f1bdf_9a7624d108(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                                def clone():
                                    return value_168()
                                return _Function(unit_3d8dc11f01f2.fn____npm_cache_packages_e149b34141797f1bdf_9a7624d108, invoke, clone, state._function_code(unit_3d8dc11f01f2.fn____npm_cache_packages_e149b34141797f1bdf_9a7624d108), (state, ))
                            value_169 = _roots.keep(value_168())
                            value_170 = _Cell(value_169)
                            _stmt_stack[-1].append(value_170)
                            value_171 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSourceCallable_69742____9385e20999(state, value_163, value_164, value_165, value_166, value_167, value_170)
                            _stmt_stack[-1].append(value_171)
                            value_172 = _Cell(value_171)
                            _stmt_stack[-1].append(value_172)
                            value_173 = _roots.keep(_Vector([value_159, value_162, value_172], 3))
                            local_t2p_l4192_b60664d868_173 = _roots.bind(_Cell(value_173))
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
                        value_175 = _roots.keep(local_t2p_l4192_b60664d868_173)
                        value_176 = value_175
                    value_177 = _Cell(value_176)
                    _stmt_stack[-1].append(value_177)
                    value_178 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_153, value_155, value_157, value_177)
                    _stmt_stack[-1].append(value_178)
                    value_179 = value_178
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
                        value_180 = state.global____npm_cache_packages_e149b34141797f1bdf_c2a4b062bd.get()
                        _stmt_stack[-1].append(value_180)
                        value_181 = _Cell(value_180)
                        _stmt_stack[-1].append(value_181)
                        value_182 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleGetName_7e1a8f3bbb(state, value_181)
                        _stmt_stack[-1].append(value_182)
                        local_t2p_l4193_3af312b69d_182 = value_182
                        _roots.scopes[-1].append(local_t2p_l4193_3af312b69d_182)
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
                        value_184 = local_t2p_l4193_3af312b69d_182
                        value_185 = _Cell(value_184)
                        _stmt_stack[-1].append(value_185)
                        value_186 = "defineLazyInternal"
                        value_187 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_186,))
                        _stmt_stack[-1].append(value_187)
                        value_188 = _Cell(value_187)
                        _stmt_stack[-1].append(value_188)
                        value_189 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_185, value_188)
                        _stmt_stack[-1].append(value_189)
                        local_t2p_l4194_6e6c684be9_189 = value_189
                        _roots.scopes[-1].append(local_t2p_l4194_6e6c684be9_189)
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
                        value_191 = local_t2p_l4193_3af312b69d_182
                        value_192 = _Cell(value_191)
                        _stmt_stack[-1].append(value_192)
                        value_193 = local_t2p_l4194_6e6c684be9_189
                        value_194 = _Cell(value_193)
                        _stmt_stack[-1].append(value_194)
                        value_195 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_192, value_194)
                        _stmt_stack[-1].append(value_195)
                        local_t2p_l4195_26adb01b9e_195 = value_195
                        _roots.scopes[-1].append(local_t2p_l4195_26adb01b9e_195)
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
                    value_197 = local_t2p_l4195_26adb01b9e_195
                    value_198 = _Cell(value_197)
                    _stmt_stack[-1].append(value_198)
                    value_199 = local_t2p_l4193_3af312b69d_182
                    value_200 = _Cell(value_199)
                    _stmt_stack[-1].append(value_200)
                    value_201 = local_t2p_l4194_6e6c684be9_189
                    value_202 = _Cell(value_201)
                    _stmt_stack[-1].append(value_202)
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_203 = local_t2p_l4174_f3975c7735_3.get()
                            _stmt_stack[-1].append(value_203)
                            value_204 = _Cell(value_203)
                            _stmt_stack[-1].append(value_204)
                            value_205 = "pattern"
                            value_206 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_205,))
                            _stmt_stack[-1].append(value_206)
                            value_207 = _Cell(value_206)
                            _stmt_stack[-1].append(value_207)
                            value_208 = _Cell("")
                            _stmt_stack[-1].append(value_208)
                            value_209 = _Cell(1.0)
                            _stmt_stack[-1].append(value_209)
                            value_210 = _Cell("(zod) => {\n        if (zod.def.options.every((o) => o._zod.pattern)) {\n            const patterns = zod.def.options.map((o) => o._zod.pattern);\n            return new RegExp(`^(${patterns.map((p) => util.cleanRegex(p.source)).join(\"|\")})$`);\n        }\n        return undefined;\n    }")
                            _stmt_stack[-1].append(value_210)
                            value_211 = _Cell(False)
                            _stmt_stack[-1].append(value_211)
                            value_212 = _Cell(True)
                            _stmt_stack[-1].append(value_212)
                            def value_213():
                                def invoke(argument0, argument1, argument2, argument3):
                                    return unit_ed7ded5195a6.fn____npm_cache_packages_e149b34141797f1bdf_ed24e5f002(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                                def clone():
                                    return value_213()
                                return _Function(unit_ed7ded5195a6.fn____npm_cache_packages_e149b34141797f1bdf_ed24e5f002, invoke, clone, state._function_code(unit_ed7ded5195a6.fn____npm_cache_packages_e149b34141797f1bdf_ed24e5f002), (state, ))
                            value_214 = _roots.keep(value_213())
                            value_215 = _Cell(value_214)
                            _stmt_stack[-1].append(value_215)
                            value_216 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSourceCallable_69742____9385e20999(state, value_208, value_209, value_210, value_211, value_212, value_215)
                            _stmt_stack[-1].append(value_216)
                            value_217 = _Cell(value_216)
                            _stmt_stack[-1].append(value_217)
                            value_218 = _roots.keep(_Vector([value_204, value_207, value_217], 3))
                            local_t2p_l4196_a86c80931f_218 = _roots.bind(_Cell(value_218))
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
                        value_220 = _roots.keep(local_t2p_l4196_a86c80931f_218)
                        value_221 = value_220
                    value_222 = _Cell(value_221)
                    _stmt_stack[-1].append(value_222)
                    value_223 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_198, value_200, value_202, value_222)
                    _stmt_stack[-1].append(value_223)
                    value_224 = value_223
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
                value_225 = local_t2p_l4176_2c010a75e2_8
                value_226 = _Cell(value_225)
                _stmt_stack[-1].append(value_226)
                value_227 = local_t2p_l4175_535f7753a5_4.get()
                _stmt_stack[-1].append(value_227)
                value_228 = _Cell(value_227)
                _stmt_stack[-1].append(value_228)
                value_229 = _Cell("options")
                _stmt_stack[-1].append(value_229)
                value_230 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_228, value_229)
                _stmt_stack[-1].append(value_230)
                value_231 = _Cell(value_230)
                _stmt_stack[-1].append(value_231)
                value_232 = _Cell("length")
                _stmt_stack[-1].append(value_232)
                value_233 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_231, value_232)
                _stmt_stack[-1].append(value_233)
                value_234 = _Cell(value_233)
                _stmt_stack[-1].append(value_234)
                value_235 = 1.0
                value_236 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_235,))
                _stmt_stack[-1].append(value_236)
                value_237 = _Cell(value_236)
                _stmt_stack[-1].append(value_237)
                value_238 = unit_232313f05355.fn_t2p_rt_core_ts_jsStrictEqual_117061____1e7d8e9286(state, value_234, value_237)
                value_239 = value_238
                value_240 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_239,))
                _stmt_stack[-1].append(value_240)
                value_241 = _Cell(value_240)
                _stmt_stack[-1].append(value_241)
                value_242 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_241)
                if value_242:
                    value_244 = local_t2p_l4175_535f7753a5_4.get()
                    _stmt_stack[-1].append(value_244)
                    value_245 = _Cell(value_244)
                    _stmt_stack[-1].append(value_245)
                    value_246 = _Cell("options")
                    _stmt_stack[-1].append(value_246)
                    value_247 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_245, value_246)
                    _stmt_stack[-1].append(value_247)
                    value_248 = _Cell(value_247)
                    _stmt_stack[-1].append(value_248)
                    value_249 = 0.0
                    value_250 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_249,))
                    _stmt_stack[-1].append(value_250)
                    value_251 = _Cell(value_250)
                    _stmt_stack[-1].append(value_251)
                    value_252 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGetKey_355090____bdef24c7ca(state, value_248, value_251)
                    _stmt_stack[-1].append(value_252)
                    value_253 = _Cell(value_252)
                    _stmt_stack[-1].append(value_253)
                    value_254 = _Cell("_zod")
                    _stmt_stack[-1].append(value_254)
                    value_255 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_253, value_254)
                    _stmt_stack[-1].append(value_255)
                    value_256 = _Cell(value_255)
                    _stmt_stack[-1].append(value_256)
                    value_257 = _Cell("run")
                    _stmt_stack[-1].append(value_257)
                    value_258 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_256, value_257)
                    _stmt_stack[-1].append(value_258)
                    value_243 = value_258
                else:
                    value_259 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_1
                    _stmt_stack[-1].append(value_259)
                    value_243 = value_259
                value_260 = _Cell(value_243)
                _stmt_stack[-1].append(value_260)
                value_261 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_226, value_260)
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
                        value_262 = local_t2p_l4174_f3975c7735_3.get()
                        _stmt_stack[-1].append(value_262)
                        value_263 = _Cell(value_262)
                        _stmt_stack[-1].append(value_263)
                        value_264 = _Cell("_zod")
                        _stmt_stack[-1].append(value_264)
                        value_265 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_263, value_264)
                        _stmt_stack[-1].append(value_265)
                        local_t2p_l4197_5c10c27231_265 = value_265
                        _roots.scopes[-1].append(local_t2p_l4197_5c10c27231_265)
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
                        value_267 = "parse"
                        value_268 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_267,))
                        local_t2p_l4198_1b4684e31d_268 = value_268
                        _roots.scopes[-1].append(local_t2p_l4198_1b4684e31d_268)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_270 = _Cell("")
                            _stmt_stack[-1].append(value_270)
                            value_271 = _Cell(2.0)
                            _stmt_stack[-1].append(value_271)
                            value_272 = _Cell("(payload, ctx) => {\n        if (first) {\n            return first(payload, ctx);\n        }\n        let async = false;\n        const results = [];\n        for (const option of def.options) {\n            const result = option._zod.run({\n                value: payload.value,\n                issues: [],\n            }, ctx);\n            if (result instanceof Promise) {\n                results.push(result);\n                async = true;\n            }\n            else {\n                if (result.issues.length === 0)\n                    return result;\n                results.push(result);\n            }\n        }\n        if (!async)\n            return handleUnionResults(results, payload, inst, ctx);\n        return Promise.all(results).then((results) => {\n            return handleUnionResults(results, payload, inst, ctx);\n        });\n    }")
                            _stmt_stack[-1].append(value_272)
                            value_273 = _Cell(False)
                            _stmt_stack[-1].append(value_273)
                            value_274 = _Cell(True)
                            _stmt_stack[-1].append(value_274)
                            value_275 = local_t2p_l4174_f3975c7735_3.get()
                            _stmt_stack[-1].append(value_275)
                            value_276 = _Cell(value_275)
                            _stmt_stack[-1].append(value_276)
                            value_277 = local_t2p_l4175_535f7753a5_4.get()
                            _stmt_stack[-1].append(value_277)
                            value_278 = _Cell(value_277)
                            _stmt_stack[-1].append(value_278)
                            value_279 = local_t2p_l4176_2c010a75e2_8
                            value_280 = _Cell(value_279)
                            _stmt_stack[-1].append(value_280)
                            def value_281(capture0, capture1, capture2):
                                def invoke(argument3, argument4, argument5, argument6):
                                    return unit_31a6101285ef.fn____npm_cache_packages_e149b34141797f1bdf_c3aea00cee(state, capture0, capture1, capture2, _Cell(argument3), _Cell(argument4), _Cell(argument5), _Cell(argument6))
                                def clone():
                                    value_282 = capture0.get()
                                    value_283 = _storage._copy_e18b50ad06c684(value_282, True)
                                    value_284 = _Cell(value_283)
                                    value_285 = capture1.get()
                                    value_286 = _storage._copy_e18b50ad06c684(value_285, True)
                                    value_287 = _Cell(value_286)
                                    value_288 = capture2.get()
                                    value_289 = _Cell(value_288)
                                    return value_281(value_284, value_287, value_289)
                                return _Function(unit_31a6101285ef.fn____npm_cache_packages_e149b34141797f1bdf_c3aea00cee, invoke, clone, state._function_code(unit_31a6101285ef.fn____npm_cache_packages_e149b34141797f1bdf_c3aea00cee), (state, capture0, capture1, capture2,))
                            value_290 = _roots.keep(value_281(value_276, value_278, value_280))
                            value_291 = _Cell(value_290)
                            _stmt_stack[-1].append(value_291)
                            value_292 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSourceCallable_69742____9385e20999(state, value_270, value_271, value_272, value_273, value_274, value_291)
                            _stmt_stack[-1].append(value_292)
                            local_t2p_l4199_b8f3c66a10_292 = value_292
                            _roots.scopes[-1].append(local_t2p_l4199_b8f3c66a10_292)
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
                            value_294 = local_t2p_l4197_5c10c27231_265
                            value_295 = _Cell(value_294)
                            _stmt_stack[-1].append(value_295)
                            value_296 = local_t2p_l4198_1b4684e31d_268
                            value_297 = _Cell(value_296)
                            _stmt_stack[-1].append(value_297)
                            value_298 = local_t2p_l4199_b8f3c66a10_292
                            value_299 = _Cell(value_298)
                            _stmt_stack[-1].append(value_299)
                            value_300 = _Cell(True)
                            _stmt_stack[-1].append(value_300)
                            value_301 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsSetKeyMode_350822____ffe83925bb(state, value_295, value_297, value_299, value_300)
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
                        value_302 = local_t2p_l4199_b8f3c66a10_292
                        value_303 = value_302
                    value_304 = _roots.keep(value_303)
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
                value_305 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _roots.operands[0].append(value_305)
                return value_305
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_e72cca3a0e = False
def fn____npm_cache_packages_e149b34141797f1bdf_e72cca3a0e(state, local_t2p_l4255_e3bc759354_0, local_t2p_l4256_29536ebe3d_1, local_t2p_l4257_da4c2f2c35_2, local_t2p_l4258_01d19f9eea_3, local_t2p_l4259_aa76fa41b1_4, local_t2p_l4260_1bc4f61d73_5, local_t2p_l4261_c92c6d500f_6, local_t2p_l4262_952a5bf17c_7):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_e72cca3a0e"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_e72cca3a0e, unit_232313f05355, unit_31a6101285ef, unit_3d0c4d3b503e, unit_4d89f1d7a209, unit_51fda80c043a, unit_73e301235121, unit_8bbb157562b1, unit_978244ecfe9e, unit_9cf40e83cb9a, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac73ed8aef22, unit_d79bc5f7d0bd, unit_de618a50001c, unit_eb829ee37b31, unit_ed7ded5195a6, unit_f27a6b9cd6f7, unit_f3e69b8f1871, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_e72cca3a0e:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_npm_zod.units.v4.core.schemas_204971f2e2.functions import part_e as unit_31a6101285ef
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_npm_zod.units.v4.core.schemas_204971f2e2.functions import part_4 as unit_ed7ded5195a6
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_e72cca3a0e = True
    with state._heap.frame(state, (local_t2p_l4255_e3bc759354_0, local_t2p_l4256_29536ebe3d_1, local_t2p_l4257_da4c2f2c35_2, local_t2p_l4258_01d19f9eea_3, local_t2p_l4259_aa76fa41b1_4, local_t2p_l4260_1bc4f61d73_5, local_t2p_l4261_c92c6d500f_6, local_t2p_l4262_952a5bf17c_7,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_9 = _Cell("async")
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(True)
                _stmt_stack[-1].append(value_10)
                value_11 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_9, value_10)
                _stmt_stack[-1].append(value_11)
                local_t2p_l4263_fa0dcd3202_11 = _roots.bind(_Cell(value_11))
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
                value_13 = _Cell("results")
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(False)
                _stmt_stack[-1].append(value_14)
                value_15 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_13, value_14)
                _stmt_stack[-1].append(value_15)
                local_t2p_l4264_ac292226d6_15 = _roots.bind(_Cell(value_15))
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
                value_17 = local_t2p_l4257_da4c2f2c35_2.get()
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_20)
                if value_21:
                    _stmt_stack.append([])
                    try:
                        value_22 = local_t2p_l4257_da4c2f2c35_2.get()
                        _stmt_stack[-1].append(value_22)
                        value_23 = _Cell(value_22)
                        _stmt_stack[-1].append(value_23)
                        value_24 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_23)
                        _stmt_stack[-1].append(value_24)
                        value_25 = _Cell(value_24)
                        _stmt_stack[-1].append(value_25)
                        value_26 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                        _stmt_stack[-1].append(value_26)
                        value_27 = _Cell(value_26)
                        _stmt_stack[-1].append(value_27)
                        with _roots.heap.scope_context:
                            try:
                                value_28 = local_t2p_l4261_c92c6d500f_6.get()
                                value_29 = _Cell(value_28)
                                value_30 = local_t2p_l4262_952a5bf17c_7.get()
                                value_31 = _Cell(value_30)
                                value_32 = _Vector([value_29, value_31], 2)
                                local_t2p_l4265_e10c4480f4_32 = _roots.bind(_Cell(value_32))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_34 = _roots.keep(local_t2p_l4265_e10c4480f4_32)
                            value_35 = value_34
                        value_36 = _Cell(value_35)
                        _stmt_stack[-1].append(value_36)
                        value_37 = _Cell("first")
                        _stmt_stack[-1].append(value_37)
                        value_38 = _Cell(True)
                        _stmt_stack[-1].append(value_38)
                        value_39 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_25, value_27, value_36, value_37, value_38)
                        _stmt_stack[-1].append(value_39)
                        raise _Return(value_39)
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
                value_40 = local_t2p_l4263_fa0dcd3202_11.get()
                _stmt_stack[-1].append(value_40)
                value_41 = _Cell(value_40)
                _stmt_stack[-1].append(value_41)
                value_42 = False
                value_43 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_42,))
                _stmt_stack[-1].append(value_43)
                value_44 = _Cell(value_43)
                _stmt_stack[-1].append(value_44)
                value_45 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_41, value_44)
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
                value_46 = local_t2p_l4264_ac292226d6_15.get()
                _stmt_stack[-1].append(value_46)
                value_47 = _Cell(value_46)
                _stmt_stack[-1].append(value_47)
                with _roots.heap.scope_context:
                    try:
                        value_48 = _Vector([], 0)
                        local_t2p_l4266_b7d53d7eaf_48 = _roots.bind(_Cell(value_48))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_50 = _roots.keep(local_t2p_l4266_b7d53d7eaf_48)
                    value_51 = value_50
                value_52 = _Cell(value_51)
                _stmt_stack[-1].append(value_52)
                value_53 = unit_73e301235121.fn_t2p_rt_core_ts_jsArrayNew_64458____3abe00c775(state, value_52)
                _stmt_stack[-1].append(value_53)
                value_54 = _Cell(value_53)
                _stmt_stack[-1].append(value_54)
                value_55 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_47, value_54)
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
                        value_56 = local_t2p_l4256_29536ebe3d_1.get()
                        _stmt_stack[-1].append(value_56)
                        value_57 = _Cell(value_56)
                        _stmt_stack[-1].append(value_57)
                        value_58 = _Cell("options")
                        _stmt_stack[-1].append(value_58)
                        value_59 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_57, value_58)
                        _stmt_stack[-1].append(value_59)
                        value_60 = _Cell(value_59)
                        _stmt_stack[-1].append(value_60)
                        value_61 = unit_de618a50001c.fn_t2p_rt_core_ts_jsForOfStart_282654____0e673d8674(state, value_60)
                        _stmt_stack[-1].append(value_61)
                        local_t2p_l4267_f1042771cb_61 = _roots.bind(_Cell(value_61))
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
                        value_63 = local_t2p_l4267_f1042771cb_61.get()
                        _stmt_stack[-1].append(value_63)
                        value_64 = _Cell(value_63)
                        _stmt_stack[-1].append(value_64)
                        value_65 = _Cell(0.0)
                        _stmt_stack[-1].append(value_65)
                        value_66 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsForOfNext_285968____797d5c4ddc(state, value_64, value_65)
                        local_t2p_l4268_6a1e7d0e44_66 = value_66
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
                        value_68 = None
                        try:
                            try:
                                with _roots.heap.statement_context:
                                    while True:
                                        try:
                                            value_70 = local_t2p_l4268_6a1e7d0e44_66
                                            value_71 = value_70 >= 0.0
                                            value_72 = value_71
                                        finally:
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        if not value_72:
                                            break
                                        try:
                                            def value_73():
                                                nonlocal local_t2p_l4268_6a1e7d0e44_66
                                                with _roots.heap.scope_context:
                                                    with _roots.heap.statement_context:
                                                        value_74 = local_t2p_l4267_f1042771cb_61.get()
                                                        _stmt_stack[-1].append(value_74)
                                                        value_75 = _Cell(value_74)
                                                        _stmt_stack[-1].append(value_75)
                                                        value_76 = local_t2p_l4268_6a1e7d0e44_66
                                                        value_77 = _Cell(value_76)
                                                        _stmt_stack[-1].append(value_77)
                                                        value_78 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsForOfAt_287495____d78341d09b(state, value_75, value_77)
                                                        _stmt_stack[-1].append(value_78)
                                                        local_t2p_l4269_8145876937_78 = value_78
                                                        _roots.scopes[-1].append(local_t2p_l4269_8145876937_78)
                                                    with _roots.heap.statement_context:
                                                        value_80 = _Cell("result")
                                                        _stmt_stack[-1].append(value_80)
                                                        value_81 = _Cell(False)
                                                        _stmt_stack[-1].append(value_81)
                                                        value_82 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_80, value_81)
                                                        _stmt_stack[-1].append(value_82)
                                                        local_t2p_l4270_0a9a859562_82 = value_82
                                                        _roots.scopes[-1].append(local_t2p_l4270_0a9a859562_82)
                                                    with _roots.heap.statement_context:
                                                        value_84 = local_t2p_l4270_0a9a859562_82
                                                        value_85 = _Cell(value_84)
                                                        _stmt_stack[-1].append(value_85)
                                                        with _roots.heap.scope_context:
                                                            with _roots.heap.statement_context:
                                                                value_86 = local_t2p_l4269_8145876937_78
                                                                value_87 = _Cell(value_86)
                                                                _stmt_stack[-1].append(value_87)
                                                                value_88 = _Cell("_zod")
                                                                _stmt_stack[-1].append(value_88)
                                                                value_89 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_87, value_88)
                                                                _stmt_stack[-1].append(value_89)
                                                                local_t2p_l4271_6545b11008_89 = value_89
                                                                _roots.scopes[-1].append(local_t2p_l4271_6545b11008_89)
                                                            with _roots.heap.statement_context:
                                                                value_91 = local_t2p_l4271_6545b11008_89
                                                                value_92 = _Cell(value_91)
                                                                _stmt_stack[-1].append(value_92)
                                                                value_93 = "run"
                                                                value_94 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_93,))
                                                                _stmt_stack[-1].append(value_94)
                                                                value_95 = _Cell(value_94)
                                                                _stmt_stack[-1].append(value_95)
                                                                value_96 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_92, value_95)
                                                                _stmt_stack[-1].append(value_96)
                                                                local_t2p_l4272_dfcda0a17f_96 = value_96
                                                                _roots.scopes[-1].append(local_t2p_l4272_dfcda0a17f_96)
                                                            with _roots.heap.statement_context:
                                                                value_98 = local_t2p_l4271_6545b11008_89
                                                                value_99 = _Cell(value_98)
                                                                _stmt_stack[-1].append(value_99)
                                                                value_100 = local_t2p_l4272_dfcda0a17f_96
                                                                value_101 = _Cell(value_100)
                                                                _stmt_stack[-1].append(value_101)
                                                                value_102 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_99, value_101)
                                                                _stmt_stack[-1].append(value_102)
                                                                local_t2p_l4273_33d9de1bca_102 = value_102
                                                                _roots.scopes[-1].append(local_t2p_l4273_33d9de1bca_102)
                                                            value_104 = local_t2p_l4273_33d9de1bca_102
                                                            value_105 = _Cell(value_104)
                                                            _stmt_stack[-1].append(value_105)
                                                            value_106 = local_t2p_l4271_6545b11008_89
                                                            value_107 = _Cell(value_106)
                                                            _stmt_stack[-1].append(value_107)
                                                            value_108 = local_t2p_l4272_dfcda0a17f_96
                                                            value_109 = _Cell(value_108)
                                                            _stmt_stack[-1].append(value_109)
                                                            with _roots.heap.scope_context:
                                                                with _roots.heap.statement_context:
                                                                    with _roots.heap.scope_context:
                                                                        with _roots.heap.statement_context:
                                                                            value_110 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsObjectNew_20922____a57459e7b5(state)
                                                                            _stmt_stack[-1].append(value_110)
                                                                            local_t2p_l4274_301e01ba8d_110 = value_110
                                                                            _roots.scopes[-1].append(local_t2p_l4274_301e01ba8d_110)
                                                                        with _roots.heap.statement_context:
                                                                            value_112 = local_t2p_l4274_301e01ba8d_110
                                                                            value_113 = _Cell(value_112)
                                                                            _stmt_stack[-1].append(value_113)
                                                                            value_114 = _Cell("value")
                                                                            _stmt_stack[-1].append(value_114)
                                                                            value_115 = local_t2p_l4261_c92c6d500f_6.get()
                                                                            _stmt_stack[-1].append(value_115)
                                                                            value_116 = _Cell(value_115)
                                                                            _stmt_stack[-1].append(value_116)
                                                                            value_117 = _Cell("value")
                                                                            _stmt_stack[-1].append(value_117)
                                                                            value_118 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_116, value_117)
                                                                            _stmt_stack[-1].append(value_118)
                                                                            value_119 = _Cell(value_118)
                                                                            _stmt_stack[-1].append(value_119)
                                                                            value_120 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_113, value_114, value_119)
                                                                        with _roots.heap.statement_context:
                                                                            value_121 = local_t2p_l4274_301e01ba8d_110
                                                                            value_122 = _Cell(value_121)
                                                                            _stmt_stack[-1].append(value_122)
                                                                            value_123 = _Cell("issues")
                                                                            _stmt_stack[-1].append(value_123)
                                                                            with _roots.heap.scope_context:
                                                                                try:
                                                                                    value_124 = _Vector([], 0)
                                                                                    local_t2p_l4275_4887de9b97_124 = _roots.bind(_Cell(value_124))
                                                                                finally:
                                                                                    if _stmt_heap.tables:
                                                                                        _stmt_heap.work += 1
                                                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                            _stmt_heap.collect()
                                                                                value_126 = _roots.keep(local_t2p_l4275_4887de9b97_124)
                                                                                value_127 = value_126
                                                                            value_128 = _Cell(value_127)
                                                                            _stmt_stack[-1].append(value_128)
                                                                            value_129 = unit_73e301235121.fn_t2p_rt_core_ts_jsArrayNew_64458____3abe00c775(state, value_128)
                                                                            _stmt_stack[-1].append(value_129)
                                                                            value_130 = _Cell(value_129)
                                                                            _stmt_stack[-1].append(value_130)
                                                                            value_131 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_122, value_123, value_130)
                                                                        value_132 = local_t2p_l4274_301e01ba8d_110
                                                                        value_133 = value_132
                                                                    value_134 = _Cell(value_133)
                                                                    _stmt_stack[-1].append(value_134)
                                                                    value_135 = local_t2p_l4262_952a5bf17c_7.get()
                                                                    _stmt_stack[-1].append(value_135)
                                                                    value_136 = _Cell(value_135)
                                                                    _stmt_stack[-1].append(value_136)
                                                                    value_137 = _roots.keep(_Vector([value_134, value_136], 2))
                                                                    local_t2p_l4276_2a9bba854d_137 = _roots.bind(_Cell(value_137))
                                                                value_139 = _roots.keep(local_t2p_l4276_2a9bba854d_137)
                                                                value_140 = value_139
                                                            value_141 = _Cell(value_140)
                                                            _stmt_stack[-1].append(value_141)
                                                            value_142 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_105, value_107, value_109, value_141)
                                                            _stmt_stack[-1].append(value_142)
                                                            value_143 = value_142
                                                        value_144 = _Cell(value_143)
                                                        _stmt_stack[-1].append(value_144)
                                                        value_145 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_85, value_144)
                                                    with _roots.heap.statement_context:
                                                        value_146 = local_t2p_l4270_0a9a859562_82
                                                        value_147 = _Cell(value_146)
                                                        _stmt_stack[-1].append(value_147)
                                                        value_148 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_147)
                                                        _stmt_stack[-1].append(value_148)
                                                        value_149 = _Cell(value_148)
                                                        _stmt_stack[-1].append(value_149)
                                                        value_150 = _Cell("Promise")
                                                        _stmt_stack[-1].append(value_150)
                                                        value_151 = _Cell(True)
                                                        _stmt_stack[-1].append(value_151)
                                                        value_152 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_150, value_151)
                                                        _stmt_stack[-1].append(value_152)
                                                        value_153 = _Cell(value_152)
                                                        _stmt_stack[-1].append(value_153)
                                                        value_154 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsInstanceOf_100539____275a957317(state, value_149, value_153)
                                                        value_155 = value_154
                                                        value_156 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_155,))
                                                        _stmt_stack[-1].append(value_156)
                                                        value_157 = _Cell(value_156)
                                                        _stmt_stack[-1].append(value_157)
                                                        value_158 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_157)
                                                        if value_158:
                                                            with _roots.heap.statement_context:
                                                                with _roots.heap.scope_context:
                                                                    with _roots.heap.statement_context:
                                                                        value_159 = local_t2p_l4264_ac292226d6_15.get()
                                                                        _stmt_stack[-1].append(value_159)
                                                                        value_160 = _Cell(value_159)
                                                                        _stmt_stack[-1].append(value_160)
                                                                        value_161 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_160)
                                                                        _stmt_stack[-1].append(value_161)
                                                                        local_t2p_l4277_f7740a64d2_161 = value_161
                                                                        _roots.scopes[-1].append(local_t2p_l4277_f7740a64d2_161)
                                                                    with _roots.heap.statement_context:
                                                                        value_163 = local_t2p_l4277_f7740a64d2_161
                                                                        value_164 = _Cell(value_163)
                                                                        _stmt_stack[-1].append(value_164)
                                                                        value_165 = "push"
                                                                        value_166 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_165,))
                                                                        _stmt_stack[-1].append(value_166)
                                                                        value_167 = _Cell(value_166)
                                                                        _stmt_stack[-1].append(value_167)
                                                                        value_168 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_164, value_167)
                                                                        _stmt_stack[-1].append(value_168)
                                                                        local_t2p_l4278_937884eb08_168 = value_168
                                                                        _roots.scopes[-1].append(local_t2p_l4278_937884eb08_168)
                                                                    with _roots.heap.statement_context:
                                                                        value_170 = local_t2p_l4277_f7740a64d2_161
                                                                        value_171 = _Cell(value_170)
                                                                        _stmt_stack[-1].append(value_171)
                                                                        value_172 = local_t2p_l4278_937884eb08_168
                                                                        value_173 = _Cell(value_172)
                                                                        _stmt_stack[-1].append(value_173)
                                                                        value_174 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_171, value_173)
                                                                        _stmt_stack[-1].append(value_174)
                                                                        local_t2p_l4279_964c692a8f_174 = value_174
                                                                        _roots.scopes[-1].append(local_t2p_l4279_964c692a8f_174)
                                                                    value_176 = local_t2p_l4279_964c692a8f_174
                                                                    value_177 = _Cell(value_176)
                                                                    _stmt_stack[-1].append(value_177)
                                                                    value_178 = local_t2p_l4277_f7740a64d2_161
                                                                    value_179 = _Cell(value_178)
                                                                    _stmt_stack[-1].append(value_179)
                                                                    value_180 = local_t2p_l4278_937884eb08_168
                                                                    value_181 = _Cell(value_180)
                                                                    _stmt_stack[-1].append(value_181)
                                                                    with _roots.heap.scope_context:
                                                                        with _roots.heap.statement_context:
                                                                            value_182 = local_t2p_l4270_0a9a859562_82
                                                                            value_183 = _Cell(value_182)
                                                                            _stmt_stack[-1].append(value_183)
                                                                            value_184 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_183)
                                                                            _stmt_stack[-1].append(value_184)
                                                                            value_185 = _Cell(value_184)
                                                                            _stmt_stack[-1].append(value_185)
                                                                            value_186 = _roots.keep(_Vector([value_185], 1))
                                                                            local_t2p_l4280_f484d919b3_186 = _roots.bind(_Cell(value_186))
                                                                        value_188 = _roots.keep(local_t2p_l4280_f484d919b3_186)
                                                                        value_189 = value_188
                                                                    value_190 = _Cell(value_189)
                                                                    _stmt_stack[-1].append(value_190)
                                                                    value_191 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_177, value_179, value_181, value_190)
                                                                    _stmt_stack[-1].append(value_191)
                                                                    value_192 = value_191
                                                            with _roots.heap.statement_context:
                                                                with _roots.heap.scope_context:
                                                                    with _roots.heap.scope_context:
                                                                        try:
                                                                            value_193 = True
                                                                            value_194 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_193,))
                                                                            local_t2p_l4281_46d64b3d15_194 = value_194
                                                                            _roots.scopes[-1].append(local_t2p_l4281_46d64b3d15_194)
                                                                        finally:
                                                                            if _stmt_heap.tables:
                                                                                _stmt_heap.work += 1
                                                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                    _stmt_heap.collect()
                                                                        with _roots.heap.statement_context:
                                                                            value_196 = local_t2p_l4263_fa0dcd3202_11.get()
                                                                            _stmt_stack[-1].append(value_196)
                                                                            value_197 = _Cell(value_196)
                                                                            _stmt_stack[-1].append(value_197)
                                                                            value_198 = local_t2p_l4281_46d64b3d15_194
                                                                            value_199 = _Cell(value_198)
                                                                            _stmt_stack[-1].append(value_199)
                                                                            value_200 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_197, value_199)
                                                                        value_201 = local_t2p_l4281_46d64b3d15_194
                                                                        value_202 = value_201
                                                                    value_203 = _roots.keep(value_202)
                                                        else:
                                                            with _roots.heap.statement_context:
                                                                with _roots.heap.scope_context:
                                                                    with _roots.heap.statement_context:
                                                                        value_204 = local_t2p_l4264_ac292226d6_15.get()
                                                                        _stmt_stack[-1].append(value_204)
                                                                        value_205 = _Cell(value_204)
                                                                        _stmt_stack[-1].append(value_205)
                                                                        value_206 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_205)
                                                                        _stmt_stack[-1].append(value_206)
                                                                        local_t2p_l4282_31a240acd7_206 = value_206
                                                                        _roots.scopes[-1].append(local_t2p_l4282_31a240acd7_206)
                                                                    with _roots.heap.statement_context:
                                                                        value_208 = local_t2p_l4282_31a240acd7_206
                                                                        value_209 = _Cell(value_208)
                                                                        _stmt_stack[-1].append(value_209)
                                                                        value_210 = "push"
                                                                        value_211 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_210,))
                                                                        _stmt_stack[-1].append(value_211)
                                                                        value_212 = _Cell(value_211)
                                                                        _stmt_stack[-1].append(value_212)
                                                                        value_213 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_209, value_212)
                                                                        _stmt_stack[-1].append(value_213)
                                                                        local_t2p_l4283_c7fccaae41_213 = value_213
                                                                        _roots.scopes[-1].append(local_t2p_l4283_c7fccaae41_213)
                                                                    with _roots.heap.statement_context:
                                                                        value_215 = local_t2p_l4282_31a240acd7_206
                                                                        value_216 = _Cell(value_215)
                                                                        _stmt_stack[-1].append(value_216)
                                                                        value_217 = local_t2p_l4283_c7fccaae41_213
                                                                        value_218 = _Cell(value_217)
                                                                        _stmt_stack[-1].append(value_218)
                                                                        value_219 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_216, value_218)
                                                                        _stmt_stack[-1].append(value_219)
                                                                        local_t2p_l4284_dab42161b0_219 = value_219
                                                                        _roots.scopes[-1].append(local_t2p_l4284_dab42161b0_219)
                                                                    value_221 = local_t2p_l4284_dab42161b0_219
                                                                    value_222 = _Cell(value_221)
                                                                    _stmt_stack[-1].append(value_222)
                                                                    value_223 = local_t2p_l4282_31a240acd7_206
                                                                    value_224 = _Cell(value_223)
                                                                    _stmt_stack[-1].append(value_224)
                                                                    value_225 = local_t2p_l4283_c7fccaae41_213
                                                                    value_226 = _Cell(value_225)
                                                                    _stmt_stack[-1].append(value_226)
                                                                    with _roots.heap.scope_context:
                                                                        with _roots.heap.statement_context:
                                                                            value_227 = local_t2p_l4270_0a9a859562_82
                                                                            value_228 = _Cell(value_227)
                                                                            _stmt_stack[-1].append(value_228)
                                                                            value_229 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_228)
                                                                            _stmt_stack[-1].append(value_229)
                                                                            value_230 = _Cell(value_229)
                                                                            _stmt_stack[-1].append(value_230)
                                                                            value_231 = _roots.keep(_Vector([value_230], 1))
                                                                            local_t2p_l4285_a52ad4008d_231 = _roots.bind(_Cell(value_231))
                                                                        value_233 = _roots.keep(local_t2p_l4285_a52ad4008d_231)
                                                                        value_234 = value_233
                                                                    value_235 = _Cell(value_234)
                                                                    _stmt_stack[-1].append(value_235)
                                                                    value_236 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_222, value_224, value_226, value_235)
                                                                    _stmt_stack[-1].append(value_236)
                                                                    value_237 = value_236
                                            value_73()
                                        except _Continue:
                                            pass
                                        except _Break:
                                            break
                                        try:
                                            def value_238():
                                                nonlocal local_t2p_l4268_6a1e7d0e44_66
                                                _stmt_stack.append([])
                                                try:
                                                    value_239 = local_t2p_l4267_f1042771cb_61.get()
                                                    _stmt_stack[-1].append(value_239)
                                                    value_240 = _Cell(value_239)
                                                    _stmt_stack[-1].append(value_240)
                                                    value_241 = local_t2p_l4268_6a1e7d0e44_66
                                                    value_242 = value_241 + 1.0
                                                    value_243 = _Cell(value_242)
                                                    _stmt_stack[-1].append(value_243)
                                                    value_244 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsForOfNext_285968____797d5c4ddc(state, value_240, value_243)
                                                    local_t2p_l4268_6a1e7d0e44_66 = value_244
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
                                            value_238()
                                        except _Continue:
                                            continue
                                        except _Break:
                                            break
                            except _Thrown as value_69:
                                if value_69.type_key == "_exception_e18b50ad06c684":
                                    with _roots.heap.scope_context:
                                        local_t2p_l4286_514436db6c_244 = _roots.bind(_Cell(value_69.value))
                                        with _roots.heap.statement_context:
                                            value_246 = None
                                            try:
                                                try:
                                                    def value_248():
                                                        nonlocal local_t2p_l4268_6a1e7d0e44_66
                                                        with _roots.heap.statement_context:
                                                            value_249 = local_t2p_l4267_f1042771cb_61.get()
                                                            _stmt_stack[-1].append(value_249)
                                                            value_250 = _Cell(value_249)
                                                            _stmt_stack[-1].append(value_250)
                                                            value_251 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsForOfClose_285116____88fcd48c70(state, value_250)
                                                    value_248()
                                                except _Thrown as value_247:
                                                    if value_247.type_key == "_exception_e18b50ad06c684":
                                                        with _roots.heap.scope_context:
                                                            local_t2p_l4287_78a9bb7e94_251 = _roots.bind(_Cell(value_247.value))
                                                    else:
                                                        raise
                                            except BaseException as value_247:
                                                value_246 = value_247
                                            if not isinstance(value_246, (_Exit, _Abort)):
                                                try:
                                                    with _Unwinding(state, value_246):
                                                        pass
                                                except BaseException as value_247:
                                                    value_246 = value_247
                                            if value_246 is not None:
                                                raise value_246
                                        _stmt_stack.append([])
                                        try:
                                            value_253 = local_t2p_l4286_514436db6c_244.get()
                                            _stmt_stack[-1].append(value_253)
                                            raise _Thrown("_exception_e18b50ad06c684", value_253, True)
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
                        except BaseException as value_69:
                            value_68 = value_69
                        if not isinstance(value_68, (_Exit, _Abort)):
                            try:
                                with _Unwinding(state, value_68):
                                    _stmt_stack.append([])
                                    try:
                                        value_254 = local_t2p_l4267_f1042771cb_61.get()
                                        _stmt_stack[-1].append(value_254)
                                        value_255 = _Cell(value_254)
                                        _stmt_stack[-1].append(value_255)
                                        value_256 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsForOfClose_285116____88fcd48c70(state, value_255)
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
                            except BaseException as value_69:
                                value_68 = value_69
                        if value_68 is not None:
                            raise value_68
            _stmt_stack.append([])
            try:
                value_257 = local_t2p_l4263_fa0dcd3202_11.get()
                _stmt_stack[-1].append(value_257)
                value_258 = _Cell(value_257)
                _stmt_stack[-1].append(value_258)
                value_259 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_258)
                _stmt_stack[-1].append(value_259)
                value_260 = _Cell(value_259)
                _stmt_stack[-1].append(value_260)
                value_261 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_260)
                value_262 = not (value_261)
                value_263 = value_262
                value_264 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_263,))
                _stmt_stack[-1].append(value_264)
                value_265 = _Cell(value_264)
                _stmt_stack[-1].append(value_265)
                value_266 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_265)
                if value_266:
                    _stmt_stack.append([])
                    try:
                        value_267 = _Cell("___npm_cache_packages_e149b34141797f1bdf7181e56e30667a353ec3e85b0e7585c78692f24071ee73c11dc3b64aa3dba401bcb276dd83e5ec7b8a5179f47df2182316020c088fd484_package_v4_core_schemas_js:49913")
                        _stmt_stack[-1].append(value_267)
                        value_268 = _Cell("handleExclusiveUnionResults")
                        _stmt_stack[-1].append(value_268)
                        value_269 = _Cell(4.0)
                        _stmt_stack[-1].append(value_269)
                        value_270 = _Cell("function handleExclusiveUnionResults(results, final, inst, ctx) {\n    const matches = [];\n    for (let i = 0; i < results.length; i++) {\n        if (results[i].issues.length === 0)\n            matches.push(i);\n    }\n    if (matches.length === 1) {\n        final.value = results[matches[0]].value;\n        return final;\n    }\n    if (matches.length === 0) {\n        // No matches - same as regular union\n        final.issues.push({\n            code: \"invalid_union\",\n            input: final.value,\n            inst,\n            errors: results.map((result) => result.issues.map((iss) => util.finalizeIssue(iss, ctx, core.config()))),\n        });\n    }\n    else {\n        // Multiple matches - exclusive union failure\n        final.issues.push({\n            code: \"invalid_union\",\n            input: final.value,\n            inst,\n            errors: [],\n            inclusive: false,\n            matches,\n        });\n    }\n    return final;\n}")
                        _stmt_stack[-1].append(value_270)
                        value_271 = _Cell(True)
                        _stmt_stack[-1].append(value_271)
                        value_272 = _Cell(True)
                        _stmt_stack[-1].append(value_272)
                        def value_273():
                            def invoke(argument0, argument1, argument2, argument3):
                                return unit_31a6101285ef.fn____npm_cache_packages_e149b34141797f1bdf_04644518fb(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                            def clone():
                                return value_273()
                            return _Function(unit_31a6101285ef.fn____npm_cache_packages_e149b34141797f1bdf_04644518fb, invoke, clone, state._function_code(unit_31a6101285ef.fn____npm_cache_packages_e149b34141797f1bdf_04644518fb), (state, ))
                        value_274 = _roots.keep(value_273())
                        value_275 = _Cell(value_274)
                        _stmt_stack[-1].append(value_275)
                        value_276 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_a11e3bfdc4(state, value_267, value_268, value_269, value_270, value_271, value_272, value_275)
                        _stmt_stack[-1].append(value_276)
                        value_277 = _Cell(value_276)
                        _stmt_stack[-1].append(value_277)
                        value_278 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                        _stmt_stack[-1].append(value_278)
                        value_279 = _Cell(value_278)
                        _stmt_stack[-1].append(value_279)
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                value_280 = local_t2p_l4264_ac292226d6_15.get()
                                _stmt_stack[-1].append(value_280)
                                value_281 = _Cell(value_280)
                                _stmt_stack[-1].append(value_281)
                                value_282 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_281)
                                _stmt_stack[-1].append(value_282)
                                value_283 = _Cell(value_282)
                                _stmt_stack[-1].append(value_283)
                                value_284 = local_t2p_l4261_c92c6d500f_6.get()
                                _stmt_stack[-1].append(value_284)
                                value_285 = _Cell(value_284)
                                _stmt_stack[-1].append(value_285)
                                value_286 = local_t2p_l4255_e3bc759354_0.get()
                                _stmt_stack[-1].append(value_286)
                                value_287 = _Cell(value_286)
                                _stmt_stack[-1].append(value_287)
                                value_288 = local_t2p_l4262_952a5bf17c_7.get()
                                _stmt_stack[-1].append(value_288)
                                value_289 = _Cell(value_288)
                                _stmt_stack[-1].append(value_289)
                                value_290 = _roots.keep(_Vector([value_283, value_285, value_287, value_289], 4))
                                local_t2p_l4288_bb71eeed3c_290 = _roots.bind(_Cell(value_290))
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
                            value_292 = _roots.keep(local_t2p_l4288_bb71eeed3c_290)
                            value_293 = value_292
                        value_294 = _Cell(value_293)
                        _stmt_stack[-1].append(value_294)
                        value_295 = _Cell("handleExclusiveUnionResults")
                        _stmt_stack[-1].append(value_295)
                        value_296 = _Cell(True)
                        _stmt_stack[-1].append(value_296)
                        value_297 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_277, value_279, value_294, value_295, value_296)
                        _stmt_stack[-1].append(value_297)
                        raise _Return(value_297)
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
                                value_298 = _Cell("Promise")
                                _stmt_stack[-1].append(value_298)
                                value_299 = _Cell(True)
                                _stmt_stack[-1].append(value_299)
                                value_300 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_298, value_299)
                                _stmt_stack[-1].append(value_300)
                                local_t2p_l4289_96c43f19d3_300 = value_300
                                _roots.scopes[-1].append(local_t2p_l4289_96c43f19d3_300)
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
                                value_302 = local_t2p_l4289_96c43f19d3_300
                                value_303 = _Cell(value_302)
                                _stmt_stack[-1].append(value_303)
                                value_304 = "all"
                                value_305 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_304,))
                                _stmt_stack[-1].append(value_305)
                                value_306 = _Cell(value_305)
                                _stmt_stack[-1].append(value_306)
                                value_307 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_303, value_306)
                                _stmt_stack[-1].append(value_307)
                                local_t2p_l4290_48f6d03f1f_307 = value_307
                                _roots.scopes[-1].append(local_t2p_l4290_48f6d03f1f_307)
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
                                value_309 = local_t2p_l4289_96c43f19d3_300
                                value_310 = _Cell(value_309)
                                _stmt_stack[-1].append(value_310)
                                value_311 = local_t2p_l4290_48f6d03f1f_307
                                value_312 = _Cell(value_311)
                                _stmt_stack[-1].append(value_312)
                                value_313 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_310, value_312)
                                _stmt_stack[-1].append(value_313)
                                local_t2p_l4291_a93d966478_313 = value_313
                                _roots.scopes[-1].append(local_t2p_l4291_a93d966478_313)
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
                            value_315 = local_t2p_l4291_a93d966478_313
                            value_316 = _Cell(value_315)
                            _stmt_stack[-1].append(value_316)
                            value_317 = local_t2p_l4289_96c43f19d3_300
                            value_318 = _Cell(value_317)
                            _stmt_stack[-1].append(value_318)
                            value_319 = local_t2p_l4290_48f6d03f1f_307
                            value_320 = _Cell(value_319)
                            _stmt_stack[-1].append(value_320)
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    value_321 = local_t2p_l4264_ac292226d6_15.get()
                                    _stmt_stack[-1].append(value_321)
                                    value_322 = _Cell(value_321)
                                    _stmt_stack[-1].append(value_322)
                                    value_323 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_322)
                                    _stmt_stack[-1].append(value_323)
                                    value_324 = _Cell(value_323)
                                    _stmt_stack[-1].append(value_324)
                                    value_325 = _roots.keep(_Vector([value_324], 1))
                                    local_t2p_l4292_f2f1684746_325 = _roots.bind(_Cell(value_325))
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
                                value_327 = _roots.keep(local_t2p_l4292_f2f1684746_325)
                                value_328 = value_327
                            value_329 = _Cell(value_328)
                            _stmt_stack[-1].append(value_329)
                            value_330 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_316, value_318, value_320, value_329)
                            _stmt_stack[-1].append(value_330)
                            value_331 = value_330
                        local_t2p_l4293_e9a95daf35_331 = value_331
                        _roots.scopes[-1].append(local_t2p_l4293_e9a95daf35_331)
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
                        value_333 = local_t2p_l4293_e9a95daf35_331
                        value_334 = _Cell(value_333)
                        _stmt_stack[-1].append(value_334)
                        value_335 = "then"
                        value_336 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_335,))
                        _stmt_stack[-1].append(value_336)
                        value_337 = _Cell(value_336)
                        _stmt_stack[-1].append(value_337)
                        value_338 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_334, value_337)
                        _stmt_stack[-1].append(value_338)
                        local_t2p_l4294_6c49dd3e9d_338 = value_338
                        _roots.scopes[-1].append(local_t2p_l4294_6c49dd3e9d_338)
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
                        value_340 = local_t2p_l4293_e9a95daf35_331
                        value_341 = _Cell(value_340)
                        _stmt_stack[-1].append(value_341)
                        value_342 = local_t2p_l4294_6c49dd3e9d_338
                        value_343 = _Cell(value_342)
                        _stmt_stack[-1].append(value_343)
                        value_344 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_341, value_343)
                        _stmt_stack[-1].append(value_344)
                        local_t2p_l4295_72d754f6b5_344 = value_344
                        _roots.scopes[-1].append(local_t2p_l4295_72d754f6b5_344)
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
                    value_346 = local_t2p_l4295_72d754f6b5_344
                    value_347 = _Cell(value_346)
                    _stmt_stack[-1].append(value_347)
                    value_348 = local_t2p_l4293_e9a95daf35_331
                    value_349 = _Cell(value_348)
                    _stmt_stack[-1].append(value_349)
                    value_350 = local_t2p_l4294_6c49dd3e9d_338
                    value_351 = _Cell(value_350)
                    _stmt_stack[-1].append(value_351)
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_352 = _Cell("")
                            _stmt_stack[-1].append(value_352)
                            value_353 = _Cell(1.0)
                            _stmt_stack[-1].append(value_353)
                            value_354 = _Cell("(results) => {\n            return handleExclusiveUnionResults(results, payload, inst, ctx);\n        }")
                            _stmt_stack[-1].append(value_354)
                            value_355 = _Cell(False)
                            _stmt_stack[-1].append(value_355)
                            value_356 = _Cell(True)
                            _stmt_stack[-1].append(value_356)
                            value_357 = local_t2p_l4255_e3bc759354_0.get()
                            _stmt_stack[-1].append(value_357)
                            value_358 = _Cell(value_357)
                            _stmt_stack[-1].append(value_358)
                            value_359 = local_t2p_l4261_c92c6d500f_6.get()
                            _stmt_stack[-1].append(value_359)
                            value_360 = _Cell(value_359)
                            _stmt_stack[-1].append(value_360)
                            value_361 = local_t2p_l4262_952a5bf17c_7.get()
                            _stmt_stack[-1].append(value_361)
                            value_362 = _Cell(value_361)
                            _stmt_stack[-1].append(value_362)
                            def value_363(capture0, capture1, capture2):
                                def invoke(argument3, argument4, argument5, argument6):
                                    return unit_ed7ded5195a6.fn____npm_cache_packages_e149b34141797f1bdf_5437a3a5fe(state, capture0, capture1, capture2, _Cell(argument3), _Cell(argument4), _Cell(argument5), _Cell(argument6))
                                def clone():
                                    value_364 = capture0.get()
                                    value_365 = _storage._copy_e18b50ad06c684(value_364, True)
                                    value_366 = _Cell(value_365)
                                    value_367 = capture1.get()
                                    value_368 = _storage._copy_e18b50ad06c684(value_367, True)
                                    value_369 = _Cell(value_368)
                                    value_370 = capture2.get()
                                    value_371 = _storage._copy_e18b50ad06c684(value_370, True)
                                    value_372 = _Cell(value_371)
                                    return value_363(value_366, value_369, value_372)
                                return _Function(unit_ed7ded5195a6.fn____npm_cache_packages_e149b34141797f1bdf_5437a3a5fe, invoke, clone, state._function_code(unit_ed7ded5195a6.fn____npm_cache_packages_e149b34141797f1bdf_5437a3a5fe), (state, capture0, capture1, capture2,))
                            value_373 = _roots.keep(value_363(value_358, value_360, value_362))
                            value_374 = _Cell(value_373)
                            _stmt_stack[-1].append(value_374)
                            value_375 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSourceCallable_69742____9385e20999(state, value_352, value_353, value_354, value_355, value_356, value_374)
                            _stmt_stack[-1].append(value_375)
                            value_376 = _Cell(value_375)
                            _stmt_stack[-1].append(value_376)
                            value_377 = _roots.keep(_Vector([value_376], 1))
                            local_t2p_l4296_4536c748fc_377 = _roots.bind(_Cell(value_377))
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
                        value_379 = _roots.keep(local_t2p_l4296_4536c748fc_377)
                        value_380 = value_379
                    value_381 = _Cell(value_380)
                    _stmt_stack[-1].append(value_381)
                    value_382 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_347, value_349, value_351, value_381)
                    _stmt_stack[-1].append(value_382)
                    value_383 = value_382
                raise _Return(value_383)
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
                value_384 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_384)
                raise _Return(value_384)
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_5ba395d565 = False
def fn____npm_cache_packages_e149b34141797f1bdf_5ba395d565(state, local_t2p_l4401_57c725273b_0, local_t2p_l4402_077efa9bba_1, local_t2p_l4403_74a76124b8_2, local_t2p_l4404_ab29c744fa_3):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_5ba395d565"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_5ba395d565, unit_c5fed1039dd5, unit_fb61c2c6814e
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_5ba395d565:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_npm_zod.units.v4.core.schemas_204971f2e2.functions import part_7 as unit_fb61c2c6814e
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_5ba395d565 = True
    with state._heap.frame(state, (local_t2p_l4401_57c725273b_0, local_t2p_l4402_077efa9bba_1, local_t2p_l4403_74a76124b8_2, local_t2p_l4404_ab29c744fa_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l4404_ab29c744fa_3.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l4401_57c725273b_0.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l4402_077efa9bba_1.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l4404_ab29c744fa_3.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(0.0)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_12, value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = unit_fb61c2c6814e.fn____npm_cache_packages_e149b34141797f1bdf_0a4368b446(state, value_6, value_8, value_10, value_15)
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_b168e90c75 = False
def fn____npm_cache_packages_e149b34141797f1bdf_b168e90c75(state, local_t2p_l4437_65bde3bdfe_0, local_t2p_l4438_338a094948_1, local_t2p_l4439_185b0a5e71_2, local_t2p_l4440_a7a454cab8_3, local_t2p_l4441_5b963ab194_4):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_b168e90c75"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_b168e90c75, unit_232313f05355, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac73ed8aef22, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f3e69b8f1871
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_b168e90c75:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_b168e90c75 = True
    with state._heap.frame(state, (local_t2p_l4437_65bde3bdfe_0, local_t2p_l4438_338a094948_1, local_t2p_l4439_185b0a5e71_2, local_t2p_l4440_a7a454cab8_3, local_t2p_l4441_5b963ab194_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_6 = local_t2p_l4437_65bde3bdfe_0.get()
                        _stmt_stack[-1].append(value_6)
                        value_7 = _Cell(value_6)
                        _stmt_stack[-1].append(value_7)
                        value_8 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_7)
                        _stmt_stack[-1].append(value_8)
                        value_9 = _Cell(value_8)
                        _stmt_stack[-1].append(value_9)
                        value_10 = _Cell("value")
                        _stmt_stack[-1].append(value_10)
                        value_11 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_9, value_10)
                        _stmt_stack[-1].append(value_11)
                        local_t2p_l4442_47b25af060_11 = value_11
                        _roots.scopes[-1].append(local_t2p_l4442_47b25af060_11)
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
                        value_13 = local_t2p_l4442_47b25af060_11
                        value_14 = _Cell(value_13)
                        _stmt_stack[-1].append(value_14)
                        value_15 = "get"
                        value_16 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_15,))
                        _stmt_stack[-1].append(value_16)
                        value_17 = _Cell(value_16)
                        _stmt_stack[-1].append(value_17)
                        value_18 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_14, value_17)
                        _stmt_stack[-1].append(value_18)
                        local_t2p_l4443_34c0fa8164_18 = value_18
                        _roots.scopes[-1].append(local_t2p_l4443_34c0fa8164_18)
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
                        value_20 = local_t2p_l4442_47b25af060_11
                        value_21 = _Cell(value_20)
                        _stmt_stack[-1].append(value_21)
                        value_22 = local_t2p_l4443_34c0fa8164_18
                        value_23 = _Cell(value_22)
                        _stmt_stack[-1].append(value_23)
                        value_24 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_21, value_23)
                        _stmt_stack[-1].append(value_24)
                        local_t2p_l4444_06de83821a_24 = value_24
                        _roots.scopes[-1].append(local_t2p_l4444_06de83821a_24)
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
                    value_26 = local_t2p_l4444_06de83821a_24
                    value_27 = _Cell(value_26)
                    _stmt_stack[-1].append(value_27)
                    value_28 = local_t2p_l4442_47b25af060_11
                    value_29 = _Cell(value_28)
                    _stmt_stack[-1].append(value_29)
                    value_30 = local_t2p_l4443_34c0fa8164_18
                    value_31 = _Cell(value_30)
                    _stmt_stack[-1].append(value_31)
                    with _roots.heap.scope_context:
                        try:
                            value_32 = local_t2p_l4441_5b963ab194_4.get()
                            value_33 = _Cell(value_32)
                            value_34 = _Vector([value_33], 1)
                            local_t2p_l4445_7c1a290d47_34 = _roots.bind(_Cell(value_34))
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_36 = _roots.keep(local_t2p_l4445_7c1a290d47_34)
                        value_37 = value_36
                    value_38 = _Cell(value_37)
                    _stmt_stack[-1].append(value_38)
                    value_39 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_27, value_29, value_31, value_38)
                    _stmt_stack[-1].append(value_39)
                    value_40 = value_39
                value_41 = _Cell(value_40)
                _stmt_stack[-1].append(value_41)
                value_42 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_1
                _stmt_stack[-1].append(value_42)
                value_43 = _Cell(value_42)
                _stmt_stack[-1].append(value_43)
                value_44 = unit_232313f05355.fn_t2p_rt_core_ts_jsStrictEqual_117061____1e7d8e9286(state, value_41, value_43)
                value_45 = not (value_44)
                value_46 = value_45
                value_47 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_46,))
                _stmt_stack[-1].append(value_47)
                _roots.operands[0].append(value_47)
                return value_47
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_45579643b1 = False
def fn____npm_cache_packages_e149b34141797f1bdf_45579643b1(state, local_t2p_l4512_8901e9e97c_0, local_t2p_l4513_a5a22d5d4c_1, local_t2p_l4514_187b46dc8e_2, local_t2p_l4515_1f396b7a81_3, local_t2p_l4516_251b3b81f4_4):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_45579643b1"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_45579643b1, unit_15117e683c2d, unit_2128f912f635, unit_27fa1200fdb8, unit_4d89f1d7a209, unit_5f1acd6a945c, unit_7b3fe7ddb961, unit_a3f5c78ce292, unit_ac73ed8aef22, unit_cf4162918c00, unit_d2a563a02b60, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f3e69b8f1871, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_45579643b1:
        from pcc_npm_zod.units.v4.core.schemas_204971f2e2.functions import part_0 as unit_15117e683c2d
        from pcc_npm_zod.units.v4.core.schemas_204971f2e2.functions import part_c as unit_2128f912f635
        from pcc_npm_zod.units.v4.core import util_ddfb7f8cc2 as unit_27fa1200fdb8
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_npm_zod.units.v4.core import schemas_204971f2e2 as unit_cf4162918c00
        from pcc_npm_zod.units.v4.core.schemas_204971f2e2.functions import part_9 as unit_d2a563a02b60
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_45579643b1 = True
    with state._heap.frame(state, (local_t2p_l4512_8901e9e97c_0, local_t2p_l4513_a5a22d5d4c_1, local_t2p_l4514_187b46dc8e_2, local_t2p_l4515_1f396b7a81_3, local_t2p_l4516_251b3b81f4_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_6 = _Cell("_super")
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(False)
                _stmt_stack[-1].append(value_7)
                value_8 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_6, value_7)
                _stmt_stack[-1].append(value_8)
                local_t2p_l4517_45ab38a1bf_8 = value_8
                _roots.scopes[-1].append(local_t2p_l4517_45ab38a1bf_8)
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
                value_10 = _Cell("disc")
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(False)
                _stmt_stack[-1].append(value_11)
                value_12 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_10, value_11)
                _stmt_stack[-1].append(value_12)
                local_t2p_l4518_62c946d6df_12 = value_12
                _roots.scopes[-1].append(local_t2p_l4518_62c946d6df_12)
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
                        value_14 = local_t2p_l4516_251b3b81f4_4.get()
                        local_t2p_l4519_5a986f3b5e_14 = value_14
                        _roots.scopes[-1].append(local_t2p_l4519_5a986f3b5e_14)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    try:
                        value_16 = "inclusive"
                        value_17 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_16,))
                        local_t2p_l4520_7aa8b0a0b9_17 = value_17
                        _roots.scopes[-1].append(local_t2p_l4520_7aa8b0a0b9_17)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    with _roots.heap.scope_context:
                        try:
                            value_19 = False
                            value_20 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_19,))
                            local_t2p_l4521_65b85de87a_20 = value_20
                            _roots.scopes[-1].append(local_t2p_l4521_65b85de87a_20)
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_22 = local_t2p_l4519_5a986f3b5e_14
                            value_23 = _Cell(value_22)
                            _stmt_stack[-1].append(value_23)
                            value_24 = local_t2p_l4520_7aa8b0a0b9_17
                            value_25 = _Cell(value_24)
                            _stmt_stack[-1].append(value_25)
                            value_26 = local_t2p_l4521_65b85de87a_20
                            value_27 = _Cell(value_26)
                            _stmt_stack[-1].append(value_27)
                            value_28 = _Cell(True)
                            _stmt_stack[-1].append(value_28)
                            value_29 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsSetKeyMode_350822____ffe83925bb(state, value_23, value_25, value_27, value_28)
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
                        value_30 = local_t2p_l4521_65b85de87a_20
                        value_31 = value_30
                    value_32 = _roots.keep(value_31)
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
                        value_33 = state.global____npm_cache_packages_e149b34141797f1bdf_99733d6015.get()
                        _stmt_stack[-1].append(value_33)
                        value_34 = _Cell(value_33)
                        _stmt_stack[-1].append(value_34)
                        value_35 = _Cell("$ZodUnion")
                        _stmt_stack[-1].append(value_35)
                        value_36 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_34, value_35)
                        _stmt_stack[-1].append(value_36)
                        local_t2p_l4522_38adb4a76a_36 = value_36
                        _roots.scopes[-1].append(local_t2p_l4522_38adb4a76a_36)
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
                        value_38 = local_t2p_l4522_38adb4a76a_36
                        value_39 = _Cell(value_38)
                        _stmt_stack[-1].append(value_39)
                        value_40 = "init"
                        value_41 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_40,))
                        _stmt_stack[-1].append(value_41)
                        value_42 = _Cell(value_41)
                        _stmt_stack[-1].append(value_42)
                        value_43 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_39, value_42)
                        _stmt_stack[-1].append(value_43)
                        local_t2p_l4523_58a5d498cf_43 = value_43
                        _roots.scopes[-1].append(local_t2p_l4523_58a5d498cf_43)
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
                        value_45 = local_t2p_l4522_38adb4a76a_36
                        value_46 = _Cell(value_45)
                        _stmt_stack[-1].append(value_46)
                        value_47 = local_t2p_l4523_58a5d498cf_43
                        value_48 = _Cell(value_47)
                        _stmt_stack[-1].append(value_48)
                        value_49 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_46, value_48)
                        _stmt_stack[-1].append(value_49)
                        local_t2p_l4524_47be673dc3_49 = value_49
                        _roots.scopes[-1].append(local_t2p_l4524_47be673dc3_49)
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
                    value_51 = local_t2p_l4524_47be673dc3_49
                    value_52 = _Cell(value_51)
                    _stmt_stack[-1].append(value_52)
                    value_53 = local_t2p_l4522_38adb4a76a_36
                    value_54 = _Cell(value_53)
                    _stmt_stack[-1].append(value_54)
                    value_55 = local_t2p_l4523_58a5d498cf_43
                    value_56 = _Cell(value_55)
                    _stmt_stack[-1].append(value_56)
                    with _roots.heap.scope_context:
                        try:
                            value_57 = local_t2p_l4515_1f396b7a81_3.get()
                            value_58 = _Cell(value_57)
                            value_59 = local_t2p_l4516_251b3b81f4_4.get()
                            value_60 = _Cell(value_59)
                            value_61 = _Vector([value_58, value_60], 2)
                            local_t2p_l4525_1d068e4d55_61 = _roots.bind(_Cell(value_61))
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_63 = _roots.keep(local_t2p_l4525_1d068e4d55_61)
                        value_64 = value_63
                    value_65 = _Cell(value_64)
                    _stmt_stack[-1].append(value_65)
                    value_66 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_52, value_54, value_56, value_65)
                    _stmt_stack[-1].append(value_66)
                    value_67 = value_66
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
                value_68 = local_t2p_l4517_45ab38a1bf_8
                value_69 = _Cell(value_68)
                _stmt_stack[-1].append(value_69)
                value_70 = local_t2p_l4515_1f396b7a81_3.get()
                _stmt_stack[-1].append(value_70)
                value_71 = _Cell(value_70)
                _stmt_stack[-1].append(value_71)
                value_72 = _Cell("_zod")
                _stmt_stack[-1].append(value_72)
                value_73 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_71, value_72)
                _stmt_stack[-1].append(value_73)
                value_74 = _Cell(value_73)
                _stmt_stack[-1].append(value_74)
                value_75 = _Cell("parse")
                _stmt_stack[-1].append(value_75)
                value_76 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_74, value_75)
                _stmt_stack[-1].append(value_76)
                value_77 = _Cell(value_76)
                _stmt_stack[-1].append(value_77)
                value_78 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_69, value_77)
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
                        value_79 = state.global____npm_cache_packages_e149b34141797f1bdf_c2a4b062bd.get()
                        _stmt_stack[-1].append(value_79)
                        value_80 = _Cell(value_79)
                        _stmt_stack[-1].append(value_80)
                        value_81 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleGetName_7e1a8f3bbb(state, value_80)
                        _stmt_stack[-1].append(value_81)
                        local_t2p_l4526_0baa56d533_81 = value_81
                        _roots.scopes[-1].append(local_t2p_l4526_0baa56d533_81)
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
                        value_83 = local_t2p_l4526_0baa56d533_81
                        value_84 = _Cell(value_83)
                        _stmt_stack[-1].append(value_84)
                        value_85 = "defineLazyInternal"
                        value_86 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_85,))
                        _stmt_stack[-1].append(value_86)
                        value_87 = _Cell(value_86)
                        _stmt_stack[-1].append(value_87)
                        value_88 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_84, value_87)
                        _stmt_stack[-1].append(value_88)
                        local_t2p_l4527_e616fceab3_88 = value_88
                        _roots.scopes[-1].append(local_t2p_l4527_e616fceab3_88)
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
                        value_90 = local_t2p_l4526_0baa56d533_81
                        value_91 = _Cell(value_90)
                        _stmt_stack[-1].append(value_91)
                        value_92 = local_t2p_l4527_e616fceab3_88
                        value_93 = _Cell(value_92)
                        _stmt_stack[-1].append(value_93)
                        value_94 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_91, value_93)
                        _stmt_stack[-1].append(value_94)
                        local_t2p_l4528_44b22341f4_94 = value_94
                        _roots.scopes[-1].append(local_t2p_l4528_44b22341f4_94)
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
                    value_96 = local_t2p_l4528_44b22341f4_94
                    value_97 = _Cell(value_96)
                    _stmt_stack[-1].append(value_97)
                    value_98 = local_t2p_l4526_0baa56d533_81
                    value_99 = _Cell(value_98)
                    _stmt_stack[-1].append(value_99)
                    value_100 = local_t2p_l4527_e616fceab3_88
                    value_101 = _Cell(value_100)
                    _stmt_stack[-1].append(value_101)
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_102 = local_t2p_l4515_1f396b7a81_3.get()
                            _stmt_stack[-1].append(value_102)
                            value_103 = _Cell(value_102)
                            _stmt_stack[-1].append(value_103)
                            value_104 = "propValues"
                            value_105 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_104,))
                            _stmt_stack[-1].append(value_105)
                            value_106 = _Cell(value_105)
                            _stmt_stack[-1].append(value_106)
                            value_107 = _Cell("")
                            _stmt_stack[-1].append(value_107)
                            value_108 = _Cell(1.0)
                            _stmt_stack[-1].append(value_108)
                            value_109 = _Cell("(zod) => {\n        const propValues = {};\n        let undefinedCount = 0;\n        for (const option of zod.def.options) {\n            const pv = option._zod.propValues;\n            if (!pv || Object.keys(pv).length === 0)\n                throw new Error(`Invalid discriminated union option at index \"${zod.def.options.indexOf(option)}\"`);\n            if (pv[zod.def.discriminator]?.has(undefined))\n                undefinedCount++;\n            for (const [k, v] of Object.entries(pv)) {\n                if (!Object.prototype.hasOwnProperty.call(propValues, k)) {\n                    util.assignProp(propValues, k, new Set());\n                }\n                for (const val of v) {\n                    propValues[k].add(val);\n                }\n            }\n        }\n        if (!zod.def.unionFallback && undefinedCount > 1)\n            propValues[zod.def.discriminator]?.delete(undefined);\n        return propValues;\n    }")
                            _stmt_stack[-1].append(value_109)
                            value_110 = _Cell(False)
                            _stmt_stack[-1].append(value_110)
                            value_111 = _Cell(True)
                            _stmt_stack[-1].append(value_111)
                            def value_112():
                                def invoke(argument0, argument1, argument2, argument3):
                                    return fn____npm_cache_packages_e149b34141797f1bdf_5ba395d565(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                                def clone():
                                    return value_112()
                                return _Function(fn____npm_cache_packages_e149b34141797f1bdf_5ba395d565, invoke, clone, state._function_code(fn____npm_cache_packages_e149b34141797f1bdf_5ba395d565), (state, ))
                            value_113 = _roots.keep(value_112())
                            value_114 = _Cell(value_113)
                            _stmt_stack[-1].append(value_114)
                            value_115 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSourceCallable_69742____9385e20999(state, value_107, value_108, value_109, value_110, value_111, value_114)
                            _stmt_stack[-1].append(value_115)
                            value_116 = _Cell(value_115)
                            _stmt_stack[-1].append(value_116)
                            value_117 = _roots.keep(_Vector([value_103, value_106, value_116], 3))
                            local_t2p_l4529_3eae8945df_117 = _roots.bind(_Cell(value_117))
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
                        value_119 = _roots.keep(local_t2p_l4529_3eae8945df_117)
                        value_120 = value_119
                    value_121 = _Cell(value_120)
                    _stmt_stack[-1].append(value_121)
                    value_122 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_97, value_99, value_101, value_121)
                    _stmt_stack[-1].append(value_122)
                    value_123 = value_122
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
                        value_124 = local_t2p_l4516_251b3b81f4_4.get()
                        _stmt_stack[-1].append(value_124)
                        value_125 = _Cell(value_124)
                        _stmt_stack[-1].append(value_125)
                        value_126 = _Cell("options")
                        _stmt_stack[-1].append(value_126)
                        value_127 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_125, value_126)
                        _stmt_stack[-1].append(value_127)
                        local_t2p_l4530_f1d904f8d7_127 = value_127
                        _roots.scopes[-1].append(local_t2p_l4530_f1d904f8d7_127)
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
                        value_129 = local_t2p_l4530_f1d904f8d7_127
                        value_130 = _Cell(value_129)
                        _stmt_stack[-1].append(value_130)
                        value_131 = "forEach"
                        value_132 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_131,))
                        _stmt_stack[-1].append(value_132)
                        value_133 = _Cell(value_132)
                        _stmt_stack[-1].append(value_133)
                        value_134 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_130, value_133)
                        _stmt_stack[-1].append(value_134)
                        local_t2p_l4531_c1134cdb40_134 = value_134
                        _roots.scopes[-1].append(local_t2p_l4531_c1134cdb40_134)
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
                        value_136 = local_t2p_l4530_f1d904f8d7_127
                        value_137 = _Cell(value_136)
                        _stmt_stack[-1].append(value_137)
                        value_138 = local_t2p_l4531_c1134cdb40_134
                        value_139 = _Cell(value_138)
                        _stmt_stack[-1].append(value_139)
                        value_140 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_137, value_139)
                        _stmt_stack[-1].append(value_140)
                        local_t2p_l4532_5180f175c9_140 = value_140
                        _roots.scopes[-1].append(local_t2p_l4532_5180f175c9_140)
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
                    value_142 = local_t2p_l4532_5180f175c9_140
                    value_143 = _Cell(value_142)
                    _stmt_stack[-1].append(value_143)
                    value_144 = local_t2p_l4530_f1d904f8d7_127
                    value_145 = _Cell(value_144)
                    _stmt_stack[-1].append(value_145)
                    value_146 = local_t2p_l4531_c1134cdb40_134
                    value_147 = _Cell(value_146)
                    _stmt_stack[-1].append(value_147)
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_148 = _Cell("")
                            _stmt_stack[-1].append(value_148)
                            value_149 = _Cell(2.0)
                            _stmt_stack[-1].append(value_149)
                            value_150 = _Cell("(option, i) => {\n        const propShape = util.rawShape(option._zod.def);\n        if (propShape && !Object.prototype.hasOwnProperty.call(propShape, def.discriminator)) {\n            throw new Error(`Invalid discriminated union option at index \"${i}\"`);\n        }\n    }")
                            _stmt_stack[-1].append(value_150)
                            value_151 = _Cell(False)
                            _stmt_stack[-1].append(value_151)
                            value_152 = _Cell(True)
                            _stmt_stack[-1].append(value_152)
                            value_153 = local_t2p_l4516_251b3b81f4_4.get()
                            _stmt_stack[-1].append(value_153)
                            value_154 = _Cell(value_153)
                            _stmt_stack[-1].append(value_154)
                            def value_155(capture0):
                                def invoke(argument1, argument2, argument3, argument4):
                                    return unit_2128f912f635.fn____npm_cache_packages_e149b34141797f1bdf_4dc8fc69ef(state, capture0, _Cell(argument1), _Cell(argument2), _Cell(argument3), _Cell(argument4))
                                def clone():
                                    value_156 = capture0.get()
                                    value_157 = _storage._copy_e18b50ad06c684(value_156, True)
                                    value_158 = _Cell(value_157)
                                    return value_155(value_158)
                                return _Function(unit_2128f912f635.fn____npm_cache_packages_e149b34141797f1bdf_4dc8fc69ef, invoke, clone, state._function_code(unit_2128f912f635.fn____npm_cache_packages_e149b34141797f1bdf_4dc8fc69ef), (state, capture0,))
                            value_159 = _roots.keep(value_155(value_154))
                            value_160 = _Cell(value_159)
                            _stmt_stack[-1].append(value_160)
                            value_161 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSourceCallable_69742____9385e20999(state, value_148, value_149, value_150, value_151, value_152, value_160)
                            _stmt_stack[-1].append(value_161)
                            value_162 = _Cell(value_161)
                            _stmt_stack[-1].append(value_162)
                            value_163 = _roots.keep(_Vector([value_162], 1))
                            local_t2p_l4533_9330ac4565_163 = _roots.bind(_Cell(value_163))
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
                        value_165 = _roots.keep(local_t2p_l4533_9330ac4565_163)
                        value_166 = value_165
                    value_167 = _Cell(value_166)
                    _stmt_stack[-1].append(value_167)
                    value_168 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_143, value_145, value_147, value_167)
                    _stmt_stack[-1].append(value_168)
                    value_169 = value_168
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
                value_170 = local_t2p_l4518_62c946d6df_12
                value_171 = _Cell(value_170)
                _stmt_stack[-1].append(value_171)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_172 = state.global____npm_cache_packages_e149b34141797f1bdf_c2a4b062bd.get()
                        _stmt_stack[-1].append(value_172)
                        value_173 = _Cell(value_172)
                        _stmt_stack[-1].append(value_173)
                        value_174 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleGetName_7e1a8f3bbb(state, value_173)
                        _stmt_stack[-1].append(value_174)
                        local_t2p_l4534_8d6302beda_174 = value_174
                        _roots.scopes[-1].append(local_t2p_l4534_8d6302beda_174)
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
                        value_176 = local_t2p_l4534_8d6302beda_174
                        value_177 = _Cell(value_176)
                        _stmt_stack[-1].append(value_177)
                        value_178 = "cached"
                        value_179 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_178,))
                        _stmt_stack[-1].append(value_179)
                        value_180 = _Cell(value_179)
                        _stmt_stack[-1].append(value_180)
                        value_181 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_177, value_180)
                        _stmt_stack[-1].append(value_181)
                        local_t2p_l4535_51b220a02d_181 = value_181
                        _roots.scopes[-1].append(local_t2p_l4535_51b220a02d_181)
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
                        value_183 = local_t2p_l4534_8d6302beda_174
                        value_184 = _Cell(value_183)
                        _stmt_stack[-1].append(value_184)
                        value_185 = local_t2p_l4535_51b220a02d_181
                        value_186 = _Cell(value_185)
                        _stmt_stack[-1].append(value_186)
                        value_187 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_184, value_186)
                        _stmt_stack[-1].append(value_187)
                        local_t2p_l4536_4307c96c5c_187 = value_187
                        _roots.scopes[-1].append(local_t2p_l4536_4307c96c5c_187)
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
                    value_189 = local_t2p_l4536_4307c96c5c_187
                    value_190 = _Cell(value_189)
                    _stmt_stack[-1].append(value_190)
                    value_191 = local_t2p_l4534_8d6302beda_174
                    value_192 = _Cell(value_191)
                    _stmt_stack[-1].append(value_192)
                    value_193 = local_t2p_l4535_51b220a02d_181
                    value_194 = _Cell(value_193)
                    _stmt_stack[-1].append(value_194)
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_195 = _Cell("")
                            _stmt_stack[-1].append(value_195)
                            value_196 = _Cell(0.0)
                            _stmt_stack[-1].append(value_196)
                            value_197 = _Cell("() => discriminatorMap(def)")
                            _stmt_stack[-1].append(value_197)
                            value_198 = _Cell(False)
                            _stmt_stack[-1].append(value_198)
                            value_199 = _Cell(True)
                            _stmt_stack[-1].append(value_199)
                            value_200 = local_t2p_l4516_251b3b81f4_4.get()
                            _stmt_stack[-1].append(value_200)
                            value_201 = _Cell(value_200)
                            _stmt_stack[-1].append(value_201)
                            def value_202(capture0):
                                def invoke(argument1, argument2, argument3, argument4):
                                    return unit_15117e683c2d.fn____npm_cache_packages_e149b34141797f1bdf_f96c579fe3(state, capture0, _Cell(argument1), _Cell(argument2), _Cell(argument3), _Cell(argument4))
                                def clone():
                                    value_203 = capture0.get()
                                    value_204 = _storage._copy_e18b50ad06c684(value_203, True)
                                    value_205 = _Cell(value_204)
                                    return value_202(value_205)
                                return _Function(unit_15117e683c2d.fn____npm_cache_packages_e149b34141797f1bdf_f96c579fe3, invoke, clone, state._function_code(unit_15117e683c2d.fn____npm_cache_packages_e149b34141797f1bdf_f96c579fe3), (state, capture0,))
                            value_206 = _roots.keep(value_202(value_201))
                            value_207 = _Cell(value_206)
                            _stmt_stack[-1].append(value_207)
                            value_208 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSourceCallable_69742____9385e20999(state, value_195, value_196, value_197, value_198, value_199, value_207)
                            _stmt_stack[-1].append(value_208)
                            value_209 = _Cell(value_208)
                            _stmt_stack[-1].append(value_209)
                            value_210 = _roots.keep(_Vector([value_209], 1))
                            local_t2p_l4537_0c399c9e35_210 = _roots.bind(_Cell(value_210))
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
                        value_212 = _roots.keep(local_t2p_l4537_0c399c9e35_210)
                        value_213 = value_212
                    value_214 = _Cell(value_213)
                    _stmt_stack[-1].append(value_214)
                    value_215 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_190, value_192, value_194, value_214)
                    _stmt_stack[-1].append(value_215)
                    value_216 = value_215
                value_217 = _Cell(value_216)
                _stmt_stack[-1].append(value_217)
                value_218 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_171, value_217)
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
                        value_219 = local_t2p_l4515_1f396b7a81_3.get()
                        _stmt_stack[-1].append(value_219)
                        value_220 = _Cell(value_219)
                        _stmt_stack[-1].append(value_220)
                        value_221 = _Cell("_zod")
                        _stmt_stack[-1].append(value_221)
                        value_222 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_220, value_221)
                        _stmt_stack[-1].append(value_222)
                        local_t2p_l4538_60415644c0_222 = value_222
                        _roots.scopes[-1].append(local_t2p_l4538_60415644c0_222)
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
                        value_224 = "parse"
                        value_225 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_224,))
                        local_t2p_l4539_0c4fd4752c_225 = value_225
                        _roots.scopes[-1].append(local_t2p_l4539_0c4fd4752c_225)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_227 = _Cell("")
                            _stmt_stack[-1].append(value_227)
                            value_228 = _Cell(2.0)
                            _stmt_stack[-1].append(value_228)
                            value_229 = _Cell("(payload, ctx) => {\n        const input = payload.value;\n        if (!util.isObject(input)) {\n            payload.issues.push({\n                code: \"invalid_type\",\n                expected: \"object\",\n                input,\n                inst,\n            });\n            return payload;\n        }\n        const value = input?.[def.discriminator];\n        const opt = disc.value.get(value);\n        // forward metadata cannot choose an encoder for an absent tag\n        if (opt && (value !== undefined || ctx.direction !== \"backward\")) {\n            return opt._zod.run(payload, ctx);\n        }\n        // Fall back to union matching when the fast discriminator path fails:\n        // - explicitly enabled via unionFallback, or\n        // - during backward direction (encode), since codec-based discriminators have different values in forward vs backward directions\n        if (def.unionFallback || ctx.direction === \"backward\") {\n            return _super(payload, ctx);\n        }\n        // no matching discriminator\n        payload.issues.push({\n            code: \"invalid_union\",\n            errors: [],\n            note: \"No matching discriminator\",\n            discriminator: def.discriminator,\n            options: Array.from(disc.value.keys()).filter((value) => disc.value.get(value) !== null),\n            input,\n            path: [def.discriminator],\n            inst,\n        });\n        return payload;\n    }")
                            _stmt_stack[-1].append(value_229)
                            value_230 = _Cell(False)
                            _stmt_stack[-1].append(value_230)
                            value_231 = _Cell(True)
                            _stmt_stack[-1].append(value_231)
                            value_232 = local_t2p_l4515_1f396b7a81_3.get()
                            _stmt_stack[-1].append(value_232)
                            value_233 = _Cell(value_232)
                            _stmt_stack[-1].append(value_233)
                            value_234 = local_t2p_l4516_251b3b81f4_4.get()
                            _stmt_stack[-1].append(value_234)
                            value_235 = _Cell(value_234)
                            _stmt_stack[-1].append(value_235)
                            value_236 = local_t2p_l4517_45ab38a1bf_8
                            value_237 = _Cell(value_236)
                            _stmt_stack[-1].append(value_237)
                            value_238 = local_t2p_l4518_62c946d6df_12
                            value_239 = _Cell(value_238)
                            _stmt_stack[-1].append(value_239)
                            def value_240(capture0, capture1, capture2, capture3):
                                def invoke(argument4, argument5, argument6, argument7):
                                    return unit_d2a563a02b60.fn____npm_cache_packages_e149b34141797f1bdf_2a505fe72c(state, capture0, capture1, capture2, capture3, _Cell(argument4), _Cell(argument5), _Cell(argument6), _Cell(argument7))
                                def clone():
                                    value_241 = capture0.get()
                                    value_242 = _storage._copy_e18b50ad06c684(value_241, True)
                                    value_243 = _Cell(value_242)
                                    value_244 = capture1.get()
                                    value_245 = _storage._copy_e18b50ad06c684(value_244, True)
                                    value_246 = _Cell(value_245)
                                    value_247 = capture2.get()
                                    value_248 = _Cell(value_247)
                                    value_249 = capture3.get()
                                    value_250 = _Cell(value_249)
                                    return value_240(value_243, value_246, value_248, value_250)
                                return _Function(unit_d2a563a02b60.fn____npm_cache_packages_e149b34141797f1bdf_2a505fe72c, invoke, clone, state._function_code(unit_d2a563a02b60.fn____npm_cache_packages_e149b34141797f1bdf_2a505fe72c), (state, capture0, capture1, capture2, capture3,))
                            value_251 = _roots.keep(value_240(value_233, value_235, value_237, value_239))
                            value_252 = _Cell(value_251)
                            _stmt_stack[-1].append(value_252)
                            value_253 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSourceCallable_69742____9385e20999(state, value_227, value_228, value_229, value_230, value_231, value_252)
                            _stmt_stack[-1].append(value_253)
                            local_t2p_l4540_e4469d3fb5_253 = value_253
                            _roots.scopes[-1].append(local_t2p_l4540_e4469d3fb5_253)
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
                            value_255 = local_t2p_l4538_60415644c0_222
                            value_256 = _Cell(value_255)
                            _stmt_stack[-1].append(value_256)
                            value_257 = local_t2p_l4539_0c4fd4752c_225
                            value_258 = _Cell(value_257)
                            _stmt_stack[-1].append(value_258)
                            value_259 = local_t2p_l4540_e4469d3fb5_253
                            value_260 = _Cell(value_259)
                            _stmt_stack[-1].append(value_260)
                            value_261 = _Cell(True)
                            _stmt_stack[-1].append(value_261)
                            value_262 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsSetKeyMode_350822____ffe83925bb(state, value_256, value_258, value_260, value_261)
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
                        value_263 = local_t2p_l4540_e4469d3fb5_253
                        value_264 = value_263
                    value_265 = _roots.keep(value_264)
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
                value_266 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _roots.operands[0].append(value_266)
                return value_266
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_df553d24cb = False
def fn____npm_cache_packages_e149b34141797f1bdf_df553d24cb(state, local_t2p_l4737_4a0174d965_0, local_t2p_l4738_14baf4bf8f_1, local_t2p_l4739_af941952d0_2, local_t2p_l4740_3d84062337_3, local_t2p_l4741_d1f910d251_4):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_df553d24cb"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_df553d24cb, unit_b2f09dbb9d56, unit_c5fed1039dd5
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_df553d24cb:
        from pcc_npm_zod.units.v4.core.schemas_204971f2e2.functions import part_8 as unit_b2f09dbb9d56
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_df553d24cb = True
    with state._heap.frame(state, (local_t2p_l4737_4a0174d965_0, local_t2p_l4738_14baf4bf8f_1, local_t2p_l4739_af941952d0_2, local_t2p_l4740_3d84062337_3, local_t2p_l4741_d1f910d251_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_6 = local_t2p_l4737_4a0174d965_0.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = local_t2p_l4741_d1f910d251_4.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = local_t2p_l4738_14baf4bf8f_1.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = local_t2p_l4739_af941952d0_2.get()
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = local_t2p_l4741_d1f910d251_4.get()
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(0.0)
                _stmt_stack[-1].append(value_16)
                value_17 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_15, value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = unit_b2f09dbb9d56.fn____npm_cache_packages_e149b34141797f1bdf_0e40b691b7(state, value_7, value_9, value_11, value_13, value_18)
                _stmt_stack[-1].append(value_19)
                _roots.operands[0].append(value_19)
                return value_19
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_9b0c61ea75 = False
def fn____npm_cache_packages_e149b34141797f1bdf_9b0c61ea75(state, local_t2p_l4930_2d3e7b4f5b_0, local_t2p_l4931_9f3a8d1eba_1, local_t2p_l4932_c7795d406e_2, local_t2p_l4933_c0887b1807_3, local_t2p_l4934_b0ef8b0e14_4):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_9b0c61ea75"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_9b0c61ea75, unit_05c5b9600a1d, unit_31a6101285ef, unit_4d89f1d7a209, unit_5f1acd6a945c, unit_7b3fe7ddb961, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac73ed8aef22, unit_cf4162918c00, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f3e69b8f1871, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_9b0c61ea75:
        from pcc_npm_zod.units.v4.core import core_16267fbb1d as unit_05c5b9600a1d
        from pcc_npm_zod.units.v4.core.schemas_204971f2e2.functions import part_e as unit_31a6101285ef
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_npm_zod.units.v4.core import schemas_204971f2e2 as unit_cf4162918c00
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_9b0c61ea75 = True
    with state._heap.frame(state, (local_t2p_l4930_2d3e7b4f5b_0, local_t2p_l4931_9f3a8d1eba_1, local_t2p_l4932_c7795d406e_2, local_t2p_l4933_c0887b1807_3, local_t2p_l4934_b0ef8b0e14_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_6 = _Cell("items")
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(False)
                _stmt_stack[-1].append(value_7)
                value_8 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_6, value_7)
                _stmt_stack[-1].append(value_8)
                local_t2p_l4935_12912bcad8_8 = value_8
                _roots.scopes[-1].append(local_t2p_l4935_12912bcad8_8)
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
                value_10 = _Cell("memo")
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(False)
                _stmt_stack[-1].append(value_11)
                value_12 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_10, value_11)
                _stmt_stack[-1].append(value_12)
                local_t2p_l4936_958a568ca7_12 = value_12
                _roots.scopes[-1].append(local_t2p_l4936_958a568ca7_12)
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
                        value_14 = state.global____npm_cache_packages_e149b34141797f1bdf_89a613e8f2.get()
                        _stmt_stack[-1].append(value_14)
                        value_15 = _Cell(value_14)
                        _stmt_stack[-1].append(value_15)
                        value_16 = _Cell("$ZodType")
                        _stmt_stack[-1].append(value_16)
                        value_17 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_15, value_16)
                        _stmt_stack[-1].append(value_17)
                        local_t2p_l4937_4acfc0083f_17 = value_17
                        _roots.scopes[-1].append(local_t2p_l4937_4acfc0083f_17)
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
                        value_19 = local_t2p_l4937_4acfc0083f_17
                        value_20 = _Cell(value_19)
                        _stmt_stack[-1].append(value_20)
                        value_21 = "init"
                        value_22 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_21,))
                        _stmt_stack[-1].append(value_22)
                        value_23 = _Cell(value_22)
                        _stmt_stack[-1].append(value_23)
                        value_24 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_20, value_23)
                        _stmt_stack[-1].append(value_24)
                        local_t2p_l4938_5862412e80_24 = value_24
                        _roots.scopes[-1].append(local_t2p_l4938_5862412e80_24)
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
                        value_26 = local_t2p_l4937_4acfc0083f_17
                        value_27 = _Cell(value_26)
                        _stmt_stack[-1].append(value_27)
                        value_28 = local_t2p_l4938_5862412e80_24
                        value_29 = _Cell(value_28)
                        _stmt_stack[-1].append(value_29)
                        value_30 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_27, value_29)
                        _stmt_stack[-1].append(value_30)
                        local_t2p_l4939_77e7104d5c_30 = value_30
                        _roots.scopes[-1].append(local_t2p_l4939_77e7104d5c_30)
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
                    value_32 = local_t2p_l4939_77e7104d5c_30
                    value_33 = _Cell(value_32)
                    _stmt_stack[-1].append(value_33)
                    value_34 = local_t2p_l4937_4acfc0083f_17
                    value_35 = _Cell(value_34)
                    _stmt_stack[-1].append(value_35)
                    value_36 = local_t2p_l4938_5862412e80_24
                    value_37 = _Cell(value_36)
                    _stmt_stack[-1].append(value_37)
                    with _roots.heap.scope_context:
                        try:
                            value_38 = local_t2p_l4933_c0887b1807_3.get()
                            value_39 = _Cell(value_38)
                            value_40 = local_t2p_l4934_b0ef8b0e14_4.get()
                            value_41 = _Cell(value_40)
                            value_42 = _Vector([value_39, value_41], 2)
                            local_t2p_l4940_213d253ea4_42 = _roots.bind(_Cell(value_42))
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_44 = _roots.keep(local_t2p_l4940_213d253ea4_42)
                        value_45 = value_44
                    value_46 = _Cell(value_45)
                    _stmt_stack[-1].append(value_46)
                    value_47 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_33, value_35, value_37, value_46)
                    _stmt_stack[-1].append(value_47)
                    value_48 = value_47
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
                value_49 = local_t2p_l4935_12912bcad8_8
                value_50 = _Cell(value_49)
                _stmt_stack[-1].append(value_50)
                value_51 = local_t2p_l4934_b0ef8b0e14_4.get()
                _stmt_stack[-1].append(value_51)
                value_52 = _Cell(value_51)
                _stmt_stack[-1].append(value_52)
                value_53 = _Cell("items")
                _stmt_stack[-1].append(value_53)
                value_54 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_52, value_53)
                _stmt_stack[-1].append(value_54)
                value_55 = _Cell(value_54)
                _stmt_stack[-1].append(value_55)
                value_56 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_50, value_55)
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
                value_57 = local_t2p_l4936_958a568ca7_12
                value_58 = _Cell(value_57)
                _stmt_stack[-1].append(value_58)
                value_59 = state.global____npm_cache_packages_e149b34141797f1bdf_63a5eda812.get()
                _stmt_stack[-1].append(value_59)
                value_60 = _Cell(value_59)
                _stmt_stack[-1].append(value_60)
                value_61 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleGetName_7e1a8f3bbb(state, value_60)
                _stmt_stack[-1].append(value_61)
                value_62 = _Cell(value_61)
                _stmt_stack[-1].append(value_62)
                value_63 = _Cell("globalConfig")
                _stmt_stack[-1].append(value_63)
                value_64 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_62, value_63)
                _stmt_stack[-1].append(value_64)
                value_65 = _Cell(value_64)
                _stmt_stack[-1].append(value_65)
                value_66 = _Cell("memoizer")
                _stmt_stack[-1].append(value_66)
                value_67 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_65, value_66)
                _stmt_stack[-1].append(value_67)
                value_68 = _Cell(value_67)
                _stmt_stack[-1].append(value_68)
                value_69 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_58, value_68)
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
                        value_70 = local_t2p_l4936_958a568ca7_12
                        value_71 = _Cell(value_70)
                        _stmt_stack[-1].append(value_71)
                        value_72 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_71)
                        _stmt_stack[-1].append(value_72)
                        local_t2p_l4941_a524ad737c_72 = value_72
                        _roots.scopes[-1].append(local_t2p_l4941_a524ad737c_72)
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
                    value_74 = local_t2p_l4941_a524ad737c_72
                    value_75 = value_74.tag
                    value_76 = value_75 == 0
                    value_77 = value_76
                    if not value_76:
                        value_78 = local_t2p_l4941_a524ad737c_72
                        value_79 = value_78.tag
                        value_80 = value_79 == 1
                        value_77 = value_80
                    if value_77:
                        value_82 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                        _stmt_stack[-1].append(value_82)
                        value_81 = value_82
                    else:
                        with _roots.heap.scope_context:
                            try:
                                value_83 = local_t2p_l4941_a524ad737c_72
                                local_t2p_l4942_9ea2520437_83 = value_83
                                _roots.scopes[-1].append(local_t2p_l4942_9ea2520437_83)
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_85 = local_t2p_l4942_9ea2520437_83
                                value_86 = _Cell(value_85)
                                _stmt_stack[-1].append(value_86)
                                value_87 = "attach"
                                value_88 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_87,))
                                _stmt_stack[-1].append(value_88)
                                value_89 = _Cell(value_88)
                                _stmt_stack[-1].append(value_89)
                                value_90 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_86, value_89)
                                _stmt_stack[-1].append(value_90)
                                local_t2p_l4943_e052286dad_90 = value_90
                                _roots.scopes[-1].append(local_t2p_l4943_e052286dad_90)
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
                                value_92 = local_t2p_l4942_9ea2520437_83
                                value_93 = _Cell(value_92)
                                _stmt_stack[-1].append(value_93)
                                value_94 = local_t2p_l4943_e052286dad_90
                                value_95 = _Cell(value_94)
                                _stmt_stack[-1].append(value_95)
                                value_96 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_93, value_95)
                                _stmt_stack[-1].append(value_96)
                                local_t2p_l4944_478401b9e7_96 = value_96
                                _roots.scopes[-1].append(local_t2p_l4944_478401b9e7_96)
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
                            value_98 = local_t2p_l4944_478401b9e7_96
                            value_99 = _Cell(value_98)
                            _stmt_stack[-1].append(value_99)
                            value_100 = local_t2p_l4942_9ea2520437_83
                            value_101 = _Cell(value_100)
                            _stmt_stack[-1].append(value_101)
                            value_102 = local_t2p_l4943_e052286dad_90
                            value_103 = _Cell(value_102)
                            _stmt_stack[-1].append(value_103)
                            with _roots.heap.scope_context:
                                try:
                                    value_104 = local_t2p_l4933_c0887b1807_3.get()
                                    value_105 = _Cell(value_104)
                                    value_106 = _Vector([value_105], 1)
                                    local_t2p_l4945_a45c739e0a_106 = _roots.bind(_Cell(value_106))
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_108 = _roots.keep(local_t2p_l4945_a45c739e0a_106)
                                value_109 = value_108
                            value_110 = _Cell(value_109)
                            _stmt_stack[-1].append(value_110)
                            value_111 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_99, value_101, value_103, value_110)
                            _stmt_stack[-1].append(value_111)
                            value_112 = value_111
                        value_81 = value_112
                    value_113 = _roots.keep(value_81)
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
                        value_114 = local_t2p_l4933_c0887b1807_3.get()
                        _stmt_stack[-1].append(value_114)
                        value_115 = _Cell(value_114)
                        _stmt_stack[-1].append(value_115)
                        value_116 = _Cell("_zod")
                        _stmt_stack[-1].append(value_116)
                        value_117 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_115, value_116)
                        _stmt_stack[-1].append(value_117)
                        local_t2p_l4946_40b3c75e6b_117 = value_117
                        _roots.scopes[-1].append(local_t2p_l4946_40b3c75e6b_117)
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
                        value_119 = "parse"
                        value_120 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_119,))
                        local_t2p_l4947_44ae5958dd_120 = value_120
                        _roots.scopes[-1].append(local_t2p_l4947_44ae5958dd_120)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_122 = _Cell("")
                            _stmt_stack[-1].append(value_122)
                            value_123 = _Cell(2.0)
                            _stmt_stack[-1].append(value_123)
                            value_124 = _Cell("(payload, ctx) => {\n        const input = payload.value;\n        if (!Array.isArray(input)) {\n            payload.issues.push({\n                input,\n                inst,\n                expected: \"tuple\",\n                code: \"invalid_type\",\n            });\n            return payload;\n        }\n        payload.value = memo ? memo.alloc(inst, payload, [], ctx) : [];\n        const proms = [];\n        const optinStart = getTupleOptStart(items, \"optin\");\n        const optoutStart = getTupleOptStart(items, \"optout\");\n        if (!def.rest) {\n            if (input.length < optinStart) {\n                payload.issues.push({\n                    code: \"too_small\",\n                    minimum: optinStart,\n                    inclusive: true,\n                    input,\n                    inst,\n                    origin: \"array\",\n                });\n                return payload;\n            }\n            if (input.length > items.length) {\n                payload.issues.push({\n                    code: \"too_big\",\n                    maximum: items.length,\n                    inclusive: true,\n                    input,\n                    inst,\n                    origin: \"array\",\n                });\n            }\n        }\n        // Run every item in parallel, collecting results into an indexed array. The post-processing in `handleTupleResults` walks them in order so it can decide whether an absent optional-output error can truncate the tail or must be reported to preserve required output.\n        const itemResults = new Array(items.length);\n        // only tracked when there is a rest loop to skip\n        const abortEarly = def.rest ? ctx?.abortEarly : undefined;\n        let itemAborted = false;\n        for (let i = 0; i < items.length; i++) {\n            const r = items[i]._zod.run({ value: input[i], issues: [] }, ctx);\n            if (r instanceof Promise) {\n                proms.push(r.then((rr) => {\n                    itemResults[i] = rr;\n                }));\n            }\n            else {\n                itemResults[i] = r;\n                if (abortEarly && !itemAborted && r.issues.length)\n                    itemAborted = util.aborted(r);\n            }\n        }\n        // sound because rest is non-empty exactly when every fixed index is present, the one case handleTupleResults cannot discard an item's issues\n        if (def.rest && !itemAborted) {\n            let i = items.length - 1;\n            const rest = input.slice(items.length);\n            let seen = payload.issues.length;\n            for (const el of rest) {\n                if (abortEarly && payload.issues.length !== seen) {\n                    if (util.aborted(payload, seen))\n                        break;\n                    seen = payload.issues.length;\n                }\n                i++;\n                const result = def.rest._zod.run({ value: el, issues: [] }, ctx);\n                if (result instanceof Promise) {\n                    proms.push(result.then((r) => handleTupleResult(r, payload, i)));\n                }\n                else {\n                    handleTupleResult(result, payload, i);\n                }\n            }\n        }\n        if (proms.length) {\n            return Promise.all(proms).then(() => handleTupleResults(itemResults, payload, items, input, optoutStart));\n        }\n        return handleTupleResults(itemResults, payload, items, input, optoutStart);\n    }")
                            _stmt_stack[-1].append(value_124)
                            value_125 = _Cell(False)
                            _stmt_stack[-1].append(value_125)
                            value_126 = _Cell(True)
                            _stmt_stack[-1].append(value_126)
                            value_127 = local_t2p_l4933_c0887b1807_3.get()
                            _stmt_stack[-1].append(value_127)
                            value_128 = _Cell(value_127)
                            _stmt_stack[-1].append(value_128)
                            value_129 = local_t2p_l4934_b0ef8b0e14_4.get()
                            _stmt_stack[-1].append(value_129)
                            value_130 = _Cell(value_129)
                            _stmt_stack[-1].append(value_130)
                            value_131 = local_t2p_l4935_12912bcad8_8
                            value_132 = _Cell(value_131)
                            _stmt_stack[-1].append(value_132)
                            value_133 = local_t2p_l4936_958a568ca7_12
                            value_134 = _Cell(value_133)
                            _stmt_stack[-1].append(value_134)
                            def value_135(capture0, capture1, capture2, capture3):
                                def invoke(argument4, argument5, argument6, argument7):
                                    return unit_31a6101285ef.fn____npm_cache_packages_e149b34141797f1bdf_d35f4e08fd(state, capture0, capture1, capture2, capture3, _Cell(argument4), _Cell(argument5), _Cell(argument6), _Cell(argument7))
                                def clone():
                                    value_136 = capture0.get()
                                    value_137 = _storage._copy_e18b50ad06c684(value_136, True)
                                    value_138 = _Cell(value_137)
                                    value_139 = capture1.get()
                                    value_140 = _storage._copy_e18b50ad06c684(value_139, True)
                                    value_141 = _Cell(value_140)
                                    value_142 = capture2.get()
                                    value_143 = _Cell(value_142)
                                    value_144 = capture3.get()
                                    value_145 = _Cell(value_144)
                                    return value_135(value_138, value_141, value_143, value_145)
                                return _Function(unit_31a6101285ef.fn____npm_cache_packages_e149b34141797f1bdf_d35f4e08fd, invoke, clone, state._function_code(unit_31a6101285ef.fn____npm_cache_packages_e149b34141797f1bdf_d35f4e08fd), (state, capture0, capture1, capture2, capture3,))
                            value_146 = _roots.keep(value_135(value_128, value_130, value_132, value_134))
                            value_147 = _Cell(value_146)
                            _stmt_stack[-1].append(value_147)
                            value_148 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSourceCallable_69742____9385e20999(state, value_122, value_123, value_124, value_125, value_126, value_147)
                            _stmt_stack[-1].append(value_148)
                            local_t2p_l4948_13d1a2a316_148 = value_148
                            _roots.scopes[-1].append(local_t2p_l4948_13d1a2a316_148)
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
                            value_150 = local_t2p_l4946_40b3c75e6b_117
                            value_151 = _Cell(value_150)
                            _stmt_stack[-1].append(value_151)
                            value_152 = local_t2p_l4947_44ae5958dd_120
                            value_153 = _Cell(value_152)
                            _stmt_stack[-1].append(value_153)
                            value_154 = local_t2p_l4948_13d1a2a316_148
                            value_155 = _Cell(value_154)
                            _stmt_stack[-1].append(value_155)
                            value_156 = _Cell(True)
                            _stmt_stack[-1].append(value_156)
                            value_157 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsSetKeyMode_350822____ffe83925bb(state, value_151, value_153, value_155, value_156)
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
                        value_158 = local_t2p_l4948_13d1a2a316_148
                        value_159 = value_158
                    value_160 = _roots.keep(value_159)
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
                value_161 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _roots.operands[0].append(value_161)
                return value_161
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_513d508f60 = False
def fn____npm_cache_packages_e149b34141797f1bdf_513d508f60(state, local_t2p_l5828_f2a03b68b7_0, local_t2p_l5829_e3c910705c_1, local_t2p_l5830_ee36f742b8_2, local_t2p_l5831_f3e7e7b334_3, local_t2p_l5832_782c15dc97_4):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_513d508f60"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_513d508f60, unit_15117e683c2d, unit_4d89f1d7a209, unit_7b3fe7ddb961, unit_a3f5c78ce292, unit_ac73ed8aef22, unit_cf4162918c00, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f3e69b8f1871, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_513d508f60:
        from pcc_npm_zod.units.v4.core.schemas_204971f2e2.functions import part_0 as unit_15117e683c2d
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_npm_zod.units.v4.core import schemas_204971f2e2 as unit_cf4162918c00
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_513d508f60 = True
    with state._heap.frame(state, (local_t2p_l5828_f2a03b68b7_0, local_t2p_l5829_e3c910705c_1, local_t2p_l5830_ee36f742b8_2, local_t2p_l5831_f3e7e7b334_3, local_t2p_l5832_782c15dc97_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_6 = state.global____npm_cache_packages_e149b34141797f1bdf_89a613e8f2.get()
                        _stmt_stack[-1].append(value_6)
                        value_7 = _Cell(value_6)
                        _stmt_stack[-1].append(value_7)
                        value_8 = _Cell("$ZodType")
                        _stmt_stack[-1].append(value_8)
                        value_9 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_7, value_8)
                        _stmt_stack[-1].append(value_9)
                        local_t2p_l5833_5abdc201ee_9 = value_9
                        _roots.scopes[-1].append(local_t2p_l5833_5abdc201ee_9)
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
                        value_11 = local_t2p_l5833_5abdc201ee_9
                        value_12 = _Cell(value_11)
                        _stmt_stack[-1].append(value_12)
                        value_13 = "init"
                        value_14 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_13,))
                        _stmt_stack[-1].append(value_14)
                        value_15 = _Cell(value_14)
                        _stmt_stack[-1].append(value_15)
                        value_16 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_12, value_15)
                        _stmt_stack[-1].append(value_16)
                        local_t2p_l5834_7ee352d972_16 = value_16
                        _roots.scopes[-1].append(local_t2p_l5834_7ee352d972_16)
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
                        value_18 = local_t2p_l5833_5abdc201ee_9
                        value_19 = _Cell(value_18)
                        _stmt_stack[-1].append(value_19)
                        value_20 = local_t2p_l5834_7ee352d972_16
                        value_21 = _Cell(value_20)
                        _stmt_stack[-1].append(value_21)
                        value_22 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_19, value_21)
                        _stmt_stack[-1].append(value_22)
                        local_t2p_l5835_fd032db84b_22 = value_22
                        _roots.scopes[-1].append(local_t2p_l5835_fd032db84b_22)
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
                    value_24 = local_t2p_l5835_fd032db84b_22
                    value_25 = _Cell(value_24)
                    _stmt_stack[-1].append(value_25)
                    value_26 = local_t2p_l5833_5abdc201ee_9
                    value_27 = _Cell(value_26)
                    _stmt_stack[-1].append(value_27)
                    value_28 = local_t2p_l5834_7ee352d972_16
                    value_29 = _Cell(value_28)
                    _stmt_stack[-1].append(value_29)
                    with _roots.heap.scope_context:
                        try:
                            value_30 = local_t2p_l5831_f3e7e7b334_3.get()
                            value_31 = _Cell(value_30)
                            value_32 = local_t2p_l5832_782c15dc97_4.get()
                            value_33 = _Cell(value_32)
                            value_34 = _Vector([value_31, value_33], 2)
                            local_t2p_l5836_01c47a89cf_34 = _roots.bind(_Cell(value_34))
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_36 = _roots.keep(local_t2p_l5836_01c47a89cf_34)
                        value_37 = value_36
                    value_38 = _Cell(value_37)
                    _stmt_stack[-1].append(value_38)
                    value_39 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_25, value_27, value_29, value_38)
                    _stmt_stack[-1].append(value_39)
                    value_40 = value_39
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
                        value_41 = local_t2p_l5831_f3e7e7b334_3.get()
                        _stmt_stack[-1].append(value_41)
                        value_42 = _Cell(value_41)
                        _stmt_stack[-1].append(value_42)
                        value_43 = _Cell("_zod")
                        _stmt_stack[-1].append(value_43)
                        value_44 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_42, value_43)
                        _stmt_stack[-1].append(value_44)
                        local_t2p_l5837_74888d1b07_44 = value_44
                        _roots.scopes[-1].append(local_t2p_l5837_74888d1b07_44)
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
                        value_46 = "parse"
                        value_47 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_46,))
                        local_t2p_l5838_e8c518ebb5_47 = value_47
                        _roots.scopes[-1].append(local_t2p_l5838_e8c518ebb5_47)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_49 = _Cell("")
                            _stmt_stack[-1].append(value_49)
                            value_50 = _Cell(2.0)
                            _stmt_stack[-1].append(value_50)
                            value_51 = _Cell("(payload, _ctx) => {\n        const input = payload.value;\n        // @ts-ignore\n        if (input instanceof File)\n            return payload;\n        payload.issues.push({\n            expected: \"file\",\n            code: \"invalid_type\",\n            input,\n            inst,\n        });\n        return payload;\n    }")
                            _stmt_stack[-1].append(value_51)
                            value_52 = _Cell(False)
                            _stmt_stack[-1].append(value_52)
                            value_53 = _Cell(True)
                            _stmt_stack[-1].append(value_53)
                            value_54 = local_t2p_l5831_f3e7e7b334_3.get()
                            _stmt_stack[-1].append(value_54)
                            value_55 = _Cell(value_54)
                            _stmt_stack[-1].append(value_55)
                            def value_56(capture0):
                                def invoke(argument1, argument2, argument3, argument4):
                                    return unit_15117e683c2d.fn____npm_cache_packages_e149b34141797f1bdf_f4ea249758(state, capture0, _Cell(argument1), _Cell(argument2), _Cell(argument3), _Cell(argument4))
                                def clone():
                                    value_57 = capture0.get()
                                    value_58 = _storage._copy_e18b50ad06c684(value_57, True)
                                    value_59 = _Cell(value_58)
                                    return value_56(value_59)
                                return _Function(unit_15117e683c2d.fn____npm_cache_packages_e149b34141797f1bdf_f4ea249758, invoke, clone, state._function_code(unit_15117e683c2d.fn____npm_cache_packages_e149b34141797f1bdf_f4ea249758), (state, capture0,))
                            value_60 = _roots.keep(value_56(value_55))
                            value_61 = _Cell(value_60)
                            _stmt_stack[-1].append(value_61)
                            value_62 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSourceCallable_69742____9385e20999(state, value_49, value_50, value_51, value_52, value_53, value_61)
                            _stmt_stack[-1].append(value_62)
                            local_t2p_l5839_4cadc41739_62 = value_62
                            _roots.scopes[-1].append(local_t2p_l5839_4cadc41739_62)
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
                            value_64 = local_t2p_l5837_74888d1b07_44
                            value_65 = _Cell(value_64)
                            _stmt_stack[-1].append(value_65)
                            value_66 = local_t2p_l5838_e8c518ebb5_47
                            value_67 = _Cell(value_66)
                            _stmt_stack[-1].append(value_67)
                            value_68 = local_t2p_l5839_4cadc41739_62
                            value_69 = _Cell(value_68)
                            _stmt_stack[-1].append(value_69)
                            value_70 = _Cell(True)
                            _stmt_stack[-1].append(value_70)
                            value_71 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsSetKeyMode_350822____ffe83925bb(state, value_65, value_67, value_69, value_70)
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
                        value_72 = local_t2p_l5839_4cadc41739_62
                        value_73 = value_72
                    value_74 = _roots.keep(value_73)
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
                value_75 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _roots.operands[0].append(value_75)
                return value_75
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_3ba7652a9f = False
def fn____npm_cache_packages_e149b34141797f1bdf_3ba7652a9f(state, local_t2p_l5932_6cd92c6cc8_0, local_t2p_l5933_486bcfd2ea_1, local_t2p_l5934_98eae58daa_2, local_t2p_l5935_e2e5852b2d_3):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_3ba7652a9f"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_3ba7652a9f, unit_27fa1200fdb8, unit_5f1acd6a945c, unit_978244ecfe9e, unit_9cf40e83cb9a, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac73ed8aef22, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f3e69b8f1871, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_3ba7652a9f:
        from pcc_npm_zod.units.v4.core import util_ddfb7f8cc2 as unit_27fa1200fdb8
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_3ba7652a9f = True
    with state._heap.frame(state, (local_t2p_l5932_6cd92c6cc8_0, local_t2p_l5933_486bcfd2ea_1, local_t2p_l5934_98eae58daa_2, local_t2p_l5935_e2e5852b2d_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = _Cell("pattern")
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(False)
                _stmt_stack[-1].append(value_6)
                value_7 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_5, value_6)
                _stmt_stack[-1].append(value_7)
                local_t2p_l5936_243fda5e1d_7 = value_7
                _roots.scopes[-1].append(local_t2p_l5936_243fda5e1d_7)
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
                value_9 = local_t2p_l5936_243fda5e1d_7
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l5935_e2e5852b2d_3.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell("def")
                _stmt_stack[-1].append(value_13)
                value_14 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_12, value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell("innerType")
                _stmt_stack[-1].append(value_16)
                value_17 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_15, value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = _Cell("_zod")
                _stmt_stack[-1].append(value_19)
                value_20 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_18, value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell(value_20)
                _stmt_stack[-1].append(value_21)
                value_22 = _Cell("pattern")
                _stmt_stack[-1].append(value_22)
                value_23 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_21, value_22)
                _stmt_stack[-1].append(value_23)
                value_24 = _Cell(value_23)
                _stmt_stack[-1].append(value_24)
                value_25 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_10, value_24)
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
                value_26 = local_t2p_l5936_243fda5e1d_7
                value_27 = _Cell(value_26)
                _stmt_stack[-1].append(value_27)
                value_28 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_27)
                _stmt_stack[-1].append(value_28)
                value_29 = _Cell(value_28)
                _stmt_stack[-1].append(value_29)
                value_30 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_29)
                if value_30:
                    value_32 = _Cell("RegExp")
                    _stmt_stack[-1].append(value_32)
                    value_33 = _Cell(True)
                    _stmt_stack[-1].append(value_33)
                    value_34 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_32, value_33)
                    _stmt_stack[-1].append(value_34)
                    value_35 = _Cell(value_34)
                    _stmt_stack[-1].append(value_35)
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_36 = "^("
                            value_37 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_36,))
                            _stmt_stack[-1].append(value_37)
                            value_38 = _Cell(value_37)
                            _stmt_stack[-1].append(value_38)
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    value_39 = state.global____npm_cache_packages_e149b34141797f1bdf_c2a4b062bd.get()
                                    _stmt_stack[-1].append(value_39)
                                    value_40 = _Cell(value_39)
                                    _stmt_stack[-1].append(value_40)
                                    value_41 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleGetName_7e1a8f3bbb(state, value_40)
                                    _stmt_stack[-1].append(value_41)
                                    local_t2p_l5937_1c150fbd09_41 = value_41
                                    _roots.scopes[-1].append(local_t2p_l5937_1c150fbd09_41)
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
                                    value_43 = local_t2p_l5937_1c150fbd09_41
                                    value_44 = _Cell(value_43)
                                    _stmt_stack[-1].append(value_44)
                                    value_45 = "cleanRegex"
                                    value_46 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_45,))
                                    _stmt_stack[-1].append(value_46)
                                    value_47 = _Cell(value_46)
                                    _stmt_stack[-1].append(value_47)
                                    value_48 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_44, value_47)
                                    _stmt_stack[-1].append(value_48)
                                    local_t2p_l5938_94d185ecb3_48 = value_48
                                    _roots.scopes[-1].append(local_t2p_l5938_94d185ecb3_48)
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
                                    value_50 = local_t2p_l5937_1c150fbd09_41
                                    value_51 = _Cell(value_50)
                                    _stmt_stack[-1].append(value_51)
                                    value_52 = local_t2p_l5938_94d185ecb3_48
                                    value_53 = _Cell(value_52)
                                    _stmt_stack[-1].append(value_53)
                                    value_54 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_51, value_53)
                                    _stmt_stack[-1].append(value_54)
                                    local_t2p_l5939_3f3de6106b_54 = value_54
                                    _roots.scopes[-1].append(local_t2p_l5939_3f3de6106b_54)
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
                                value_56 = local_t2p_l5939_3f3de6106b_54
                                value_57 = _Cell(value_56)
                                _stmt_stack[-1].append(value_57)
                                value_58 = local_t2p_l5937_1c150fbd09_41
                                value_59 = _Cell(value_58)
                                _stmt_stack[-1].append(value_59)
                                value_60 = local_t2p_l5938_94d185ecb3_48
                                value_61 = _Cell(value_60)
                                _stmt_stack[-1].append(value_61)
                                with _roots.heap.scope_context:
                                    _stmt_stack.append([])
                                    try:
                                        value_62 = local_t2p_l5936_243fda5e1d_7
                                        value_63 = _Cell(value_62)
                                        _stmt_stack[-1].append(value_63)
                                        value_64 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_63)
                                        _stmt_stack[-1].append(value_64)
                                        value_65 = _Cell(value_64)
                                        _stmt_stack[-1].append(value_65)
                                        value_66 = _Cell("source")
                                        _stmt_stack[-1].append(value_66)
                                        value_67 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_65, value_66)
                                        _stmt_stack[-1].append(value_67)
                                        value_68 = _Cell(value_67)
                                        _stmt_stack[-1].append(value_68)
                                        value_69 = _roots.keep(_Vector([value_68], 1))
                                        local_t2p_l5940_eb0df4abe3_69 = _roots.bind(_Cell(value_69))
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
                                    value_71 = _roots.keep(local_t2p_l5940_eb0df4abe3_69)
                                    value_72 = value_71
                                value_73 = _Cell(value_72)
                                _stmt_stack[-1].append(value_73)
                                value_74 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_57, value_59, value_61, value_73)
                                _stmt_stack[-1].append(value_74)
                                value_75 = value_74
                            value_76 = _Cell(value_75)
                            _stmt_stack[-1].append(value_76)
                            value_77 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsTemplateText_160023____15d7ae7c61(state, value_76)
                            _stmt_stack[-1].append(value_77)
                            value_78 = _Cell(value_77)
                            _stmt_stack[-1].append(value_78)
                            value_79 = ")?$"
                            value_80 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_79,))
                            _stmt_stack[-1].append(value_80)
                            value_81 = _Cell(value_80)
                            _stmt_stack[-1].append(value_81)
                            value_82 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_78, value_81)
                            _stmt_stack[-1].append(value_82)
                            value_83 = _Cell(value_82)
                            _stmt_stack[-1].append(value_83)
                            value_84 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_38, value_83)
                            _stmt_stack[-1].append(value_84)
                            value_85 = _Cell(value_84)
                            _stmt_stack[-1].append(value_85)
                            value_86 = _roots.keep(_Vector([value_85], 1))
                            local_t2p_l5941_928f7c9a0e_86 = _roots.bind(_Cell(value_86))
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
                        value_88 = _roots.keep(local_t2p_l5941_928f7c9a0e_86)
                        value_89 = value_88
                    value_90 = _Cell(value_89)
                    _stmt_stack[-1].append(value_90)
                    value_91 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsConstruct_93031____6c343b9dd2(state, value_35, value_90)
                    _stmt_stack[-1].append(value_91)
                    value_31 = value_91
                else:
                    value_92 = _Cell("undefined")
                    _stmt_stack[-1].append(value_92)
                    value_93 = _Cell(True)
                    _stmt_stack[-1].append(value_93)
                    value_94 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_92, value_93)
                    _stmt_stack[-1].append(value_94)
                    value_31 = value_94
                _roots.operands[0].append(value_31)
                return value_31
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
            return None
        except _Return as returned:
            return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_d64055e73b = False
def fn____npm_cache_packages_e149b34141797f1bdf_d64055e73b(state, local_t2p_l5950_cedf4a1c17_0, local_t2p_l5951_32f6cdfae4_1, local_t2p_l5952_840c3d9e0c_2, local_t2p_l5953_c1b117d9aa_3, local_t2p_l5954_b89a7905b2_4):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_d64055e73b"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_d64055e73b, unit_232313f05355, unit_571c9e1ba29a, unit_8bbb157562b1, unit_d79bc5f7d0bd
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_d64055e73b:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_npm_zod.units.v4.core.schemas_204971f2e2.functions import part_2 as unit_571c9e1ba29a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_d64055e73b = True
    with state._heap.frame(state, (local_t2p_l5950_cedf4a1c17_0, local_t2p_l5951_32f6cdfae4_1, local_t2p_l5952_840c3d9e0c_2, local_t2p_l5953_c1b117d9aa_3, local_t2p_l5954_b89a7905b2_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_6 = _Cell("___npm_cache_packages_e149b34141797f1bdf7181e56e30667a353ec3e85b0e7585c78692f24071ee73c11dc3b64aa3dba401bcb276dd83e5ec7b8a5179f47df2182316020c088fd484_package_v4_core_schemas_js:82964")
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell("handleOptionalResult")
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(2.0)
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell("function handleOptionalResult(payload, result) {\n    // A substituting schema that still failed has no usable answer; yield undefined. Its issues are simply dropped: it ran on a payload of its own, so there is no shared array to truncate and nothing of the caller's to lose with it.\n    payload.value = result.issues.length ? undefined : result.value;\n    return payload;\n}")
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(True)
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(True)
                _stmt_stack[-1].append(value_11)
                def value_12():
                    def invoke(argument0, argument1, argument2, argument3):
                        return unit_571c9e1ba29a.fn____npm_cache_packages_e149b34141797f1bdf_382f4f5763(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                    def clone():
                        return value_12()
                    return _Function(unit_571c9e1ba29a.fn____npm_cache_packages_e149b34141797f1bdf_382f4f5763, invoke, clone, state._function_code(unit_571c9e1ba29a.fn____npm_cache_packages_e149b34141797f1bdf_382f4f5763), (state, ))
                value_13 = _roots.keep(value_12())
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_a11e3bfdc4(state, value_6, value_7, value_8, value_9, value_10, value_11, value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                with _roots.heap.scope_context:
                    try:
                        value_19 = local_t2p_l5950_cedf4a1c17_0.get()
                        value_20 = _Cell(value_19)
                        value_21 = local_t2p_l5954_b89a7905b2_4.get()
                        value_22 = _Cell(value_21)
                        value_23 = _Vector([value_20, value_22], 2)
                        local_t2p_l5955_4ddfcebb91_23 = _roots.bind(_Cell(value_23))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_25 = _roots.keep(local_t2p_l5955_4ddfcebb91_23)
                    value_26 = value_25
                value_27 = _Cell(value_26)
                _stmt_stack[-1].append(value_27)
                value_28 = _Cell("handleOptionalResult")
                _stmt_stack[-1].append(value_28)
                value_29 = _Cell(True)
                _stmt_stack[-1].append(value_29)
                value_30 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_16, value_18, value_27, value_28, value_29)
                _stmt_stack[-1].append(value_30)
                _roots.operands[0].append(value_30)
                return value_30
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_4d201567cf = False
def fn____npm_cache_packages_e149b34141797f1bdf_4d201567cf(state, local_t2p_l6019_13d88af7e0_0, local_t2p_l6020_b7742e6d12_1, local_t2p_l6021_f8e8a29c1d_2, local_t2p_l6022_3c17caae3e_3):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_4d201567cf"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_4d201567cf, unit_ac73ed8aef22
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_4d201567cf:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_4d201567cf = True
    with state._heap.frame(state, (local_t2p_l6019_13d88af7e0_0, local_t2p_l6020_b7742e6d12_1, local_t2p_l6021_f8e8a29c1d_2, local_t2p_l6022_3c17caae3e_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l6022_3c17caae3e_3.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell("def")
                _stmt_stack[-1].append(value_7)
                value_8 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_6, value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell("innerType")
                _stmt_stack[-1].append(value_10)
                value_11 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_9, value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell("_zod")
                _stmt_stack[-1].append(value_13)
                value_14 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_12, value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell("values")
                _stmt_stack[-1].append(value_16)
                value_17 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_15, value_16)
                _stmt_stack[-1].append(value_17)
                _roots.operands[0].append(value_17)
                return value_17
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_8a86284d83 = False
def fn____npm_cache_packages_e149b34141797f1bdf_8a86284d83(state, local_t2p_l6027_215d7b55d4_0, local_t2p_l6028_e91cc4b31b_1, local_t2p_l6029_0ad33225ae_2, local_t2p_l6030_af92ac0fac_3):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_8a86284d83"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_8a86284d83, unit_ac73ed8aef22
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_8a86284d83:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_8a86284d83 = True
    with state._heap.frame(state, (local_t2p_l6027_215d7b55d4_0, local_t2p_l6028_e91cc4b31b_1, local_t2p_l6029_0ad33225ae_2, local_t2p_l6030_af92ac0fac_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l6030_af92ac0fac_3.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell("def")
                _stmt_stack[-1].append(value_7)
                value_8 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_6, value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell("innerType")
                _stmt_stack[-1].append(value_10)
                value_11 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_9, value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell("_zod")
                _stmt_stack[-1].append(value_13)
                value_14 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_12, value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell("pattern")
                _stmt_stack[-1].append(value_16)
                value_17 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_15, value_16)
                _stmt_stack[-1].append(value_17)
                _roots.operands[0].append(value_17)
                return value_17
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_b049e0bcf0 = False
def fn____npm_cache_packages_e149b34141797f1bdf_b049e0bcf0(state, local_t2p_l6365_7e316e187d_0, local_t2p_l6366_a6c327e867_1, local_t2p_l6367_4376256e81_2, local_t2p_l6368_6d9e5dec76_3):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_b049e0bcf0"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_b049e0bcf0, unit_2128f912f635, unit_c5fed1039dd5
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_b049e0bcf0:
        from pcc_npm_zod.units.v4.core.schemas_204971f2e2.functions import part_c as unit_2128f912f635
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_b049e0bcf0 = True
    with state._heap.frame(state, (local_t2p_l6365_7e316e187d_0, local_t2p_l6366_a6c327e867_1, local_t2p_l6367_4376256e81_2, local_t2p_l6368_6d9e5dec76_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l6368_6d9e5dec76_3.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l6365_7e316e187d_0.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l6366_a6c327e867_1.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l6368_6d9e5dec76_3.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(0.0)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_12, value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = local_t2p_l6368_6d9e5dec76_3.get()
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(1.0)
                _stmt_stack[-1].append(value_18)
                value_19 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_17, value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = unit_2128f912f635.fn____npm_cache_packages_e149b34141797f1bdf_8a53c2058f(state, value_6, value_8, value_10, value_15, value_20)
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_55c492c3b5 = False
def fn____npm_cache_packages_e149b34141797f1bdf_55c492c3b5(state, local_t2p_l6369_290b5fdf21_0, local_t2p_l6370_33a1bad84a_1, local_t2p_l6371_1c981e2214_2, local_t2p_l6372_ceee3d44bb_3, local_t2p_l6373_f0eba7dda6_4):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_55c492c3b5"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_55c492c3b5, unit_232313f05355, unit_7b3fe7ddb961, unit_ac73ed8aef22, unit_d79bc5f7d0bd
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_55c492c3b5:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_55c492c3b5 = True
    with state._heap.frame(state, (local_t2p_l6369_290b5fdf21_0, local_t2p_l6370_33a1bad84a_1, local_t2p_l6371_1c981e2214_2, local_t2p_l6372_ceee3d44bb_3, local_t2p_l6373_f0eba7dda6_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    try:
                        value_6 = local_t2p_l6369_290b5fdf21_0.get()
                        local_t2p_l6374_eac352b5fe_6 = value_6
                        _roots.scopes[-1].append(local_t2p_l6374_eac352b5fe_6)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    try:
                        value_8 = "value"
                        value_9 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_8,))
                        local_t2p_l6375_37e60cdd49_9 = value_9
                        _roots.scopes[-1].append(local_t2p_l6375_37e60cdd49_9)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_11 = local_t2p_l6373_f0eba7dda6_4.get()
                            _stmt_stack[-1].append(value_11)
                            value_12 = _Cell(value_11)
                            _stmt_stack[-1].append(value_12)
                            value_13 = _Cell("issues")
                            _stmt_stack[-1].append(value_13)
                            value_14 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_12, value_13)
                            _stmt_stack[-1].append(value_14)
                            value_15 = _Cell(value_14)
                            _stmt_stack[-1].append(value_15)
                            value_16 = _Cell("length")
                            _stmt_stack[-1].append(value_16)
                            value_17 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_15, value_16)
                            _stmt_stack[-1].append(value_17)
                            value_18 = _Cell(value_17)
                            _stmt_stack[-1].append(value_18)
                            value_19 = 0.0
                            value_20 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_19,))
                            _stmt_stack[-1].append(value_20)
                            value_21 = _Cell(value_20)
                            _stmt_stack[-1].append(value_21)
                            value_22 = unit_232313f05355.fn_t2p_rt_core_ts_jsStrictEqual_117061____1e7d8e9286(state, value_18, value_21)
                            value_23 = value_22
                            value_24 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_23,))
                            _stmt_stack[-1].append(value_24)
                            local_t2p_l6376_33e32325a6_24 = value_24
                            _roots.scopes[-1].append(local_t2p_l6376_33e32325a6_24)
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
                            value_26 = local_t2p_l6374_eac352b5fe_6
                            value_27 = _Cell(value_26)
                            _stmt_stack[-1].append(value_27)
                            value_28 = local_t2p_l6375_37e60cdd49_9
                            value_29 = _Cell(value_28)
                            _stmt_stack[-1].append(value_29)
                            value_30 = local_t2p_l6376_33e32325a6_24
                            value_31 = _Cell(value_30)
                            _stmt_stack[-1].append(value_31)
                            value_32 = _Cell(True)
                            _stmt_stack[-1].append(value_32)
                            value_33 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsSetKeyMode_350822____ffe83925bb(state, value_27, value_29, value_31, value_32)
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
                        value_34 = local_t2p_l6376_33e32325a6_24
                        value_35 = value_34
                    value_36 = _roots.keep(value_35)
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
                value_37 = local_t2p_l6369_290b5fdf21_0.get()
                _roots.operands[0].append(value_37)
                return value_37
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                value_38 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _roots.operands[0].append(value_38)
                return value_38
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_d7ef092765 = False
def fn____npm_cache_packages_e149b34141797f1bdf_d7ef092765(state, local_t2p_l6559_bf3118e9d6_0, local_t2p_l6560_a4404a44bf_1, local_t2p_l6561_8540b43738_2, local_t2p_l6562_21faeeacf8_3, local_t2p_l6563_25b9b16e88_4):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_d7ef092765"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_d7ef092765, unit_31bab27ef392, unit_4d89f1d7a209, unit_7b3fe7ddb961, unit_a3f5c78ce292, unit_ac73ed8aef22, unit_cf4162918c00, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f3e69b8f1871, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_d7ef092765:
        from pcc_npm_zod.units.v4.core.schemas_204971f2e2.functions import part_d as unit_31bab27ef392
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_npm_zod.units.v4.core import schemas_204971f2e2 as unit_cf4162918c00
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_d7ef092765 = True
    with state._heap.frame(state, (local_t2p_l6559_bf3118e9d6_0, local_t2p_l6560_a4404a44bf_1, local_t2p_l6561_8540b43738_2, local_t2p_l6562_21faeeacf8_3, local_t2p_l6563_25b9b16e88_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_6 = state.global____npm_cache_packages_e149b34141797f1bdf_89a613e8f2.get()
                        _stmt_stack[-1].append(value_6)
                        value_7 = _Cell(value_6)
                        _stmt_stack[-1].append(value_7)
                        value_8 = _Cell("$ZodType")
                        _stmt_stack[-1].append(value_8)
                        value_9 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_7, value_8)
                        _stmt_stack[-1].append(value_9)
                        local_t2p_l6564_95eff74d71_9 = value_9
                        _roots.scopes[-1].append(local_t2p_l6564_95eff74d71_9)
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
                        value_11 = local_t2p_l6564_95eff74d71_9
                        value_12 = _Cell(value_11)
                        _stmt_stack[-1].append(value_12)
                        value_13 = "init"
                        value_14 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_13,))
                        _stmt_stack[-1].append(value_14)
                        value_15 = _Cell(value_14)
                        _stmt_stack[-1].append(value_15)
                        value_16 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_12, value_15)
                        _stmt_stack[-1].append(value_16)
                        local_t2p_l6565_6888ebfed5_16 = value_16
                        _roots.scopes[-1].append(local_t2p_l6565_6888ebfed5_16)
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
                        value_18 = local_t2p_l6564_95eff74d71_9
                        value_19 = _Cell(value_18)
                        _stmt_stack[-1].append(value_19)
                        value_20 = local_t2p_l6565_6888ebfed5_16
                        value_21 = _Cell(value_20)
                        _stmt_stack[-1].append(value_21)
                        value_22 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_19, value_21)
                        _stmt_stack[-1].append(value_22)
                        local_t2p_l6566_5b81dd0497_22 = value_22
                        _roots.scopes[-1].append(local_t2p_l6566_5b81dd0497_22)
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
                    value_24 = local_t2p_l6566_5b81dd0497_22
                    value_25 = _Cell(value_24)
                    _stmt_stack[-1].append(value_25)
                    value_26 = local_t2p_l6564_95eff74d71_9
                    value_27 = _Cell(value_26)
                    _stmt_stack[-1].append(value_27)
                    value_28 = local_t2p_l6565_6888ebfed5_16
                    value_29 = _Cell(value_28)
                    _stmt_stack[-1].append(value_29)
                    with _roots.heap.scope_context:
                        try:
                            value_30 = local_t2p_l6562_21faeeacf8_3.get()
                            value_31 = _Cell(value_30)
                            value_32 = local_t2p_l6563_25b9b16e88_4.get()
                            value_33 = _Cell(value_32)
                            value_34 = _Vector([value_31, value_33], 2)
                            local_t2p_l6567_6e3162f63c_34 = _roots.bind(_Cell(value_34))
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_36 = _roots.keep(local_t2p_l6567_6e3162f63c_34)
                        value_37 = value_36
                    value_38 = _Cell(value_37)
                    _stmt_stack[-1].append(value_38)
                    value_39 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_25, value_27, value_29, value_38)
                    _stmt_stack[-1].append(value_39)
                    value_40 = value_39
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
                        value_41 = local_t2p_l6562_21faeeacf8_3.get()
                        _stmt_stack[-1].append(value_41)
                        value_42 = _Cell(value_41)
                        _stmt_stack[-1].append(value_42)
                        value_43 = _Cell("_zod")
                        _stmt_stack[-1].append(value_43)
                        value_44 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_42, value_43)
                        _stmt_stack[-1].append(value_44)
                        local_t2p_l6568_319934f613_44 = value_44
                        _roots.scopes[-1].append(local_t2p_l6568_319934f613_44)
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
                        value_46 = "parse"
                        value_47 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_46,))
                        local_t2p_l6569_33e52f9f5d_47 = value_47
                        _roots.scopes[-1].append(local_t2p_l6569_33e52f9f5d_47)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_49 = _Cell("")
                            _stmt_stack[-1].append(value_49)
                            value_50 = _Cell(2.0)
                            _stmt_stack[-1].append(value_50)
                            value_51 = _Cell("(payload, _ctx) => {\n        if (typeof payload.value !== \"number\" || !Number.isNaN(payload.value)) {\n            payload.issues.push({\n                input: payload.value,\n                inst,\n                expected: \"nan\",\n                code: \"invalid_type\",\n            });\n            return payload;\n        }\n        return payload;\n    }")
                            _stmt_stack[-1].append(value_51)
                            value_52 = _Cell(False)
                            _stmt_stack[-1].append(value_52)
                            value_53 = _Cell(True)
                            _stmt_stack[-1].append(value_53)
                            value_54 = local_t2p_l6562_21faeeacf8_3.get()
                            _stmt_stack[-1].append(value_54)
                            value_55 = _Cell(value_54)
                            _stmt_stack[-1].append(value_55)
                            def value_56(capture0):
                                def invoke(argument1, argument2, argument3, argument4):
                                    return unit_31bab27ef392.fn____npm_cache_packages_e149b34141797f1bdf_3210342d4b(state, capture0, _Cell(argument1), _Cell(argument2), _Cell(argument3), _Cell(argument4))
                                def clone():
                                    value_57 = capture0.get()
                                    value_58 = _storage._copy_e18b50ad06c684(value_57, True)
                                    value_59 = _Cell(value_58)
                                    return value_56(value_59)
                                return _Function(unit_31bab27ef392.fn____npm_cache_packages_e149b34141797f1bdf_3210342d4b, invoke, clone, state._function_code(unit_31bab27ef392.fn____npm_cache_packages_e149b34141797f1bdf_3210342d4b), (state, capture0,))
                            value_60 = _roots.keep(value_56(value_55))
                            value_61 = _Cell(value_60)
                            _stmt_stack[-1].append(value_61)
                            value_62 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSourceCallable_69742____9385e20999(state, value_49, value_50, value_51, value_52, value_53, value_61)
                            _stmt_stack[-1].append(value_62)
                            local_t2p_l6570_ef6a40b465_62 = value_62
                            _roots.scopes[-1].append(local_t2p_l6570_ef6a40b465_62)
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
                            value_64 = local_t2p_l6568_319934f613_44
                            value_65 = _Cell(value_64)
                            _stmt_stack[-1].append(value_65)
                            value_66 = local_t2p_l6569_33e52f9f5d_47
                            value_67 = _Cell(value_66)
                            _stmt_stack[-1].append(value_67)
                            value_68 = local_t2p_l6570_ef6a40b465_62
                            value_69 = _Cell(value_68)
                            _stmt_stack[-1].append(value_69)
                            value_70 = _Cell(True)
                            _stmt_stack[-1].append(value_70)
                            value_71 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsSetKeyMode_350822____ffe83925bb(state, value_65, value_67, value_69, value_70)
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
                        value_72 = local_t2p_l6570_ef6a40b465_62
                        value_73 = value_72
                    value_74 = _roots.keep(value_73)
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
                value_75 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _roots.operands[0].append(value_75)
                return value_75
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_f2c72e4d5b = False
def fn____npm_cache_packages_e149b34141797f1bdf_f2c72e4d5b(state, local_t2p_l6708_e4c04f3b7d_0, local_t2p_l6709_58f17d9fb6_1, local_t2p_l6710_885dd1f18e_2, local_t2p_l6711_329027dbb9_3):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_f2c72e4d5b"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_f2c72e4d5b, unit_ac73ed8aef22
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_f2c72e4d5b:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_f2c72e4d5b = True
    with state._heap.frame(state, (local_t2p_l6708_e4c04f3b7d_0, local_t2p_l6709_58f17d9fb6_1, local_t2p_l6710_885dd1f18e_2, local_t2p_l6711_329027dbb9_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l6711_329027dbb9_3.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell("def")
                _stmt_stack[-1].append(value_7)
                value_8 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_6, value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell("in")
                _stmt_stack[-1].append(value_10)
                value_11 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_9, value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell("_zod")
                _stmt_stack[-1].append(value_13)
                value_14 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_12, value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell("values")
                _stmt_stack[-1].append(value_16)
                value_17 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_15, value_16)
                _stmt_stack[-1].append(value_17)
                _roots.operands[0].append(value_17)
                return value_17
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_a1f9f36cdc = False
def fn____npm_cache_packages_e149b34141797f1bdf_a1f9f36cdc(state, local_t2p_l7183_6b2b7ba4bd_0, local_t2p_l7184_198ce0e1aa_1, local_t2p_l7185_f49fd77a01_2) -> None:
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_a1f9f36cdc"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_a1f9f36cdc, unit_3d8dc11f01f2, unit_a28d0c353178
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_a1f9f36cdc:
        from pcc_npm_zod.units.v4.core.schemas_204971f2e2.functions import part_5 as unit_3d8dc11f01f2
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_a1f9f36cdc = True
    with state._heap.frame(state, (local_t2p_l7183_6b2b7ba4bd_0, local_t2p_l7184_198ce0e1aa_1, local_t2p_l7185_f49fd77a01_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_4 = local_t2p_l7185_f49fd77a01_2.get()
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell("parsedArgs_103028")
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l7185_f49fd77a01_2.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncValue_8697____add93f7c70(state, value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncInitialize_6860___c134219cba(state, value_5, value_6, value_10)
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
                value_12 = local_t2p_l7185_f49fd77a01_2.get()
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = local_t2p_l7183_6b2b7ba4bd_0.get()
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = local_t2p_l7184_198ce0e1aa_1.get()
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                def value_18(capture0, capture1):
                    def invoke(argument2):
                        return unit_3d8dc11f01f2.fn____npm_cache_packages_e149b34141797f1bdf_846816e51c(state, capture0, capture1, _Cell(argument2))
                    def clone():
                        value_19 = capture0.get()
                        value_20 = _storage._copy_e18b50ad06c684(value_19, True)
                        value_21 = _Cell(value_20)
                        value_22 = capture1.get()
                        value_23 = _storage._copy_e18b50ad06c684(value_22, True)
                        value_24 = _Cell(value_23)
                        return value_18(value_21, value_24)
                    return _Function(unit_3d8dc11f01f2.fn____npm_cache_packages_e149b34141797f1bdf_846816e51c, invoke, clone, state._function_code(unit_3d8dc11f01f2.fn____npm_cache_packages_e149b34141797f1bdf_846816e51c), (state, capture0, capture1,))
                value_25 = _roots.keep(value_18(value_15, value_17))
                value_26 = _Cell(value_25)
                _stmt_stack[-1].append(value_26)
                value_27 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_13, value_26)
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_5915b3c036 = False
def fn____npm_cache_packages_e149b34141797f1bdf_5915b3c036(state, local_t2p_l7193_0457cbe106_0, local_t2p_l7194_2e3729dbb4_1, local_t2p_l7195_96f06ecf15_2) -> None:
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_5915b3c036"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_5915b3c036, unit_a28d0c353178
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_5915b3c036:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_5915b3c036 = True
    with state._heap.frame(state, (local_t2p_l7193_0457cbe106_0, local_t2p_l7194_2e3729dbb4_1, local_t2p_l7195_96f06ecf15_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_4 = local_t2p_l7195_96f06ecf15_2.get()
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = local_t2p_l7195_96f06ecf15_2.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell("args_103002")
                _stmt_stack[-1].append(value_8)
                value_9 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_7238____71252ce387(state, value_7, value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncSetValue_8875____c00cfb70de(state, value_5, value_10)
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
                value_12 = local_t2p_l7195_96f06ecf15_2.get()
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = local_t2p_l7193_0457cbe106_0.get()
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = local_t2p_l7194_2e3729dbb4_1.get()
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                def value_18(capture0, capture1):
                    def invoke(argument2):
                        return fn____npm_cache_packages_e149b34141797f1bdf_a1f9f36cdc(state, capture0, capture1, _Cell(argument2))
                    def clone():
                        value_19 = capture0.get()
                        value_20 = _storage._copy_e18b50ad06c684(value_19, True)
                        value_21 = _Cell(value_20)
                        value_22 = capture1.get()
                        value_23 = _storage._copy_e18b50ad06c684(value_22, True)
                        value_24 = _Cell(value_23)
                        return value_18(value_21, value_24)
                    return _Function(fn____npm_cache_packages_e149b34141797f1bdf_a1f9f36cdc, invoke, clone, state._function_code(fn____npm_cache_packages_e149b34141797f1bdf_a1f9f36cdc), (state, capture0, capture1,))
                value_25 = _roots.keep(value_18(value_15, value_17))
                value_26 = _Cell(value_25)
                _stmt_stack[-1].append(value_26)
                value_27 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_13, value_26)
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_51506a0ebd = False
def fn____npm_cache_packages_e149b34141797f1bdf_51506a0ebd(state, local_t2p_l7196_032b168592_0, local_t2p_l7197_fe5f37f949_1, local_t2p_l7198_78e6e6fbc1_2) -> None:
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_51506a0ebd"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_51506a0ebd, unit_571c9e1ba29a, unit_978244ecfe9e, unit_a28d0c353178
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_51506a0ebd:
        from pcc_npm_zod.units.v4.core.schemas_204971f2e2.functions import part_2 as unit_571c9e1ba29a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_51506a0ebd = True
    with state._heap.frame(state, (local_t2p_l7196_032b168592_0, local_t2p_l7197_fe5f37f949_1, local_t2p_l7198_78e6e6fbc1_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_4 = local_t2p_l7198_78e6e6fbc1_2.get()
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncValue_8697____add93f7c70(state, value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_7)
                if value_8:
                    _stmt_stack.append([])
                    try:
                        value_9 = local_t2p_l7198_78e6e6fbc1_2.get()
                        _stmt_stack[-1].append(value_9)
                        value_10 = _Cell(value_9)
                        _stmt_stack[-1].append(value_10)
                        value_11 = local_t2p_l7196_032b168592_0.get()
                        _stmt_stack[-1].append(value_11)
                        value_12 = _Cell(value_11)
                        _stmt_stack[-1].append(value_12)
                        value_13 = local_t2p_l7197_fe5f37f949_1.get()
                        _stmt_stack[-1].append(value_13)
                        value_14 = _Cell(value_13)
                        _stmt_stack[-1].append(value_14)
                        def value_15(capture0, capture1):
                            def invoke(argument2):
                                return unit_571c9e1ba29a.fn____npm_cache_packages_e149b34141797f1bdf_92eb59fd52(state, capture0, capture1, _Cell(argument2))
                            def clone():
                                value_16 = capture0.get()
                                value_17 = _storage._copy_e18b50ad06c684(value_16, True)
                                value_18 = _Cell(value_17)
                                value_19 = capture1.get()
                                value_20 = _storage._copy_e18b50ad06c684(value_19, True)
                                value_21 = _Cell(value_20)
                                return value_15(value_18, value_21)
                            return _Function(unit_571c9e1ba29a.fn____npm_cache_packages_e149b34141797f1bdf_92eb59fd52, invoke, clone, state._function_code(unit_571c9e1ba29a.fn____npm_cache_packages_e149b34141797f1bdf_92eb59fd52), (state, capture0, capture1,))
                        value_22 = _roots.keep(value_15(value_12, value_14))
                        value_23 = _Cell(value_22)
                        _stmt_stack[-1].append(value_23)
                        value_24 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_10, value_23)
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
                    _stmt_stack.append([])
                    try:
                        value_25 = local_t2p_l7198_78e6e6fbc1_2.get()
                        _stmt_stack[-1].append(value_25)
                        value_26 = _Cell(value_25)
                        _stmt_stack[-1].append(value_26)
                        value_27 = local_t2p_l7196_032b168592_0.get()
                        _stmt_stack[-1].append(value_27)
                        value_28 = _Cell(value_27)
                        _stmt_stack[-1].append(value_28)
                        value_29 = local_t2p_l7197_fe5f37f949_1.get()
                        _stmt_stack[-1].append(value_29)
                        value_30 = _Cell(value_29)
                        _stmt_stack[-1].append(value_30)
                        def value_31(capture0, capture1):
                            def invoke(argument2):
                                return fn____npm_cache_packages_e149b34141797f1bdf_5915b3c036(state, capture0, capture1, _Cell(argument2))
                            def clone():
                                value_32 = capture0.get()
                                value_33 = _storage._copy_e18b50ad06c684(value_32, True)
                                value_34 = _Cell(value_33)
                                value_35 = capture1.get()
                                value_36 = _storage._copy_e18b50ad06c684(value_35, True)
                                value_37 = _Cell(value_36)
                                return value_31(value_34, value_37)
                            return _Function(fn____npm_cache_packages_e149b34141797f1bdf_5915b3c036, invoke, clone, state._function_code(fn____npm_cache_packages_e149b34141797f1bdf_5915b3c036), (state, capture0, capture1,))
                        value_38 = _roots.keep(value_31(value_28, value_30))
                        value_39 = _Cell(value_38)
                        _stmt_stack[-1].append(value_39)
                        value_40 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_26, value_39)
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_876468dd18 = False
def fn____npm_cache_packages_e149b34141797f1bdf_876468dd18(state, local_t2p_l7294_83f6000f64_0, local_t2p_l7295_6a2dd1a181_1, local_t2p_l7296_53d8086625_2, local_t2p_l7297_2e2e60db0d_3, local_t2p_l7298_f634c51d3f_4):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_876468dd18"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_876468dd18, unit_c5fed1039dd5, unit_ed7ded5195a6
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_876468dd18:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_npm_zod.units.v4.core.schemas_204971f2e2.functions import part_4 as unit_ed7ded5195a6
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_876468dd18 = True
    with state._heap.frame(state, (local_t2p_l7294_83f6000f64_0, local_t2p_l7295_6a2dd1a181_1, local_t2p_l7296_53d8086625_2, local_t2p_l7297_2e2e60db0d_3, local_t2p_l7298_f634c51d3f_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_6 = local_t2p_l7294_83f6000f64_0.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = local_t2p_l7298_f634c51d3f_4.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = local_t2p_l7295_6a2dd1a181_1.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = local_t2p_l7296_53d8086625_2.get()
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = local_t2p_l7298_f634c51d3f_4.get()
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(0.0)
                _stmt_stack[-1].append(value_16)
                value_17 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_15, value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = unit_ed7ded5195a6.fn____npm_cache_packages_e149b34141797f1bdf_b2fd2ef814(state, value_7, value_9, value_11, value_13, value_18)
                _stmt_stack[-1].append(value_19)
                _roots.operands[0].append(value_19)
                return value_19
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_e1a682ac07 = False
def fn____npm_cache_packages_e149b34141797f1bdf_e1a682ac07(state, local_t2p_l7299_58485b41fb_0, local_t2p_l7300_6668d7cdf5_1, local_t2p_l7301_189ad529ea_2, local_t2p_l7302_0e9ff3769c_3, local_t2p_l7303_74f98c17ce_4):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_e1a682ac07"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_e1a682ac07, unit_3d0c4d3b503e, unit_4d89f1d7a209, unit_6b0841f9b1e1, unit_7b3fe7ddb961, unit_9cf40e83cb9a, unit_a3f5c78ce292, unit_ac73ed8aef22, unit_af5bb352bec5, unit_b2f09dbb9d56, unit_cf4162918c00, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f3e69b8f1871, unit_fa6768f26563, unit_fb61c2c6814e
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_e1a682ac07:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_npm_zod.units.v4.core.schemas_204971f2e2.functions import part_1 as unit_6b0841f9b1e1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_npm_zod.units.v4.core.schemas_204971f2e2.functions import part_6 as unit_af5bb352bec5
        from pcc_npm_zod.units.v4.core.schemas_204971f2e2.functions import part_8 as unit_b2f09dbb9d56
        from pcc_npm_zod.units.v4.core import schemas_204971f2e2 as unit_cf4162918c00
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        from pcc_npm_zod.units.v4.core.schemas_204971f2e2.functions import part_7 as unit_fb61c2c6814e
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_e1a682ac07 = True
    with state._heap.frame(state, (local_t2p_l7299_58485b41fb_0, local_t2p_l7300_6668d7cdf5_1, local_t2p_l7301_189ad529ea_2, local_t2p_l7302_0e9ff3769c_3, local_t2p_l7303_74f98c17ce_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_6 = state.global____npm_cache_packages_e149b34141797f1bdf_89a613e8f2.get()
                        _stmt_stack[-1].append(value_6)
                        value_7 = _Cell(value_6)
                        _stmt_stack[-1].append(value_7)
                        value_8 = _Cell("$ZodType")
                        _stmt_stack[-1].append(value_8)
                        value_9 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_7, value_8)
                        _stmt_stack[-1].append(value_9)
                        local_t2p_l7304_a0af73dd80_9 = value_9
                        _roots.scopes[-1].append(local_t2p_l7304_a0af73dd80_9)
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
                        value_11 = local_t2p_l7304_a0af73dd80_9
                        value_12 = _Cell(value_11)
                        _stmt_stack[-1].append(value_12)
                        value_13 = "init"
                        value_14 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_13,))
                        _stmt_stack[-1].append(value_14)
                        value_15 = _Cell(value_14)
                        _stmt_stack[-1].append(value_15)
                        value_16 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_12, value_15)
                        _stmt_stack[-1].append(value_16)
                        local_t2p_l7305_4e34bc9974_16 = value_16
                        _roots.scopes[-1].append(local_t2p_l7305_4e34bc9974_16)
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
                        value_18 = local_t2p_l7304_a0af73dd80_9
                        value_19 = _Cell(value_18)
                        _stmt_stack[-1].append(value_19)
                        value_20 = local_t2p_l7305_4e34bc9974_16
                        value_21 = _Cell(value_20)
                        _stmt_stack[-1].append(value_21)
                        value_22 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_19, value_21)
                        _stmt_stack[-1].append(value_22)
                        local_t2p_l7306_9980376a8d_22 = value_22
                        _roots.scopes[-1].append(local_t2p_l7306_9980376a8d_22)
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
                    value_24 = local_t2p_l7306_9980376a8d_22
                    value_25 = _Cell(value_24)
                    _stmt_stack[-1].append(value_25)
                    value_26 = local_t2p_l7304_a0af73dd80_9
                    value_27 = _Cell(value_26)
                    _stmt_stack[-1].append(value_27)
                    value_28 = local_t2p_l7305_4e34bc9974_16
                    value_29 = _Cell(value_28)
                    _stmt_stack[-1].append(value_29)
                    with _roots.heap.scope_context:
                        try:
                            value_30 = local_t2p_l7302_0e9ff3769c_3.get()
                            value_31 = _Cell(value_30)
                            value_32 = local_t2p_l7303_74f98c17ce_4.get()
                            value_33 = _Cell(value_32)
                            value_34 = _Vector([value_31, value_33], 2)
                            local_t2p_l7307_71721f9ba3_34 = _roots.bind(_Cell(value_34))
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_36 = _roots.keep(local_t2p_l7307_71721f9ba3_34)
                        value_37 = value_36
                    value_38 = _Cell(value_37)
                    _stmt_stack[-1].append(value_38)
                    value_39 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_25, value_27, value_29, value_38)
                    _stmt_stack[-1].append(value_39)
                    value_40 = value_39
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
                        value_41 = _Cell("Object")
                        _stmt_stack[-1].append(value_41)
                        value_42 = _Cell(True)
                        _stmt_stack[-1].append(value_42)
                        value_43 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_41, value_42)
                        _stmt_stack[-1].append(value_43)
                        local_t2p_l7308_4eec0c69f5_43 = value_43
                        _roots.scopes[-1].append(local_t2p_l7308_4eec0c69f5_43)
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
                        value_45 = local_t2p_l7308_4eec0c69f5_43
                        value_46 = _Cell(value_45)
                        _stmt_stack[-1].append(value_46)
                        value_47 = "defineProperty"
                        value_48 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_47,))
                        _stmt_stack[-1].append(value_48)
                        value_49 = _Cell(value_48)
                        _stmt_stack[-1].append(value_49)
                        value_50 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_46, value_49)
                        _stmt_stack[-1].append(value_50)
                        local_t2p_l7309_f4b5666c0a_50 = value_50
                        _roots.scopes[-1].append(local_t2p_l7309_f4b5666c0a_50)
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
                        value_52 = local_t2p_l7308_4eec0c69f5_43
                        value_53 = _Cell(value_52)
                        _stmt_stack[-1].append(value_53)
                        value_54 = local_t2p_l7309_f4b5666c0a_50
                        value_55 = _Cell(value_54)
                        _stmt_stack[-1].append(value_55)
                        value_56 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_53, value_55)
                        _stmt_stack[-1].append(value_56)
                        local_t2p_l7310_80526497f5_56 = value_56
                        _roots.scopes[-1].append(local_t2p_l7310_80526497f5_56)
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
                    value_58 = local_t2p_l7310_80526497f5_56
                    value_59 = _Cell(value_58)
                    _stmt_stack[-1].append(value_59)
                    value_60 = local_t2p_l7308_4eec0c69f5_43
                    value_61 = _Cell(value_60)
                    _stmt_stack[-1].append(value_61)
                    value_62 = local_t2p_l7309_f4b5666c0a_50
                    value_63 = _Cell(value_62)
                    _stmt_stack[-1].append(value_63)
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_64 = local_t2p_l7302_0e9ff3769c_3.get()
                            _stmt_stack[-1].append(value_64)
                            value_65 = _Cell(value_64)
                            _stmt_stack[-1].append(value_65)
                            value_66 = "_def"
                            value_67 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_66,))
                            _stmt_stack[-1].append(value_67)
                            value_68 = _Cell(value_67)
                            _stmt_stack[-1].append(value_68)
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    value_69 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsObjectNew_20922____a57459e7b5(state)
                                    _stmt_stack[-1].append(value_69)
                                    local_t2p_l7311_b2c85c1bc9_69 = value_69
                                    _roots.scopes[-1].append(local_t2p_l7311_b2c85c1bc9_69)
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
                                    value_71 = local_t2p_l7311_b2c85c1bc9_69
                                    value_72 = _Cell(value_71)
                                    _stmt_stack[-1].append(value_72)
                                    value_73 = _Cell("value")
                                    _stmt_stack[-1].append(value_73)
                                    value_74 = local_t2p_l7303_74f98c17ce_4.get()
                                    _stmt_stack[-1].append(value_74)
                                    value_75 = _Cell(value_74)
                                    _stmt_stack[-1].append(value_75)
                                    value_76 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_72, value_73, value_75)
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
                                value_77 = local_t2p_l7311_b2c85c1bc9_69
                                value_78 = value_77
                            value_79 = _Cell(value_78)
                            _stmt_stack[-1].append(value_79)
                            value_80 = _roots.keep(_Vector([value_65, value_68, value_79], 3))
                            local_t2p_l7312_970844076a_80 = _roots.bind(_Cell(value_80))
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
                        value_82 = _roots.keep(local_t2p_l7312_970844076a_80)
                        value_83 = value_82
                    value_84 = _Cell(value_83)
                    _stmt_stack[-1].append(value_84)
                    value_85 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_59, value_61, value_63, value_84)
                    _stmt_stack[-1].append(value_85)
                    value_86 = value_85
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
                        value_87 = local_t2p_l7302_0e9ff3769c_3.get()
                        _stmt_stack[-1].append(value_87)
                        value_88 = _Cell(value_87)
                        _stmt_stack[-1].append(value_88)
                        value_89 = _Cell("_zod")
                        _stmt_stack[-1].append(value_89)
                        value_90 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_88, value_89)
                        _stmt_stack[-1].append(value_90)
                        local_t2p_l7313_b8cc8e6036_90 = value_90
                        _roots.scopes[-1].append(local_t2p_l7313_b8cc8e6036_90)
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
                        value_92 = "def"
                        value_93 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_92,))
                        local_t2p_l7314_b87d432871_93 = value_93
                        _roots.scopes[-1].append(local_t2p_l7314_b87d432871_93)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    with _roots.heap.scope_context:
                        try:
                            value_95 = local_t2p_l7303_74f98c17ce_4.get()
                            local_t2p_l7315_ad8ff65107_95 = value_95
                            _roots.scopes[-1].append(local_t2p_l7315_ad8ff65107_95)
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_97 = local_t2p_l7313_b8cc8e6036_90
                            value_98 = _Cell(value_97)
                            _stmt_stack[-1].append(value_98)
                            value_99 = local_t2p_l7314_b87d432871_93
                            value_100 = _Cell(value_99)
                            _stmt_stack[-1].append(value_100)
                            value_101 = local_t2p_l7315_ad8ff65107_95
                            value_102 = _Cell(value_101)
                            _stmt_stack[-1].append(value_102)
                            value_103 = _Cell(True)
                            _stmt_stack[-1].append(value_103)
                            value_104 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsSetKeyMode_350822____ffe83925bb(state, value_98, value_100, value_102, value_103)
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
                        value_105 = local_t2p_l7315_ad8ff65107_95
                        value_106 = value_105
                    value_107 = _roots.keep(value_106)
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
                        value_108 = local_t2p_l7302_0e9ff3769c_3.get()
                        local_t2p_l7316_64e89bc838_108 = value_108
                        _roots.scopes[-1].append(local_t2p_l7316_64e89bc838_108)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    try:
                        value_110 = "implement"
                        value_111 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_110,))
                        local_t2p_l7317_2cfd6e263d_111 = value_111
                        _roots.scopes[-1].append(local_t2p_l7317_2cfd6e263d_111)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_113 = _Cell("")
                            _stmt_stack[-1].append(value_113)
                            value_114 = _Cell(1.0)
                            _stmt_stack[-1].append(value_114)
                            value_115 = _Cell("(func) => {\n        if (typeof func !== \"function\") {\n            throw new Error(\"implement() must be called with a function\");\n        }\n        // Defined inline so the closure stays anonymous: binding it to a `const` first names it, which costs 256 bytes per implemented function.\n        return Object.defineProperty(function (...args) {\n            const parsedArgs = inst._def.input ? parse(inst._def.input, args) : args;\n            const result = Reflect.apply(func, this, parsedArgs);\n            if (inst._def.output) {\n                return parse(inst._def.output, result);\n            }\n            return result;\n        }, \"_zod\", { value: inst._zod, enumerable: false });\n    }")
                            _stmt_stack[-1].append(value_115)
                            value_116 = _Cell(False)
                            _stmt_stack[-1].append(value_116)
                            value_117 = _Cell(True)
                            _stmt_stack[-1].append(value_117)
                            value_118 = local_t2p_l7302_0e9ff3769c_3.get()
                            _stmt_stack[-1].append(value_118)
                            value_119 = _Cell(value_118)
                            _stmt_stack[-1].append(value_119)
                            def value_120(capture0):
                                def invoke(argument1, argument2, argument3, argument4):
                                    return unit_b2f09dbb9d56.fn____npm_cache_packages_e149b34141797f1bdf_296d5162c3(state, capture0, _Cell(argument1), _Cell(argument2), _Cell(argument3), _Cell(argument4))
                                def clone():
                                    value_121 = capture0.get()
                                    value_122 = _storage._copy_e18b50ad06c684(value_121, True)
                                    value_123 = _Cell(value_122)
                                    return value_120(value_123)
                                return _Function(unit_b2f09dbb9d56.fn____npm_cache_packages_e149b34141797f1bdf_296d5162c3, invoke, clone, state._function_code(unit_b2f09dbb9d56.fn____npm_cache_packages_e149b34141797f1bdf_296d5162c3), (state, capture0,))
                            value_124 = _roots.keep(value_120(value_119))
                            value_125 = _Cell(value_124)
                            _stmt_stack[-1].append(value_125)
                            value_126 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSourceCallable_69742____9385e20999(state, value_113, value_114, value_115, value_116, value_117, value_125)
                            _stmt_stack[-1].append(value_126)
                            local_t2p_l7318_7ffcfcc577_126 = value_126
                            _roots.scopes[-1].append(local_t2p_l7318_7ffcfcc577_126)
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
                            value_128 = local_t2p_l7316_64e89bc838_108
                            value_129 = _Cell(value_128)
                            _stmt_stack[-1].append(value_129)
                            value_130 = local_t2p_l7317_2cfd6e263d_111
                            value_131 = _Cell(value_130)
                            _stmt_stack[-1].append(value_131)
                            value_132 = local_t2p_l7318_7ffcfcc577_126
                            value_133 = _Cell(value_132)
                            _stmt_stack[-1].append(value_133)
                            value_134 = _Cell(True)
                            _stmt_stack[-1].append(value_134)
                            value_135 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsSetKeyMode_350822____ffe83925bb(state, value_129, value_131, value_133, value_134)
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
                        value_136 = local_t2p_l7318_7ffcfcc577_126
                        value_137 = value_136
                    value_138 = _roots.keep(value_137)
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
                        value_139 = local_t2p_l7302_0e9ff3769c_3.get()
                        local_t2p_l7319_5a6fdb44f0_139 = value_139
                        _roots.scopes[-1].append(local_t2p_l7319_5a6fdb44f0_139)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    try:
                        value_141 = "implementAsync"
                        value_142 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_141,))
                        local_t2p_l7320_0839b8923b_142 = value_142
                        _roots.scopes[-1].append(local_t2p_l7320_0839b8923b_142)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_144 = _Cell("")
                            _stmt_stack[-1].append(value_144)
                            value_145 = _Cell(1.0)
                            _stmt_stack[-1].append(value_145)
                            value_146 = _Cell("(func) => {\n        if (typeof func !== \"function\") {\n            throw new Error(\"implementAsync() must be called with a function\");\n        }\n        return Object.defineProperty(async function (...args) {\n            const parsedArgs = inst._def.input ? await parseAsync(inst._def.input, args) : args;\n            const result = await Reflect.apply(func, this, parsedArgs);\n            if (inst._def.output) {\n                return await parseAsync(inst._def.output, result);\n            }\n            return result;\n        }, \"_zod\", { value: inst._zod, enumerable: false });\n    }")
                            _stmt_stack[-1].append(value_146)
                            value_147 = _Cell(False)
                            _stmt_stack[-1].append(value_147)
                            value_148 = _Cell(True)
                            _stmt_stack[-1].append(value_148)
                            value_149 = local_t2p_l7302_0e9ff3769c_3.get()
                            _stmt_stack[-1].append(value_149)
                            value_150 = _Cell(value_149)
                            _stmt_stack[-1].append(value_150)
                            def value_151(capture0):
                                def invoke(argument1, argument2, argument3, argument4):
                                    return unit_6b0841f9b1e1.fn____npm_cache_packages_e149b34141797f1bdf_06d4d9a205(state, capture0, _Cell(argument1), _Cell(argument2), _Cell(argument3), _Cell(argument4))
                                def clone():
                                    value_152 = capture0.get()
                                    value_153 = _storage._copy_e18b50ad06c684(value_152, True)
                                    value_154 = _Cell(value_153)
                                    return value_151(value_154)
                                return _Function(unit_6b0841f9b1e1.fn____npm_cache_packages_e149b34141797f1bdf_06d4d9a205, invoke, clone, state._function_code(unit_6b0841f9b1e1.fn____npm_cache_packages_e149b34141797f1bdf_06d4d9a205), (state, capture0,))
                            value_155 = _roots.keep(value_151(value_150))
                            value_156 = _Cell(value_155)
                            _stmt_stack[-1].append(value_156)
                            value_157 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSourceCallable_69742____9385e20999(state, value_144, value_145, value_146, value_147, value_148, value_156)
                            _stmt_stack[-1].append(value_157)
                            local_t2p_l7321_01064952c8_157 = value_157
                            _roots.scopes[-1].append(local_t2p_l7321_01064952c8_157)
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
                            value_159 = local_t2p_l7319_5a6fdb44f0_139
                            value_160 = _Cell(value_159)
                            _stmt_stack[-1].append(value_160)
                            value_161 = local_t2p_l7320_0839b8923b_142
                            value_162 = _Cell(value_161)
                            _stmt_stack[-1].append(value_162)
                            value_163 = local_t2p_l7321_01064952c8_157
                            value_164 = _Cell(value_163)
                            _stmt_stack[-1].append(value_164)
                            value_165 = _Cell(True)
                            _stmt_stack[-1].append(value_165)
                            value_166 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsSetKeyMode_350822____ffe83925bb(state, value_160, value_162, value_164, value_165)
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
                        value_167 = local_t2p_l7321_01064952c8_157
                        value_168 = value_167
                    value_169 = _roots.keep(value_168)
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
                        value_170 = local_t2p_l7302_0e9ff3769c_3.get()
                        _stmt_stack[-1].append(value_170)
                        value_171 = _Cell(value_170)
                        _stmt_stack[-1].append(value_171)
                        value_172 = _Cell("_zod")
                        _stmt_stack[-1].append(value_172)
                        value_173 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_171, value_172)
                        _stmt_stack[-1].append(value_173)
                        local_t2p_l7322_2902c7e7d9_173 = value_173
                        _roots.scopes[-1].append(local_t2p_l7322_2902c7e7d9_173)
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
                        value_175 = "parse"
                        value_176 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_175,))
                        local_t2p_l7323_e1fda51d66_176 = value_176
                        _roots.scopes[-1].append(local_t2p_l7323_e1fda51d66_176)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_178 = _Cell("")
                            _stmt_stack[-1].append(value_178)
                            value_179 = _Cell(2.0)
                            _stmt_stack[-1].append(value_179)
                            value_180 = _Cell("(payload, _ctx) => {\n        if (typeof payload.value !== \"function\") {\n            payload.issues.push({\n                code: \"invalid_type\",\n                expected: \"function\",\n                input: payload.value,\n                inst,\n            });\n            return payload;\n        }\n        // Check if output is a promise type to determine if we should use async implementation\n        const hasPromiseOutput = inst._def.output && inst._def.output._zod.def.type === \"promise\";\n        if (hasPromiseOutput) {\n            payload.value = inst.implementAsync(payload.value);\n        }\n        else {\n            payload.value = inst.implement(payload.value);\n        }\n        return payload;\n    }")
                            _stmt_stack[-1].append(value_180)
                            value_181 = _Cell(False)
                            _stmt_stack[-1].append(value_181)
                            value_182 = _Cell(True)
                            _stmt_stack[-1].append(value_182)
                            value_183 = local_t2p_l7302_0e9ff3769c_3.get()
                            _stmt_stack[-1].append(value_183)
                            value_184 = _Cell(value_183)
                            _stmt_stack[-1].append(value_184)
                            def value_185(capture0):
                                def invoke(argument1, argument2, argument3, argument4):
                                    return unit_af5bb352bec5.fn____npm_cache_packages_e149b34141797f1bdf_6f52a560c4(state, capture0, _Cell(argument1), _Cell(argument2), _Cell(argument3), _Cell(argument4))
                                def clone():
                                    value_186 = capture0.get()
                                    value_187 = _storage._copy_e18b50ad06c684(value_186, True)
                                    value_188 = _Cell(value_187)
                                    return value_185(value_188)
                                return _Function(unit_af5bb352bec5.fn____npm_cache_packages_e149b34141797f1bdf_6f52a560c4, invoke, clone, state._function_code(unit_af5bb352bec5.fn____npm_cache_packages_e149b34141797f1bdf_6f52a560c4), (state, capture0,))
                            value_189 = _roots.keep(value_185(value_184))
                            value_190 = _Cell(value_189)
                            _stmt_stack[-1].append(value_190)
                            value_191 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSourceCallable_69742____9385e20999(state, value_178, value_179, value_180, value_181, value_182, value_190)
                            _stmt_stack[-1].append(value_191)
                            local_t2p_l7324_7b59239125_191 = value_191
                            _roots.scopes[-1].append(local_t2p_l7324_7b59239125_191)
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
                            value_193 = local_t2p_l7322_2902c7e7d9_173
                            value_194 = _Cell(value_193)
                            _stmt_stack[-1].append(value_194)
                            value_195 = local_t2p_l7323_e1fda51d66_176
                            value_196 = _Cell(value_195)
                            _stmt_stack[-1].append(value_196)
                            value_197 = local_t2p_l7324_7b59239125_191
                            value_198 = _Cell(value_197)
                            _stmt_stack[-1].append(value_198)
                            value_199 = _Cell(True)
                            _stmt_stack[-1].append(value_199)
                            value_200 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsSetKeyMode_350822____ffe83925bb(state, value_194, value_196, value_198, value_199)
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
                        value_201 = local_t2p_l7324_7b59239125_191
                        value_202 = value_201
                    value_203 = _roots.keep(value_202)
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
                        value_204 = local_t2p_l7302_0e9ff3769c_3.get()
                        local_t2p_l7325_b72902eae5_204 = value_204
                        _roots.scopes[-1].append(local_t2p_l7325_b72902eae5_204)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    try:
                        value_206 = "input"
                        value_207 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_206,))
                        local_t2p_l7326_193e2177ee_207 = value_207
                        _roots.scopes[-1].append(local_t2p_l7326_193e2177ee_207)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_209 = _Cell("")
                            _stmt_stack[-1].append(value_209)
                            value_210 = _Cell(0.0)
                            _stmt_stack[-1].append(value_210)
                            value_211 = _Cell("(...args) => {\n        const F = inst.constructor;\n        if (Array.isArray(args[0])) {\n            return new F({\n                type: \"function\",\n                input: new $ZodTuple({\n                    type: \"tuple\",\n                    items: args[0],\n                    rest: args[1],\n                }),\n                output: inst._def.output,\n            });\n        }\n        return new F({\n            type: \"function\",\n            input: args[0],\n            output: inst._def.output,\n        });\n    }")
                            _stmt_stack[-1].append(value_211)
                            value_212 = _Cell(False)
                            _stmt_stack[-1].append(value_212)
                            value_213 = _Cell(True)
                            _stmt_stack[-1].append(value_213)
                            value_214 = local_t2p_l7302_0e9ff3769c_3.get()
                            _stmt_stack[-1].append(value_214)
                            value_215 = _Cell(value_214)
                            _stmt_stack[-1].append(value_215)
                            def value_216(capture0):
                                def invoke(argument1, argument2, argument3, argument4):
                                    return unit_fb61c2c6814e.fn____npm_cache_packages_e149b34141797f1bdf_1e5a0f54b5(state, capture0, _Cell(argument1), _Cell(argument2), _Cell(argument3), _Cell(argument4))
                                def clone():
                                    value_217 = capture0.get()
                                    value_218 = _storage._copy_e18b50ad06c684(value_217, True)
                                    value_219 = _Cell(value_218)
                                    return value_216(value_219)
                                return _Function(unit_fb61c2c6814e.fn____npm_cache_packages_e149b34141797f1bdf_1e5a0f54b5, invoke, clone, state._function_code(unit_fb61c2c6814e.fn____npm_cache_packages_e149b34141797f1bdf_1e5a0f54b5), (state, capture0,))
                            value_220 = _roots.keep(value_216(value_215))
                            value_221 = _Cell(value_220)
                            _stmt_stack[-1].append(value_221)
                            value_222 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSourceCallable_69742____9385e20999(state, value_209, value_210, value_211, value_212, value_213, value_221)
                            _stmt_stack[-1].append(value_222)
                            local_t2p_l7327_f32d59b4aa_222 = value_222
                            _roots.scopes[-1].append(local_t2p_l7327_f32d59b4aa_222)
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
                            value_224 = local_t2p_l7325_b72902eae5_204
                            value_225 = _Cell(value_224)
                            _stmt_stack[-1].append(value_225)
                            value_226 = local_t2p_l7326_193e2177ee_207
                            value_227 = _Cell(value_226)
                            _stmt_stack[-1].append(value_227)
                            value_228 = local_t2p_l7327_f32d59b4aa_222
                            value_229 = _Cell(value_228)
                            _stmt_stack[-1].append(value_229)
                            value_230 = _Cell(True)
                            _stmt_stack[-1].append(value_230)
                            value_231 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsSetKeyMode_350822____ffe83925bb(state, value_225, value_227, value_229, value_230)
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
                        value_232 = local_t2p_l7327_f32d59b4aa_222
                        value_233 = value_232
                    value_234 = _roots.keep(value_233)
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
                        value_235 = local_t2p_l7302_0e9ff3769c_3.get()
                        local_t2p_l7328_29e5eebdc1_235 = value_235
                        _roots.scopes[-1].append(local_t2p_l7328_29e5eebdc1_235)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    try:
                        value_237 = "output"
                        value_238 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_237,))
                        local_t2p_l7329_96ccbf86b0_238 = value_238
                        _roots.scopes[-1].append(local_t2p_l7329_96ccbf86b0_238)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_240 = _Cell("")
                            _stmt_stack[-1].append(value_240)
                            value_241 = _Cell(1.0)
                            _stmt_stack[-1].append(value_241)
                            value_242 = _Cell("(output) => {\n        const F = inst.constructor;\n        return new F({\n            type: \"function\",\n            input: inst._def.input,\n            output,\n        });\n    }")
                            _stmt_stack[-1].append(value_242)
                            value_243 = _Cell(False)
                            _stmt_stack[-1].append(value_243)
                            value_244 = _Cell(True)
                            _stmt_stack[-1].append(value_244)
                            value_245 = local_t2p_l7302_0e9ff3769c_3.get()
                            _stmt_stack[-1].append(value_245)
                            value_246 = _Cell(value_245)
                            _stmt_stack[-1].append(value_246)
                            def value_247(capture0):
                                def invoke(argument1, argument2, argument3, argument4):
                                    return fn____npm_cache_packages_e149b34141797f1bdf_876468dd18(state, capture0, _Cell(argument1), _Cell(argument2), _Cell(argument3), _Cell(argument4))
                                def clone():
                                    value_248 = capture0.get()
                                    value_249 = _storage._copy_e18b50ad06c684(value_248, True)
                                    value_250 = _Cell(value_249)
                                    return value_247(value_250)
                                return _Function(fn____npm_cache_packages_e149b34141797f1bdf_876468dd18, invoke, clone, state._function_code(fn____npm_cache_packages_e149b34141797f1bdf_876468dd18), (state, capture0,))
                            value_251 = _roots.keep(value_247(value_246))
                            value_252 = _Cell(value_251)
                            _stmt_stack[-1].append(value_252)
                            value_253 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSourceCallable_69742____9385e20999(state, value_240, value_241, value_242, value_243, value_244, value_252)
                            _stmt_stack[-1].append(value_253)
                            local_t2p_l7330_906394dd72_253 = value_253
                            _roots.scopes[-1].append(local_t2p_l7330_906394dd72_253)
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
                            value_255 = local_t2p_l7328_29e5eebdc1_235
                            value_256 = _Cell(value_255)
                            _stmt_stack[-1].append(value_256)
                            value_257 = local_t2p_l7329_96ccbf86b0_238
                            value_258 = _Cell(value_257)
                            _stmt_stack[-1].append(value_258)
                            value_259 = local_t2p_l7330_906394dd72_253
                            value_260 = _Cell(value_259)
                            _stmt_stack[-1].append(value_260)
                            value_261 = _Cell(True)
                            _stmt_stack[-1].append(value_261)
                            value_262 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsSetKeyMode_350822____ffe83925bb(state, value_256, value_258, value_260, value_261)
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
                        value_263 = local_t2p_l7330_906394dd72_253
                        value_264 = value_263
                    value_265 = _roots.keep(value_264)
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
                value_266 = local_t2p_l7302_0e9ff3769c_3.get()
                _roots.operands[0].append(value_266)
                return value_266
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                value_267 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _roots.operands[0].append(value_267)
                return value_267
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_f94392d0ef = False
def fn____npm_cache_packages_e149b34141797f1bdf_f94392d0ef(state, local_t2p_l7463_ac96170ecb_0, local_t2p_l7464_72aa16aa80_1, local_t2p_l7465_6255869751_2, local_t2p_l7466_a5ffe1ba1f_3, local_t2p_l7467_1546ada094_4):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_f94392d0ef"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_f94392d0ef, unit_15117e683c2d, unit_27fa1200fdb8, unit_3d8dc11f01f2, unit_4d89f1d7a209, unit_5f1acd6a945c, unit_6b0841f9b1e1, unit_7b3fe7ddb961, unit_a3f5c78ce292, unit_ac73ed8aef22, unit_cf4162918c00, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_ed7ded5195a6, unit_f3e69b8f1871, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_f94392d0ef:
        from pcc_npm_zod.units.v4.core.schemas_204971f2e2.functions import part_0 as unit_15117e683c2d
        from pcc_npm_zod.units.v4.core import util_ddfb7f8cc2 as unit_27fa1200fdb8
        from pcc_npm_zod.units.v4.core.schemas_204971f2e2.functions import part_5 as unit_3d8dc11f01f2
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from pcc_npm_zod.units.v4.core.schemas_204971f2e2.functions import part_1 as unit_6b0841f9b1e1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_npm_zod.units.v4.core import schemas_204971f2e2 as unit_cf4162918c00
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_npm_zod.units.v4.core.schemas_204971f2e2.functions import part_4 as unit_ed7ded5195a6
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_f94392d0ef = True
    with state._heap.frame(state, (local_t2p_l7463_ac96170ecb_0, local_t2p_l7464_72aa16aa80_1, local_t2p_l7465_6255869751_2, local_t2p_l7466_a5ffe1ba1f_3, local_t2p_l7467_1546ada094_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_6 = state.global____npm_cache_packages_e149b34141797f1bdf_89a613e8f2.get()
                        _stmt_stack[-1].append(value_6)
                        value_7 = _Cell(value_6)
                        _stmt_stack[-1].append(value_7)
                        value_8 = _Cell("$ZodType")
                        _stmt_stack[-1].append(value_8)
                        value_9 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_7, value_8)
                        _stmt_stack[-1].append(value_9)
                        local_t2p_l7468_75972f86a6_9 = value_9
                        _roots.scopes[-1].append(local_t2p_l7468_75972f86a6_9)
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
                        value_11 = local_t2p_l7468_75972f86a6_9
                        value_12 = _Cell(value_11)
                        _stmt_stack[-1].append(value_12)
                        value_13 = "init"
                        value_14 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_13,))
                        _stmt_stack[-1].append(value_14)
                        value_15 = _Cell(value_14)
                        _stmt_stack[-1].append(value_15)
                        value_16 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_12, value_15)
                        _stmt_stack[-1].append(value_16)
                        local_t2p_l7469_e7314b75ab_16 = value_16
                        _roots.scopes[-1].append(local_t2p_l7469_e7314b75ab_16)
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
                        value_18 = local_t2p_l7468_75972f86a6_9
                        value_19 = _Cell(value_18)
                        _stmt_stack[-1].append(value_19)
                        value_20 = local_t2p_l7469_e7314b75ab_16
                        value_21 = _Cell(value_20)
                        _stmt_stack[-1].append(value_21)
                        value_22 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_19, value_21)
                        _stmt_stack[-1].append(value_22)
                        local_t2p_l7470_ed0b1d2409_22 = value_22
                        _roots.scopes[-1].append(local_t2p_l7470_ed0b1d2409_22)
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
                    value_24 = local_t2p_l7470_ed0b1d2409_22
                    value_25 = _Cell(value_24)
                    _stmt_stack[-1].append(value_25)
                    value_26 = local_t2p_l7468_75972f86a6_9
                    value_27 = _Cell(value_26)
                    _stmt_stack[-1].append(value_27)
                    value_28 = local_t2p_l7469_e7314b75ab_16
                    value_29 = _Cell(value_28)
                    _stmt_stack[-1].append(value_29)
                    with _roots.heap.scope_context:
                        try:
                            value_30 = local_t2p_l7466_a5ffe1ba1f_3.get()
                            value_31 = _Cell(value_30)
                            value_32 = local_t2p_l7467_1546ada094_4.get()
                            value_33 = _Cell(value_32)
                            value_34 = _Vector([value_31, value_33], 2)
                            local_t2p_l7471_824f4533f9_34 = _roots.bind(_Cell(value_34))
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_36 = _roots.keep(local_t2p_l7471_824f4533f9_34)
                        value_37 = value_36
                    value_38 = _Cell(value_37)
                    _stmt_stack[-1].append(value_38)
                    value_39 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_25, value_27, value_29, value_38)
                    _stmt_stack[-1].append(value_39)
                    value_40 = value_39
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
                        value_41 = state.global____npm_cache_packages_e149b34141797f1bdf_c2a4b062bd.get()
                        _stmt_stack[-1].append(value_41)
                        value_42 = _Cell(value_41)
                        _stmt_stack[-1].append(value_42)
                        value_43 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleGetName_7e1a8f3bbb(state, value_42)
                        _stmt_stack[-1].append(value_43)
                        local_t2p_l7472_8f9b81dd03_43 = value_43
                        _roots.scopes[-1].append(local_t2p_l7472_8f9b81dd03_43)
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
                        value_45 = local_t2p_l7472_8f9b81dd03_43
                        value_46 = _Cell(value_45)
                        _stmt_stack[-1].append(value_46)
                        value_47 = "defineLazy"
                        value_48 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_47,))
                        _stmt_stack[-1].append(value_48)
                        value_49 = _Cell(value_48)
                        _stmt_stack[-1].append(value_49)
                        value_50 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_46, value_49)
                        _stmt_stack[-1].append(value_50)
                        local_t2p_l7473_471c6e580f_50 = value_50
                        _roots.scopes[-1].append(local_t2p_l7473_471c6e580f_50)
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
                        value_52 = local_t2p_l7472_8f9b81dd03_43
                        value_53 = _Cell(value_52)
                        _stmt_stack[-1].append(value_53)
                        value_54 = local_t2p_l7473_471c6e580f_50
                        value_55 = _Cell(value_54)
                        _stmt_stack[-1].append(value_55)
                        value_56 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_53, value_55)
                        _stmt_stack[-1].append(value_56)
                        local_t2p_l7474_111806bafb_56 = value_56
                        _roots.scopes[-1].append(local_t2p_l7474_111806bafb_56)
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
                    value_58 = local_t2p_l7474_111806bafb_56
                    value_59 = _Cell(value_58)
                    _stmt_stack[-1].append(value_59)
                    value_60 = local_t2p_l7472_8f9b81dd03_43
                    value_61 = _Cell(value_60)
                    _stmt_stack[-1].append(value_61)
                    value_62 = local_t2p_l7473_471c6e580f_50
                    value_63 = _Cell(value_62)
                    _stmt_stack[-1].append(value_63)
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_64 = local_t2p_l7466_a5ffe1ba1f_3.get()
                            _stmt_stack[-1].append(value_64)
                            value_65 = _Cell(value_64)
                            _stmt_stack[-1].append(value_65)
                            value_66 = _Cell("_zod")
                            _stmt_stack[-1].append(value_66)
                            value_67 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_65, value_66)
                            _stmt_stack[-1].append(value_67)
                            value_68 = _Cell(value_67)
                            _stmt_stack[-1].append(value_68)
                            value_69 = "innerType"
                            value_70 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_69,))
                            _stmt_stack[-1].append(value_70)
                            value_71 = _Cell(value_70)
                            _stmt_stack[-1].append(value_71)
                            value_72 = _Cell("")
                            _stmt_stack[-1].append(value_72)
                            value_73 = _Cell(0.0)
                            _stmt_stack[-1].append(value_73)
                            value_74 = _Cell("() => {\n        const d = def;\n        if (!d._cachedInner)\n            d._cachedInner = def.getter();\n        return d._cachedInner;\n    }")
                            _stmt_stack[-1].append(value_74)
                            value_75 = _Cell(False)
                            _stmt_stack[-1].append(value_75)
                            value_76 = _Cell(True)
                            _stmt_stack[-1].append(value_76)
                            value_77 = local_t2p_l7467_1546ada094_4.get()
                            _stmt_stack[-1].append(value_77)
                            value_78 = _Cell(value_77)
                            _stmt_stack[-1].append(value_78)
                            def value_79(capture0):
                                def invoke(argument1, argument2, argument3, argument4):
                                    return unit_6b0841f9b1e1.fn____npm_cache_packages_e149b34141797f1bdf_40fb02a01d(state, capture0, _Cell(argument1), _Cell(argument2), _Cell(argument3), _Cell(argument4))
                                def clone():
                                    value_80 = capture0.get()
                                    value_81 = _storage._copy_e18b50ad06c684(value_80, True)
                                    value_82 = _Cell(value_81)
                                    return value_79(value_82)
                                return _Function(unit_6b0841f9b1e1.fn____npm_cache_packages_e149b34141797f1bdf_40fb02a01d, invoke, clone, state._function_code(unit_6b0841f9b1e1.fn____npm_cache_packages_e149b34141797f1bdf_40fb02a01d), (state, capture0,))
                            value_83 = _roots.keep(value_79(value_78))
                            value_84 = _Cell(value_83)
                            _stmt_stack[-1].append(value_84)
                            value_85 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSourceCallable_69742____9385e20999(state, value_72, value_73, value_74, value_75, value_76, value_84)
                            _stmt_stack[-1].append(value_85)
                            value_86 = _Cell(value_85)
                            _stmt_stack[-1].append(value_86)
                            value_87 = _roots.keep(_Vector([value_68, value_71, value_86], 3))
                            local_t2p_l7475_cd7045d455_87 = _roots.bind(_Cell(value_87))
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
                        value_89 = _roots.keep(local_t2p_l7475_cd7045d455_87)
                        value_90 = value_89
                    value_91 = _Cell(value_90)
                    _stmt_stack[-1].append(value_91)
                    value_92 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_59, value_61, value_63, value_91)
                    _stmt_stack[-1].append(value_92)
                    value_93 = value_92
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
                        value_94 = state.global____npm_cache_packages_e149b34141797f1bdf_c2a4b062bd.get()
                        _stmt_stack[-1].append(value_94)
                        value_95 = _Cell(value_94)
                        _stmt_stack[-1].append(value_95)
                        value_96 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleGetName_7e1a8f3bbb(state, value_95)
                        _stmt_stack[-1].append(value_96)
                        local_t2p_l7476_9d07146617_96 = value_96
                        _roots.scopes[-1].append(local_t2p_l7476_9d07146617_96)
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
                        value_98 = local_t2p_l7476_9d07146617_96
                        value_99 = _Cell(value_98)
                        _stmt_stack[-1].append(value_99)
                        value_100 = "defineLazyInternal"
                        value_101 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_100,))
                        _stmt_stack[-1].append(value_101)
                        value_102 = _Cell(value_101)
                        _stmt_stack[-1].append(value_102)
                        value_103 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_99, value_102)
                        _stmt_stack[-1].append(value_103)
                        local_t2p_l7477_3bc80ce26a_103 = value_103
                        _roots.scopes[-1].append(local_t2p_l7477_3bc80ce26a_103)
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
                        value_105 = local_t2p_l7476_9d07146617_96
                        value_106 = _Cell(value_105)
                        _stmt_stack[-1].append(value_106)
                        value_107 = local_t2p_l7477_3bc80ce26a_103
                        value_108 = _Cell(value_107)
                        _stmt_stack[-1].append(value_108)
                        value_109 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_106, value_108)
                        _stmt_stack[-1].append(value_109)
                        local_t2p_l7478_180ef6ff50_109 = value_109
                        _roots.scopes[-1].append(local_t2p_l7478_180ef6ff50_109)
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
                    value_111 = local_t2p_l7478_180ef6ff50_109
                    value_112 = _Cell(value_111)
                    _stmt_stack[-1].append(value_112)
                    value_113 = local_t2p_l7476_9d07146617_96
                    value_114 = _Cell(value_113)
                    _stmt_stack[-1].append(value_114)
                    value_115 = local_t2p_l7477_3bc80ce26a_103
                    value_116 = _Cell(value_115)
                    _stmt_stack[-1].append(value_116)
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_117 = local_t2p_l7466_a5ffe1ba1f_3.get()
                            _stmt_stack[-1].append(value_117)
                            value_118 = _Cell(value_117)
                            _stmt_stack[-1].append(value_118)
                            value_119 = "pattern"
                            value_120 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_119,))
                            _stmt_stack[-1].append(value_120)
                            value_121 = _Cell(value_120)
                            _stmt_stack[-1].append(value_121)
                            value_122 = _Cell("")
                            _stmt_stack[-1].append(value_122)
                            value_123 = _Cell(1.0)
                            _stmt_stack[-1].append(value_123)
                            value_124 = _Cell("(zod) => zod.innerType?._zod?.pattern")
                            _stmt_stack[-1].append(value_124)
                            value_125 = _Cell(False)
                            _stmt_stack[-1].append(value_125)
                            value_126 = _Cell(True)
                            _stmt_stack[-1].append(value_126)
                            def value_127():
                                def invoke(argument0, argument1, argument2, argument3):
                                    return unit_3d8dc11f01f2.fn____npm_cache_packages_e149b34141797f1bdf_812d07fb54(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                                def clone():
                                    return value_127()
                                return _Function(unit_3d8dc11f01f2.fn____npm_cache_packages_e149b34141797f1bdf_812d07fb54, invoke, clone, state._function_code(unit_3d8dc11f01f2.fn____npm_cache_packages_e149b34141797f1bdf_812d07fb54), (state, ))
                            value_128 = _roots.keep(value_127())
                            value_129 = _Cell(value_128)
                            _stmt_stack[-1].append(value_129)
                            value_130 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSourceCallable_69742____9385e20999(state, value_122, value_123, value_124, value_125, value_126, value_129)
                            _stmt_stack[-1].append(value_130)
                            value_131 = _Cell(value_130)
                            _stmt_stack[-1].append(value_131)
                            value_132 = _roots.keep(_Vector([value_118, value_121, value_131], 3))
                            local_t2p_l7479_6564d24fbe_132 = _roots.bind(_Cell(value_132))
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
                        value_134 = _roots.keep(local_t2p_l7479_6564d24fbe_132)
                        value_135 = value_134
                    value_136 = _Cell(value_135)
                    _stmt_stack[-1].append(value_136)
                    value_137 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_112, value_114, value_116, value_136)
                    _stmt_stack[-1].append(value_137)
                    value_138 = value_137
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
                        value_139 = state.global____npm_cache_packages_e149b34141797f1bdf_c2a4b062bd.get()
                        _stmt_stack[-1].append(value_139)
                        value_140 = _Cell(value_139)
                        _stmt_stack[-1].append(value_140)
                        value_141 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleGetName_7e1a8f3bbb(state, value_140)
                        _stmt_stack[-1].append(value_141)
                        local_t2p_l7480_e4d1d38e92_141 = value_141
                        _roots.scopes[-1].append(local_t2p_l7480_e4d1d38e92_141)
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
                        value_143 = local_t2p_l7480_e4d1d38e92_141
                        value_144 = _Cell(value_143)
                        _stmt_stack[-1].append(value_144)
                        value_145 = "defineLazyInternal"
                        value_146 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_145,))
                        _stmt_stack[-1].append(value_146)
                        value_147 = _Cell(value_146)
                        _stmt_stack[-1].append(value_147)
                        value_148 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_144, value_147)
                        _stmt_stack[-1].append(value_148)
                        local_t2p_l7481_2a955ec5ae_148 = value_148
                        _roots.scopes[-1].append(local_t2p_l7481_2a955ec5ae_148)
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
                        value_150 = local_t2p_l7480_e4d1d38e92_141
                        value_151 = _Cell(value_150)
                        _stmt_stack[-1].append(value_151)
                        value_152 = local_t2p_l7481_2a955ec5ae_148
                        value_153 = _Cell(value_152)
                        _stmt_stack[-1].append(value_153)
                        value_154 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_151, value_153)
                        _stmt_stack[-1].append(value_154)
                        local_t2p_l7482_7acc9980c1_154 = value_154
                        _roots.scopes[-1].append(local_t2p_l7482_7acc9980c1_154)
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
                    value_156 = local_t2p_l7482_7acc9980c1_154
                    value_157 = _Cell(value_156)
                    _stmt_stack[-1].append(value_157)
                    value_158 = local_t2p_l7480_e4d1d38e92_141
                    value_159 = _Cell(value_158)
                    _stmt_stack[-1].append(value_159)
                    value_160 = local_t2p_l7481_2a955ec5ae_148
                    value_161 = _Cell(value_160)
                    _stmt_stack[-1].append(value_161)
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_162 = local_t2p_l7466_a5ffe1ba1f_3.get()
                            _stmt_stack[-1].append(value_162)
                            value_163 = _Cell(value_162)
                            _stmt_stack[-1].append(value_163)
                            value_164 = "propValues"
                            value_165 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_164,))
                            _stmt_stack[-1].append(value_165)
                            value_166 = _Cell(value_165)
                            _stmt_stack[-1].append(value_166)
                            value_167 = _Cell("")
                            _stmt_stack[-1].append(value_167)
                            value_168 = _Cell(1.0)
                            _stmt_stack[-1].append(value_168)
                            value_169 = _Cell("(zod) => zod.innerType?._zod?.propValues")
                            _stmt_stack[-1].append(value_169)
                            value_170 = _Cell(False)
                            _stmt_stack[-1].append(value_170)
                            value_171 = _Cell(True)
                            _stmt_stack[-1].append(value_171)
                            def value_172():
                                def invoke(argument0, argument1, argument2, argument3):
                                    return unit_15117e683c2d.fn____npm_cache_packages_e149b34141797f1bdf_8745a1ded7(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                                def clone():
                                    return value_172()
                                return _Function(unit_15117e683c2d.fn____npm_cache_packages_e149b34141797f1bdf_8745a1ded7, invoke, clone, state._function_code(unit_15117e683c2d.fn____npm_cache_packages_e149b34141797f1bdf_8745a1ded7), (state, ))
                            value_173 = _roots.keep(value_172())
                            value_174 = _Cell(value_173)
                            _stmt_stack[-1].append(value_174)
                            value_175 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSourceCallable_69742____9385e20999(state, value_167, value_168, value_169, value_170, value_171, value_174)
                            _stmt_stack[-1].append(value_175)
                            value_176 = _Cell(value_175)
                            _stmt_stack[-1].append(value_176)
                            value_177 = _roots.keep(_Vector([value_163, value_166, value_176], 3))
                            local_t2p_l7483_f76a4353f2_177 = _roots.bind(_Cell(value_177))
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
                        value_179 = _roots.keep(local_t2p_l7483_f76a4353f2_177)
                        value_180 = value_179
                    value_181 = _Cell(value_180)
                    _stmt_stack[-1].append(value_181)
                    value_182 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_157, value_159, value_161, value_181)
                    _stmt_stack[-1].append(value_182)
                    value_183 = value_182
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
                        value_184 = state.global____npm_cache_packages_e149b34141797f1bdf_c2a4b062bd.get()
                        _stmt_stack[-1].append(value_184)
                        value_185 = _Cell(value_184)
                        _stmt_stack[-1].append(value_185)
                        value_186 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleGetName_7e1a8f3bbb(state, value_185)
                        _stmt_stack[-1].append(value_186)
                        local_t2p_l7484_6262309dc8_186 = value_186
                        _roots.scopes[-1].append(local_t2p_l7484_6262309dc8_186)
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
                        value_188 = local_t2p_l7484_6262309dc8_186
                        value_189 = _Cell(value_188)
                        _stmt_stack[-1].append(value_189)
                        value_190 = "defineLazyInternal"
                        value_191 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_190,))
                        _stmt_stack[-1].append(value_191)
                        value_192 = _Cell(value_191)
                        _stmt_stack[-1].append(value_192)
                        value_193 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_189, value_192)
                        _stmt_stack[-1].append(value_193)
                        local_t2p_l7485_1d524380dc_193 = value_193
                        _roots.scopes[-1].append(local_t2p_l7485_1d524380dc_193)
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
                        value_195 = local_t2p_l7484_6262309dc8_186
                        value_196 = _Cell(value_195)
                        _stmt_stack[-1].append(value_196)
                        value_197 = local_t2p_l7485_1d524380dc_193
                        value_198 = _Cell(value_197)
                        _stmt_stack[-1].append(value_198)
                        value_199 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_196, value_198)
                        _stmt_stack[-1].append(value_199)
                        local_t2p_l7486_7cacc96e7c_199 = value_199
                        _roots.scopes[-1].append(local_t2p_l7486_7cacc96e7c_199)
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
                    value_201 = local_t2p_l7486_7cacc96e7c_199
                    value_202 = _Cell(value_201)
                    _stmt_stack[-1].append(value_202)
                    value_203 = local_t2p_l7484_6262309dc8_186
                    value_204 = _Cell(value_203)
                    _stmt_stack[-1].append(value_204)
                    value_205 = local_t2p_l7485_1d524380dc_193
                    value_206 = _Cell(value_205)
                    _stmt_stack[-1].append(value_206)
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_207 = local_t2p_l7466_a5ffe1ba1f_3.get()
                            _stmt_stack[-1].append(value_207)
                            value_208 = _Cell(value_207)
                            _stmt_stack[-1].append(value_208)
                            value_209 = "optin"
                            value_210 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_209,))
                            _stmt_stack[-1].append(value_210)
                            value_211 = _Cell(value_210)
                            _stmt_stack[-1].append(value_211)
                            value_212 = _Cell("")
                            _stmt_stack[-1].append(value_212)
                            value_213 = _Cell(1.0)
                            _stmt_stack[-1].append(value_213)
                            value_214 = _Cell("(zod) => zod.innerType?._zod?.optin ?? undefined")
                            _stmt_stack[-1].append(value_214)
                            value_215 = _Cell(False)
                            _stmt_stack[-1].append(value_215)
                            value_216 = _Cell(True)
                            _stmt_stack[-1].append(value_216)
                            def value_217():
                                def invoke(argument0, argument1, argument2, argument3):
                                    return unit_3d8dc11f01f2.fn____npm_cache_packages_e149b34141797f1bdf_a3637356d1(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                                def clone():
                                    return value_217()
                                return _Function(unit_3d8dc11f01f2.fn____npm_cache_packages_e149b34141797f1bdf_a3637356d1, invoke, clone, state._function_code(unit_3d8dc11f01f2.fn____npm_cache_packages_e149b34141797f1bdf_a3637356d1), (state, ))
                            value_218 = _roots.keep(value_217())
                            value_219 = _Cell(value_218)
                            _stmt_stack[-1].append(value_219)
                            value_220 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSourceCallable_69742____9385e20999(state, value_212, value_213, value_214, value_215, value_216, value_219)
                            _stmt_stack[-1].append(value_220)
                            value_221 = _Cell(value_220)
                            _stmt_stack[-1].append(value_221)
                            value_222 = _roots.keep(_Vector([value_208, value_211, value_221], 3))
                            local_t2p_l7487_08335759fa_222 = _roots.bind(_Cell(value_222))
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
                        value_224 = _roots.keep(local_t2p_l7487_08335759fa_222)
                        value_225 = value_224
                    value_226 = _Cell(value_225)
                    _stmt_stack[-1].append(value_226)
                    value_227 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_202, value_204, value_206, value_226)
                    _stmt_stack[-1].append(value_227)
                    value_228 = value_227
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
                        value_229 = state.global____npm_cache_packages_e149b34141797f1bdf_c2a4b062bd.get()
                        _stmt_stack[-1].append(value_229)
                        value_230 = _Cell(value_229)
                        _stmt_stack[-1].append(value_230)
                        value_231 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleGetName_7e1a8f3bbb(state, value_230)
                        _stmt_stack[-1].append(value_231)
                        local_t2p_l7488_e9b42ede44_231 = value_231
                        _roots.scopes[-1].append(local_t2p_l7488_e9b42ede44_231)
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
                        value_233 = local_t2p_l7488_e9b42ede44_231
                        value_234 = _Cell(value_233)
                        _stmt_stack[-1].append(value_234)
                        value_235 = "defineLazyInternal"
                        value_236 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_235,))
                        _stmt_stack[-1].append(value_236)
                        value_237 = _Cell(value_236)
                        _stmt_stack[-1].append(value_237)
                        value_238 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_234, value_237)
                        _stmt_stack[-1].append(value_238)
                        local_t2p_l7489_204b7a9b5d_238 = value_238
                        _roots.scopes[-1].append(local_t2p_l7489_204b7a9b5d_238)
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
                        value_240 = local_t2p_l7488_e9b42ede44_231
                        value_241 = _Cell(value_240)
                        _stmt_stack[-1].append(value_241)
                        value_242 = local_t2p_l7489_204b7a9b5d_238
                        value_243 = _Cell(value_242)
                        _stmt_stack[-1].append(value_243)
                        value_244 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_241, value_243)
                        _stmt_stack[-1].append(value_244)
                        local_t2p_l7490_98939331e7_244 = value_244
                        _roots.scopes[-1].append(local_t2p_l7490_98939331e7_244)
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
                    value_246 = local_t2p_l7490_98939331e7_244
                    value_247 = _Cell(value_246)
                    _stmt_stack[-1].append(value_247)
                    value_248 = local_t2p_l7488_e9b42ede44_231
                    value_249 = _Cell(value_248)
                    _stmt_stack[-1].append(value_249)
                    value_250 = local_t2p_l7489_204b7a9b5d_238
                    value_251 = _Cell(value_250)
                    _stmt_stack[-1].append(value_251)
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_252 = local_t2p_l7466_a5ffe1ba1f_3.get()
                            _stmt_stack[-1].append(value_252)
                            value_253 = _Cell(value_252)
                            _stmt_stack[-1].append(value_253)
                            value_254 = "optout"
                            value_255 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_254,))
                            _stmt_stack[-1].append(value_255)
                            value_256 = _Cell(value_255)
                            _stmt_stack[-1].append(value_256)
                            value_257 = _Cell("")
                            _stmt_stack[-1].append(value_257)
                            value_258 = _Cell(1.0)
                            _stmt_stack[-1].append(value_258)
                            value_259 = _Cell("(zod) => zod.innerType?._zod?.optout ?? undefined")
                            _stmt_stack[-1].append(value_259)
                            value_260 = _Cell(False)
                            _stmt_stack[-1].append(value_260)
                            value_261 = _Cell(True)
                            _stmt_stack[-1].append(value_261)
                            def value_262():
                                def invoke(argument0, argument1, argument2, argument3):
                                    return unit_6b0841f9b1e1.fn____npm_cache_packages_e149b34141797f1bdf_05ed6dca91(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                                def clone():
                                    return value_262()
                                return _Function(unit_6b0841f9b1e1.fn____npm_cache_packages_e149b34141797f1bdf_05ed6dca91, invoke, clone, state._function_code(unit_6b0841f9b1e1.fn____npm_cache_packages_e149b34141797f1bdf_05ed6dca91), (state, ))
                            value_263 = _roots.keep(value_262())
                            value_264 = _Cell(value_263)
                            _stmt_stack[-1].append(value_264)
                            value_265 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSourceCallable_69742____9385e20999(state, value_257, value_258, value_259, value_260, value_261, value_264)
                            _stmt_stack[-1].append(value_265)
                            value_266 = _Cell(value_265)
                            _stmt_stack[-1].append(value_266)
                            value_267 = _roots.keep(_Vector([value_253, value_256, value_266], 3))
                            local_t2p_l7491_aef85b8347_267 = _roots.bind(_Cell(value_267))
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
                        value_269 = _roots.keep(local_t2p_l7491_aef85b8347_267)
                        value_270 = value_269
                    value_271 = _Cell(value_270)
                    _stmt_stack[-1].append(value_271)
                    value_272 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_247, value_249, value_251, value_271)
                    _stmt_stack[-1].append(value_272)
                    value_273 = value_272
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
                        value_274 = local_t2p_l7466_a5ffe1ba1f_3.get()
                        _stmt_stack[-1].append(value_274)
                        value_275 = _Cell(value_274)
                        _stmt_stack[-1].append(value_275)
                        value_276 = _Cell("_zod")
                        _stmt_stack[-1].append(value_276)
                        value_277 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_275, value_276)
                        _stmt_stack[-1].append(value_277)
                        local_t2p_l7492_fd076d68ba_277 = value_277
                        _roots.scopes[-1].append(local_t2p_l7492_fd076d68ba_277)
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
                        value_279 = "parse"
                        value_280 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_279,))
                        local_t2p_l7493_180d1b6a12_280 = value_280
                        _roots.scopes[-1].append(local_t2p_l7493_180d1b6a12_280)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_282 = _Cell("")
                            _stmt_stack[-1].append(value_282)
                            value_283 = _Cell(2.0)
                            _stmt_stack[-1].append(value_283)
                            value_284 = _Cell("(payload, ctx) => {\n        const inner = inst._zod.innerType;\n        return inner._zod.run(payload, ctx);\n    }")
                            _stmt_stack[-1].append(value_284)
                            value_285 = _Cell(False)
                            _stmt_stack[-1].append(value_285)
                            value_286 = _Cell(True)
                            _stmt_stack[-1].append(value_286)
                            value_287 = local_t2p_l7466_a5ffe1ba1f_3.get()
                            _stmt_stack[-1].append(value_287)
                            value_288 = _Cell(value_287)
                            _stmt_stack[-1].append(value_288)
                            def value_289(capture0):
                                def invoke(argument1, argument2, argument3, argument4):
                                    return unit_ed7ded5195a6.fn____npm_cache_packages_e149b34141797f1bdf_a52a2e1cc6(state, capture0, _Cell(argument1), _Cell(argument2), _Cell(argument3), _Cell(argument4))
                                def clone():
                                    value_290 = capture0.get()
                                    value_291 = _storage._copy_e18b50ad06c684(value_290, True)
                                    value_292 = _Cell(value_291)
                                    return value_289(value_292)
                                return _Function(unit_ed7ded5195a6.fn____npm_cache_packages_e149b34141797f1bdf_a52a2e1cc6, invoke, clone, state._function_code(unit_ed7ded5195a6.fn____npm_cache_packages_e149b34141797f1bdf_a52a2e1cc6), (state, capture0,))
                            value_293 = _roots.keep(value_289(value_288))
                            value_294 = _Cell(value_293)
                            _stmt_stack[-1].append(value_294)
                            value_295 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSourceCallable_69742____9385e20999(state, value_282, value_283, value_284, value_285, value_286, value_294)
                            _stmt_stack[-1].append(value_295)
                            local_t2p_l7494_f48ad28920_295 = value_295
                            _roots.scopes[-1].append(local_t2p_l7494_f48ad28920_295)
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
                            value_297 = local_t2p_l7492_fd076d68ba_277
                            value_298 = _Cell(value_297)
                            _stmt_stack[-1].append(value_298)
                            value_299 = local_t2p_l7493_180d1b6a12_280
                            value_300 = _Cell(value_299)
                            _stmt_stack[-1].append(value_300)
                            value_301 = local_t2p_l7494_f48ad28920_295
                            value_302 = _Cell(value_301)
                            _stmt_stack[-1].append(value_302)
                            value_303 = _Cell(True)
                            _stmt_stack[-1].append(value_303)
                            value_304 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsSetKeyMode_350822____ffe83925bb(state, value_298, value_300, value_302, value_303)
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
                        value_305 = local_t2p_l7494_f48ad28920_295
                        value_306 = value_305
                    value_307 = _roots.keep(value_306)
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
                value_308 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_56d19cd0de = False
def fn____npm_cache_packages_e149b34141797f1bdf_56d19cd0de(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_56d19cd0de"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_56d19cd0de, unit_cf4162918c00
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_56d19cd0de:
        from pcc_npm_zod.units.v4.core import schemas_204971f2e2 as unit_cf4162918c00
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_56d19cd0de = True
    with state._heap.lock:
        _leaf_result = None
        try:
            value_1 = state.global____npm_cache_packages_e149b34141797f1bdf_89fed1e493.get()
            _leaf_result = value_1
            return _leaf_result
        finally:
            state._heap.poll((state, _leaf_result))

_linked_fn____npm_cache_packages_e149b34141797f1bdf_780c6f512d = False
def fn____npm_cache_packages_e149b34141797f1bdf_780c6f512d(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_780c6f512d"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_780c6f512d, unit_cf4162918c00
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_780c6f512d:
        from pcc_npm_zod.units.v4.core import schemas_204971f2e2 as unit_cf4162918c00
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_780c6f512d = True
    with state._heap.lock:
        _leaf_result = None
        try:
            value_1 = state.global____npm_cache_packages_e149b34141797f1bdf_f5083c1488.get()
            _leaf_result = value_1
            return _leaf_result
        finally:
            state._heap.poll((state, _leaf_result))

_linked_fn____npm_cache_packages_e149b34141797f1bdf_d2130c57d3 = False
def fn____npm_cache_packages_e149b34141797f1bdf_d2130c57d3(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_d2130c57d3"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_d2130c57d3, unit_6b0841f9b1e1, unit_8bbb157562b1
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_d2130c57d3:
        from pcc_npm_zod.units.v4.core.schemas_204971f2e2.functions import part_1 as unit_6b0841f9b1e1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_d2130c57d3 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = _Cell("___npm_cache_packages_e149b34141797f1bdf7181e56e30667a353ec3e85b0e7585c78692f24071ee73c11dc3b64aa3dba401bcb276dd83e5ec7b8a5179f47df2182316020c088fd484_package_v4_core_schemas_js:15927")
                _stmt_stack[-1].append(value_1)
                value_2 = _Cell("isValidIPv6")
                _stmt_stack[-1].append(value_2)
                value_3 = _Cell(1.0)
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell("function isValidIPv6(value) {\n    if (!ipv6Alphabet.test(value))\n        return false;\n    return canParseURL(`http://[${value}]`);\n}")
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(True)
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(True)
                _stmt_stack[-1].append(value_6)
                def value_7():
                    def invoke(argument0, argument1, argument2, argument3):
                        return unit_6b0841f9b1e1.fn____npm_cache_packages_e149b34141797f1bdf_44feb3f968(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                    def clone():
                        return value_7()
                    return _Function(unit_6b0841f9b1e1.fn____npm_cache_packages_e149b34141797f1bdf_44feb3f968, invoke, clone, state._function_code(unit_6b0841f9b1e1.fn____npm_cache_packages_e149b34141797f1bdf_44feb3f968), (state, ))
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_490fd410d6 = False
def fn____npm_cache_packages_e149b34141797f1bdf_490fd410d6(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_490fd410d6"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_490fd410d6, unit_267b7e6535c3, unit_8bbb157562b1
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_490fd410d6:
        from pcc_npm_zod.units.v4.core.schemas_204971f2e2.functions import part_a as unit_267b7e6535c3
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_490fd410d6 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = _Cell("___npm_cache_packages_e149b34141797f1bdf7181e56e30667a353ec3e85b0e7585c78692f24071ee73c11dc3b64aa3dba401bcb276dd83e5ec7b8a5179f47df2182316020c088fd484_package_v4_core_schemas_js:16931")
                _stmt_stack[-1].append(value_1)
                value_2 = _Cell("isValidCIDRv6")
                _stmt_stack[-1].append(value_2)
                value_3 = _Cell(1.0)
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell("function isValidCIDRv6(value) {\n    const parts = value.split(\"/\");\n    if (parts.length !== 2)\n        return false;\n    const [address, prefix] = parts;\n    if (!prefix)\n        return false;\n    const prefixNum = Number(prefix);\n    if (`${prefixNum}` !== prefix)\n        return false;\n    if (prefixNum < 0 || prefixNum > 128)\n        return false;\n    return isValidIPv6(address);\n}")
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(True)
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(True)
                _stmt_stack[-1].append(value_6)
                def value_7():
                    def invoke(argument0, argument1, argument2, argument3):
                        return unit_267b7e6535c3.fn____npm_cache_packages_e149b34141797f1bdf_d92750387c(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                    def clone():
                        return value_7()
                    return _Function(unit_267b7e6535c3.fn____npm_cache_packages_e149b34141797f1bdf_d92750387c, invoke, clone, state._function_code(unit_267b7e6535c3.fn____npm_cache_packages_e149b34141797f1bdf_d92750387c), (state, ))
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_a73f2ead6f = False
def fn____npm_cache_packages_e149b34141797f1bdf_a73f2ead6f(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_a73f2ead6f"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_a73f2ead6f, unit_2128f912f635, unit_8bbb157562b1
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_a73f2ead6f:
        from pcc_npm_zod.units.v4.core.schemas_204971f2e2.functions import part_c as unit_2128f912f635
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_a73f2ead6f = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = _Cell("___npm_cache_packages_e149b34141797f1bdf7181e56e30667a353ec3e85b0e7585c78692f24071ee73c11dc3b64aa3dba401bcb276dd83e5ec7b8a5179f47df2182316020c088fd484_package_v4_core_schemas_js:20746")
                _stmt_stack[-1].append(value_1)
                value_2 = _Cell("isValidCreditCard")
                _stmt_stack[-1].append(value_2)
                value_3 = _Cell(1.0)
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell("function isValidCreditCard(input) {\n    if (!regexes.creditCard.test(input))\n        return false;\n    return isLuhnAlgo(input.replace(CC_SANITIZE, \"\"));\n}")
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(True)
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(True)
                _stmt_stack[-1].append(value_6)
                def value_7():
                    def invoke(argument0, argument1, argument2, argument3):
                        return unit_2128f912f635.fn____npm_cache_packages_e149b34141797f1bdf_e5981fe557(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                    def clone():
                        return value_7()
                    return _Function(unit_2128f912f635.fn____npm_cache_packages_e149b34141797f1bdf_e5981fe557, invoke, clone, state._function_code(unit_2128f912f635.fn____npm_cache_packages_e149b34141797f1bdf_e5981fe557), (state, ))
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_8ca4a67ce6 = False
def fn____npm_cache_packages_e149b34141797f1bdf_8ca4a67ce6(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_8ca4a67ce6"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_8ca4a67ce6, unit_cf4162918c00
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_8ca4a67ce6:
        from pcc_npm_zod.units.v4.core import schemas_204971f2e2 as unit_cf4162918c00
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_8ca4a67ce6 = True
    with state._heap.lock:
        _leaf_result = None
        try:
            value_1 = state.global____npm_cache_packages_e149b34141797f1bdf_1c8f480a44.get()
            _leaf_result = value_1
            return _leaf_result
        finally:
            state._heap.poll((state, _leaf_result))

_linked_fn____npm_cache_packages_e149b34141797f1bdf_233664b408 = False
def fn____npm_cache_packages_e149b34141797f1bdf_233664b408(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_233664b408"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_233664b408, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_233664b408:
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_233664b408 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = _Cell("$ZodXID")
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_14d53c69e5 = False
def fn____npm_cache_packages_e149b34141797f1bdf_14d53c69e5(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_14d53c69e5"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_14d53c69e5, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_14d53c69e5:
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_14d53c69e5 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = _Cell("$ZodBigInt")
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_f35d32118c = False
def fn____npm_cache_packages_e149b34141797f1bdf_f35d32118c(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_f35d32118c"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_f35d32118c, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_f35d32118c:
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_f35d32118c = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = _Cell("$ZodUndefined")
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_558b3f5c73 = False
def fn____npm_cache_packages_e149b34141797f1bdf_558b3f5c73(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_558b3f5c73"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_558b3f5c73, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_558b3f5c73:
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_558b3f5c73 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = _Cell("$ZodPipe")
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_566e8f0c25 = False
def fn____npm_cache_packages_e149b34141797f1bdf_566e8f0c25(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_566e8f0c25"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_566e8f0c25, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_566e8f0c25:
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_566e8f0c25 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = _Cell("$ZodCustom")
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
