# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_npm_zod._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_npm_zod import _values as _storage
_linked_fn____npm_cache_packages_e149b34141797f1bdf_3e31e3201b = False
def fn____npm_cache_packages_e149b34141797f1bdf_3e31e3201b(state, local_t2p_l234_99f8724dff_0, local_t2p_l235_26c22d455c_1, local_t2p_l236_fe30b3e5b5_2, local_t2p_l237_c486ecb3d7_3):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_3e31e3201b"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_3e31e3201b, unit_00eb3e0eb282, unit_5f1acd6a945c, unit_6b5c5ea96b87, unit_a3f5c78ce292, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f3e69b8f1871, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_3e31e3201b:
        from pcc_npm_zod.units.v4.classic import schemas_9c70400467 as unit_00eb3e0eb282
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from pcc_npm_zod.units.v4.core import index_0c60495e46 as unit_6b5c5ea96b87
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_3e31e3201b = True
    with state._heap.frame(state, (local_t2p_l234_99f8724dff_0, local_t2p_l235_26c22d455c_1, local_t2p_l236_fe30b3e5b5_2, local_t2p_l237_c486ecb3d7_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_5 = state.global____npm_cache_packages_e149b34141797f1bdf_add16e8266.get()
                        _stmt_stack[-1].append(value_5)
                        value_6 = _Cell(value_5)
                        _stmt_stack[-1].append(value_6)
                        value_7 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleGetName_7e1a8f3bbb(state, value_6)
                        _stmt_stack[-1].append(value_7)
                        local_t2p_l238_82cc8a8f4f_7 = value_7
                        _roots.scopes[-1].append(local_t2p_l238_82cc8a8f4f_7)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_9 = local_t2p_l238_82cc8a8f4f_7
                        value_10 = _Cell(value_9)
                        _stmt_stack[-1].append(value_10)
                        value_11 = "_jwt"
                        value_12 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_11,))
                        _stmt_stack[-1].append(value_12)
                        value_13 = _Cell(value_12)
                        _stmt_stack[-1].append(value_13)
                        value_14 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_10, value_13)
                        _stmt_stack[-1].append(value_14)
                        local_t2p_l239_4a1fc9c484_14 = value_14
                        _roots.scopes[-1].append(local_t2p_l239_4a1fc9c484_14)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_16 = local_t2p_l238_82cc8a8f4f_7
                        value_17 = _Cell(value_16)
                        _stmt_stack[-1].append(value_17)
                        value_18 = local_t2p_l239_4a1fc9c484_14
                        value_19 = _Cell(value_18)
                        _stmt_stack[-1].append(value_19)
                        value_20 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_17, value_19)
                        _stmt_stack[-1].append(value_20)
                        local_t2p_l240_b2de68daa3_20 = value_20
                        _roots.scopes[-1].append(local_t2p_l240_b2de68daa3_20)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_22 = local_t2p_l240_b2de68daa3_20
                    value_23 = _Cell(value_22)
                    _stmt_stack[-1].append(value_23)
                    value_24 = local_t2p_l238_82cc8a8f4f_7
                    value_25 = _Cell(value_24)
                    _stmt_stack[-1].append(value_25)
                    value_26 = local_t2p_l239_4a1fc9c484_14
                    value_27 = _Cell(value_26)
                    _stmt_stack[-1].append(value_27)
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_28 = state.global____npm_cache_packages_e149b34141797f1bdf_cb3c00e242.get()
                            _stmt_stack[-1].append(value_28)
                            value_29 = _Cell(value_28)
                            _stmt_stack[-1].append(value_29)
                            value_30 = _Cell("ZodJWT")
                            _stmt_stack[-1].append(value_30)
                            value_31 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_29, value_30)
                            _stmt_stack[-1].append(value_31)
                            value_32 = _Cell(value_31)
                            _stmt_stack[-1].append(value_32)
                            value_33 = local_t2p_l237_c486ecb3d7_3.get()
                            _stmt_stack[-1].append(value_33)
                            value_34 = _Cell(value_33)
                            _stmt_stack[-1].append(value_34)
                            value_35 = _roots.keep(_Vector([value_32, value_34], 2))
                            local_t2p_l241_ea025e53d8_35 = _roots.bind(_Cell(value_35))
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_37 = _roots.keep(local_t2p_l241_ea025e53d8_35)
                        value_38 = value_37
                    value_39 = _Cell(value_38)
                    _stmt_stack[-1].append(value_39)
                    value_40 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_23, value_25, value_27, value_39)
                    _stmt_stack[-1].append(value_40)
                    value_41 = value_40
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
            try:
                value_42 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _roots.operands[0].append(value_42)
                return value_42
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_17d2f0d29c = False
def fn____npm_cache_packages_e149b34141797f1bdf_17d2f0d29c(state, local_t2p_l350_8dda48208b_0, local_t2p_l351_b2d5fd1391_1, local_t2p_l352_a99d0414e6_2, local_t2p_l353_e7ab0aad91_3):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_17d2f0d29c"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_17d2f0d29c, unit_00eb3e0eb282, unit_5f1acd6a945c, unit_6b5c5ea96b87, unit_a3f5c78ce292, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f3e69b8f1871, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_17d2f0d29c:
        from pcc_npm_zod.units.v4.classic import schemas_9c70400467 as unit_00eb3e0eb282
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from pcc_npm_zod.units.v4.core import index_0c60495e46 as unit_6b5c5ea96b87
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_17d2f0d29c = True
    with state._heap.frame(state, (local_t2p_l350_8dda48208b_0, local_t2p_l351_b2d5fd1391_1, local_t2p_l352_a99d0414e6_2, local_t2p_l353_e7ab0aad91_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_5 = state.global____npm_cache_packages_e149b34141797f1bdf_add16e8266.get()
                        _stmt_stack[-1].append(value_5)
                        value_6 = _Cell(value_5)
                        _stmt_stack[-1].append(value_6)
                        value_7 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleGetName_7e1a8f3bbb(state, value_6)
                        _stmt_stack[-1].append(value_7)
                        local_t2p_l354_3cc7795cc5_7 = value_7
                        _roots.scopes[-1].append(local_t2p_l354_3cc7795cc5_7)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_9 = local_t2p_l354_3cc7795cc5_7
                        value_10 = _Cell(value_9)
                        _stmt_stack[-1].append(value_10)
                        value_11 = "_bigint"
                        value_12 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_11,))
                        _stmt_stack[-1].append(value_12)
                        value_13 = _Cell(value_12)
                        _stmt_stack[-1].append(value_13)
                        value_14 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_10, value_13)
                        _stmt_stack[-1].append(value_14)
                        local_t2p_l355_f589554cb5_14 = value_14
                        _roots.scopes[-1].append(local_t2p_l355_f589554cb5_14)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_16 = local_t2p_l354_3cc7795cc5_7
                        value_17 = _Cell(value_16)
                        _stmt_stack[-1].append(value_17)
                        value_18 = local_t2p_l355_f589554cb5_14
                        value_19 = _Cell(value_18)
                        _stmt_stack[-1].append(value_19)
                        value_20 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_17, value_19)
                        _stmt_stack[-1].append(value_20)
                        local_t2p_l356_bd67c8ae33_20 = value_20
                        _roots.scopes[-1].append(local_t2p_l356_bd67c8ae33_20)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_22 = local_t2p_l356_bd67c8ae33_20
                    value_23 = _Cell(value_22)
                    _stmt_stack[-1].append(value_23)
                    value_24 = local_t2p_l354_3cc7795cc5_7
                    value_25 = _Cell(value_24)
                    _stmt_stack[-1].append(value_25)
                    value_26 = local_t2p_l355_f589554cb5_14
                    value_27 = _Cell(value_26)
                    _stmt_stack[-1].append(value_27)
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_28 = state.global____npm_cache_packages_e149b34141797f1bdf_7e6bfcce5f.get()
                            _stmt_stack[-1].append(value_28)
                            value_29 = _Cell(value_28)
                            _stmt_stack[-1].append(value_29)
                            value_30 = _Cell("ZodBigInt")
                            _stmt_stack[-1].append(value_30)
                            value_31 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_29, value_30)
                            _stmt_stack[-1].append(value_31)
                            value_32 = _Cell(value_31)
                            _stmt_stack[-1].append(value_32)
                            value_33 = local_t2p_l353_e7ab0aad91_3.get()
                            _stmt_stack[-1].append(value_33)
                            value_34 = _Cell(value_33)
                            _stmt_stack[-1].append(value_34)
                            value_35 = _roots.keep(_Vector([value_32, value_34], 2))
                            local_t2p_l357_942e417ea2_35 = _roots.bind(_Cell(value_35))
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_37 = _roots.keep(local_t2p_l357_942e417ea2_35)
                        value_38 = value_37
                    value_39 = _Cell(value_38)
                    _stmt_stack[-1].append(value_39)
                    value_40 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_23, value_25, value_27, value_39)
                    _stmt_stack[-1].append(value_40)
                    value_41 = value_40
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
            try:
                value_42 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _roots.operands[0].append(value_42)
                return value_42
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_4c255d003d = False
def fn____npm_cache_packages_e149b34141797f1bdf_4c255d003d(state, local_t2p_l358_0a0b7adb78_0, local_t2p_l359_4d42653e51_1, local_t2p_l360_0fb3d2e78f_2, local_t2p_l361_5f6d7b4964_3):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_4c255d003d"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_4c255d003d, unit_00eb3e0eb282, unit_5f1acd6a945c, unit_6b5c5ea96b87, unit_a3f5c78ce292, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f3e69b8f1871, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_4c255d003d:
        from pcc_npm_zod.units.v4.classic import schemas_9c70400467 as unit_00eb3e0eb282
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from pcc_npm_zod.units.v4.core import index_0c60495e46 as unit_6b5c5ea96b87
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_4c255d003d = True
    with state._heap.frame(state, (local_t2p_l358_0a0b7adb78_0, local_t2p_l359_4d42653e51_1, local_t2p_l360_0fb3d2e78f_2, local_t2p_l361_5f6d7b4964_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_5 = state.global____npm_cache_packages_e149b34141797f1bdf_add16e8266.get()
                        _stmt_stack[-1].append(value_5)
                        value_6 = _Cell(value_5)
                        _stmt_stack[-1].append(value_6)
                        value_7 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleGetName_7e1a8f3bbb(state, value_6)
                        _stmt_stack[-1].append(value_7)
                        local_t2p_l362_879b73cb89_7 = value_7
                        _roots.scopes[-1].append(local_t2p_l362_879b73cb89_7)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_9 = local_t2p_l362_879b73cb89_7
                        value_10 = _Cell(value_9)
                        _stmt_stack[-1].append(value_10)
                        value_11 = "_int64"
                        value_12 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_11,))
                        _stmt_stack[-1].append(value_12)
                        value_13 = _Cell(value_12)
                        _stmt_stack[-1].append(value_13)
                        value_14 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_10, value_13)
                        _stmt_stack[-1].append(value_14)
                        local_t2p_l363_609a962c3d_14 = value_14
                        _roots.scopes[-1].append(local_t2p_l363_609a962c3d_14)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_16 = local_t2p_l362_879b73cb89_7
                        value_17 = _Cell(value_16)
                        _stmt_stack[-1].append(value_17)
                        value_18 = local_t2p_l363_609a962c3d_14
                        value_19 = _Cell(value_18)
                        _stmt_stack[-1].append(value_19)
                        value_20 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_17, value_19)
                        _stmt_stack[-1].append(value_20)
                        local_t2p_l364_986e6144f4_20 = value_20
                        _roots.scopes[-1].append(local_t2p_l364_986e6144f4_20)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_22 = local_t2p_l364_986e6144f4_20
                    value_23 = _Cell(value_22)
                    _stmt_stack[-1].append(value_23)
                    value_24 = local_t2p_l362_879b73cb89_7
                    value_25 = _Cell(value_24)
                    _stmt_stack[-1].append(value_25)
                    value_26 = local_t2p_l363_609a962c3d_14
                    value_27 = _Cell(value_26)
                    _stmt_stack[-1].append(value_27)
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_28 = state.global____npm_cache_packages_e149b34141797f1bdf_dfe335f00b.get()
                            _stmt_stack[-1].append(value_28)
                            value_29 = _Cell(value_28)
                            _stmt_stack[-1].append(value_29)
                            value_30 = _Cell("ZodBigIntFormat")
                            _stmt_stack[-1].append(value_30)
                            value_31 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_29, value_30)
                            _stmt_stack[-1].append(value_31)
                            value_32 = _Cell(value_31)
                            _stmt_stack[-1].append(value_32)
                            value_33 = local_t2p_l361_5f6d7b4964_3.get()
                            _stmt_stack[-1].append(value_33)
                            value_34 = _Cell(value_33)
                            _stmt_stack[-1].append(value_34)
                            value_35 = _roots.keep(_Vector([value_32, value_34], 2))
                            local_t2p_l365_dc11485d25_35 = _roots.bind(_Cell(value_35))
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_37 = _roots.keep(local_t2p_l365_dc11485d25_35)
                        value_38 = value_37
                    value_39 = _Cell(value_38)
                    _stmt_stack[-1].append(value_39)
                    value_40 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_23, value_25, value_27, value_39)
                    _stmt_stack[-1].append(value_40)
                    value_41 = value_40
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
            try:
                value_42 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _roots.operands[0].append(value_42)
                return value_42
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_ece1b62b04 = False
def fn____npm_cache_packages_e149b34141797f1bdf_ece1b62b04(state, local_t2p_l651_34cfb1359f_0, local_t2p_l652_5894f26a25_1, local_t2p_l653_07b27e793e_2, local_t2p_l654_678a640f03_3, local_t2p_l655_353af15445_4):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_ece1b62b04"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_ece1b62b04, unit_00eb3e0eb282, unit_3d0c4d3b503e, unit_5f1acd6a945c, unit_6b5c5ea96b87, unit_73e301235121, unit_978244ecfe9e, unit_9cf40e83cb9a, unit_a3f5c78ce292, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f3e69b8f1871, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_ece1b62b04:
        from pcc_npm_zod.units.v4.classic import schemas_9c70400467 as unit_00eb3e0eb282
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from pcc_npm_zod.units.v4.core import index_0c60495e46 as unit_6b5c5ea96b87
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_ece1b62b04 = True
    with state._heap.frame(state, (local_t2p_l651_34cfb1359f_0, local_t2p_l652_5894f26a25_1, local_t2p_l653_07b27e793e_2, local_t2p_l654_678a640f03_3, local_t2p_l655_353af15445_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_6 = state.global____npm_cache_packages_e149b34141797f1bdf_1615b1dd05.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell("ZodLiteral")
                _stmt_stack[-1].append(value_8)
                value_9 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_7, value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                value_11 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsObjectNew_20922____a57459e7b5(state)
                                _stmt_stack[-1].append(value_11)
                                local_t2p_l656_cd98ff9fb5_11 = value_11
                                _roots.scopes[-1].append(local_t2p_l656_cd98ff9fb5_11)
                            except (_Return, _Thrown) as _stmt_error:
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
                                value_13 = local_t2p_l656_cd98ff9fb5_11
                                value_14 = _Cell(value_13)
                                _stmt_stack[-1].append(value_14)
                                value_15 = _Cell("type")
                                _stmt_stack[-1].append(value_15)
                                value_16 = "literal"
                                value_17 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_16,))
                                _stmt_stack[-1].append(value_17)
                                value_18 = _Cell(value_17)
                                _stmt_stack[-1].append(value_18)
                                value_19 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_14, value_15, value_18)
                            except (_Return, _Thrown) as _stmt_error:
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
                                value_20 = local_t2p_l656_cd98ff9fb5_11
                                value_21 = _Cell(value_20)
                                _stmt_stack[-1].append(value_21)
                                value_22 = _Cell("values")
                                _stmt_stack[-1].append(value_22)
                                with _roots.heap.scope_context:
                                    with _roots.heap.statement_context:
                                        value_23 = _Cell("Array")
                                        _stmt_stack[-1].append(value_23)
                                        value_24 = _Cell(True)
                                        _stmt_stack[-1].append(value_24)
                                        value_25 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_23, value_24)
                                        _stmt_stack[-1].append(value_25)
                                        local_t2p_l657_7d4f4a1a81_25 = value_25
                                        _roots.scopes[-1].append(local_t2p_l657_7d4f4a1a81_25)
                                    with _roots.heap.statement_context:
                                        value_27 = local_t2p_l657_7d4f4a1a81_25
                                        value_28 = _Cell(value_27)
                                        _stmt_stack[-1].append(value_28)
                                        value_29 = "isArray"
                                        value_30 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_29,))
                                        _stmt_stack[-1].append(value_30)
                                        value_31 = _Cell(value_30)
                                        _stmt_stack[-1].append(value_31)
                                        value_32 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_28, value_31)
                                        _stmt_stack[-1].append(value_32)
                                        local_t2p_l658_63d3135f75_32 = value_32
                                        _roots.scopes[-1].append(local_t2p_l658_63d3135f75_32)
                                    with _roots.heap.statement_context:
                                        value_34 = local_t2p_l657_7d4f4a1a81_25
                                        value_35 = _Cell(value_34)
                                        _stmt_stack[-1].append(value_35)
                                        value_36 = local_t2p_l658_63d3135f75_32
                                        value_37 = _Cell(value_36)
                                        _stmt_stack[-1].append(value_37)
                                        value_38 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_35, value_37)
                                        _stmt_stack[-1].append(value_38)
                                        local_t2p_l659_baca5b472a_38 = value_38
                                        _roots.scopes[-1].append(local_t2p_l659_baca5b472a_38)
                                    value_40 = local_t2p_l659_baca5b472a_38
                                    value_41 = _Cell(value_40)
                                    _stmt_stack[-1].append(value_41)
                                    value_42 = local_t2p_l657_7d4f4a1a81_25
                                    value_43 = _Cell(value_42)
                                    _stmt_stack[-1].append(value_43)
                                    value_44 = local_t2p_l658_63d3135f75_32
                                    value_45 = _Cell(value_44)
                                    _stmt_stack[-1].append(value_45)
                                    with _roots.heap.scope_context:
                                        try:
                                            value_46 = local_t2p_l654_678a640f03_3.get()
                                            value_47 = _Cell(value_46)
                                            value_48 = _Vector([value_47], 1)
                                            local_t2p_l660_4f8a1c8e3f_48 = _roots.bind(_Cell(value_48))
                                        finally:
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        value_50 = _roots.keep(local_t2p_l660_4f8a1c8e3f_48)
                                        value_51 = value_50
                                    value_52 = _Cell(value_51)
                                    _stmt_stack[-1].append(value_52)
                                    value_53 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_41, value_43, value_45, value_52)
                                    _stmt_stack[-1].append(value_53)
                                    value_54 = value_53
                                value_55 = _Cell(value_54)
                                _stmt_stack[-1].append(value_55)
                                value_56 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_55)
                                if value_56:
                                    value_58 = local_t2p_l654_678a640f03_3.get()
                                    _stmt_stack[-1].append(value_58)
                                    value_57 = value_58
                                else:
                                    with _roots.heap.scope_context:
                                        try:
                                            value_59 = local_t2p_l654_678a640f03_3.get()
                                            value_60 = _Cell(value_59)
                                            value_61 = _Vector([value_60], 1)
                                            local_t2p_l661_e945fede9b_61 = _roots.bind(_Cell(value_61))
                                        finally:
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        value_63 = _roots.keep(local_t2p_l661_e945fede9b_61)
                                        value_64 = value_63
                                    value_65 = _Cell(value_64)
                                    _stmt_stack[-1].append(value_65)
                                    value_66 = unit_73e301235121.fn_t2p_rt_core_ts_jsArrayNew_64458____3abe00c775(state, value_65)
                                    _stmt_stack[-1].append(value_66)
                                    value_57 = value_66
                                value_67 = _Cell(value_57)
                                _stmt_stack[-1].append(value_67)
                                value_68 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_21, value_22, value_67)
                            except (_Return, _Thrown) as _stmt_error:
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
                                value_69 = local_t2p_l656_cd98ff9fb5_11
                                value_70 = _Cell(value_69)
                                _stmt_stack[-1].append(value_70)
                                with _roots.heap.scope_context:
                                    with _roots.heap.statement_context:
                                        value_71 = state.global____npm_cache_packages_e149b34141797f1bdf_add16e8266.get()
                                        _stmt_stack[-1].append(value_71)
                                        value_72 = _Cell(value_71)
                                        _stmt_stack[-1].append(value_72)
                                        value_73 = _Cell("util")
                                        _stmt_stack[-1].append(value_73)
                                        value_74 = _Cell("util")
                                        _stmt_stack[-1].append(value_74)
                                        value_75 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleReadImp_0de124bd2a(state, value_72, value_73, value_74)
                                        _stmt_stack[-1].append(value_75)
                                        local_t2p_l662_a458eb8ed8_75 = value_75
                                        _roots.scopes[-1].append(local_t2p_l662_a458eb8ed8_75)
                                    with _roots.heap.statement_context:
                                        value_77 = local_t2p_l662_a458eb8ed8_75
                                        value_78 = _Cell(value_77)
                                        _stmt_stack[-1].append(value_78)
                                        value_79 = "normalizeParams"
                                        value_80 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_79,))
                                        _stmt_stack[-1].append(value_80)
                                        value_81 = _Cell(value_80)
                                        _stmt_stack[-1].append(value_81)
                                        value_82 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_78, value_81)
                                        _stmt_stack[-1].append(value_82)
                                        local_t2p_l663_97fcd78a94_82 = value_82
                                        _roots.scopes[-1].append(local_t2p_l663_97fcd78a94_82)
                                    with _roots.heap.statement_context:
                                        value_84 = local_t2p_l662_a458eb8ed8_75
                                        value_85 = _Cell(value_84)
                                        _stmt_stack[-1].append(value_85)
                                        value_86 = local_t2p_l663_97fcd78a94_82
                                        value_87 = _Cell(value_86)
                                        _stmt_stack[-1].append(value_87)
                                        value_88 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_85, value_87)
                                        _stmt_stack[-1].append(value_88)
                                        local_t2p_l664_0e5f0726fa_88 = value_88
                                        _roots.scopes[-1].append(local_t2p_l664_0e5f0726fa_88)
                                    value_90 = local_t2p_l664_0e5f0726fa_88
                                    value_91 = _Cell(value_90)
                                    _stmt_stack[-1].append(value_91)
                                    value_92 = local_t2p_l662_a458eb8ed8_75
                                    value_93 = _Cell(value_92)
                                    _stmt_stack[-1].append(value_93)
                                    value_94 = local_t2p_l663_97fcd78a94_82
                                    value_95 = _Cell(value_94)
                                    _stmt_stack[-1].append(value_95)
                                    with _roots.heap.scope_context:
                                        try:
                                            value_96 = local_t2p_l655_353af15445_4.get()
                                            value_97 = _Cell(value_96)
                                            value_98 = _Vector([value_97], 1)
                                            local_t2p_l665_f03452befc_98 = _roots.bind(_Cell(value_98))
                                        finally:
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        value_100 = _roots.keep(local_t2p_l665_f03452befc_98)
                                        value_101 = value_100
                                    value_102 = _Cell(value_101)
                                    _stmt_stack[-1].append(value_102)
                                    value_103 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_91, value_93, value_95, value_102)
                                    _stmt_stack[-1].append(value_103)
                                    value_104 = value_103
                                value_105 = _Cell(value_104)
                                _stmt_stack[-1].append(value_105)
                                value_106 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsCopyDataProperties_3927_6916c1250d(state, value_70, value_105)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_107 = local_t2p_l656_cd98ff9fb5_11
                            value_108 = value_107
                        value_109 = _Cell(value_108)
                        _stmt_stack[-1].append(value_109)
                        value_110 = _roots.keep(_Vector([value_109], 1))
                        local_t2p_l666_e16dd55cc3_110 = _roots.bind(_Cell(value_110))
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_112 = _roots.keep(local_t2p_l666_e16dd55cc3_110)
                    value_113 = value_112
                value_114 = _Cell(value_113)
                _stmt_stack[-1].append(value_114)
                value_115 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsConstruct_93031____6c343b9dd2(state, value_10, value_114)
                _stmt_stack[-1].append(value_115)
                _roots.operands[0].append(value_115)
                return value_115
            except (_Return, _Thrown) as _stmt_error:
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
                value_116 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _roots.operands[0].append(value_116)
                return value_116
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_128574a2d4 = False
def fn____npm_cache_packages_e149b34141797f1bdf_128574a2d4(state, local_t2p_l681_68a5fc9c41_0, local_t2p_l682_ba80ab6d2f_1, local_t2p_l683_80b808841d_2, local_t2p_l684_6b13b4dad6_3):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_128574a2d4"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_128574a2d4, unit_00eb3e0eb282, unit_3d0c4d3b503e, unit_d79bc5f7d0bd, unit_f3e69b8f1871, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_128574a2d4:
        from pcc_npm_zod.units.v4.classic import schemas_9c70400467 as unit_00eb3e0eb282
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_128574a2d4 = True
    with state._heap.frame(state, (local_t2p_l681_68a5fc9c41_0, local_t2p_l682_ba80ab6d2f_1, local_t2p_l683_80b808841d_2, local_t2p_l684_6b13b4dad6_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = state.global____npm_cache_packages_e149b34141797f1bdf_78e869dc66.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell("ZodOptional")
                _stmt_stack[-1].append(value_7)
                value_8 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_6, value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                value_10 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsObjectNew_20922____a57459e7b5(state)
                                _stmt_stack[-1].append(value_10)
                                local_t2p_l685_bed57af6b0_10 = value_10
                                _roots.scopes[-1].append(local_t2p_l685_bed57af6b0_10)
                            except (_Return, _Thrown) as _stmt_error:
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
                                value_12 = local_t2p_l685_bed57af6b0_10
                                value_13 = _Cell(value_12)
                                _stmt_stack[-1].append(value_13)
                                value_14 = _Cell("type")
                                _stmt_stack[-1].append(value_14)
                                value_15 = "optional"
                                value_16 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_15,))
                                _stmt_stack[-1].append(value_16)
                                value_17 = _Cell(value_16)
                                _stmt_stack[-1].append(value_17)
                                value_18 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_13, value_14, value_17)
                            except (_Return, _Thrown) as _stmt_error:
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
                                value_19 = local_t2p_l685_bed57af6b0_10
                                value_20 = _Cell(value_19)
                                _stmt_stack[-1].append(value_20)
                                value_21 = _Cell("innerType")
                                _stmt_stack[-1].append(value_21)
                                value_22 = local_t2p_l684_6b13b4dad6_3.get()
                                _stmt_stack[-1].append(value_22)
                                value_23 = _Cell(value_22)
                                _stmt_stack[-1].append(value_23)
                                value_24 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_20, value_21, value_23)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_25 = local_t2p_l685_bed57af6b0_10
                            value_26 = value_25
                        value_27 = _Cell(value_26)
                        _stmt_stack[-1].append(value_27)
                        value_28 = _roots.keep(_Vector([value_27], 1))
                        local_t2p_l686_92366ffb5a_28 = _roots.bind(_Cell(value_28))
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_30 = _roots.keep(local_t2p_l686_92366ffb5a_28)
                    value_31 = value_30
                value_32 = _Cell(value_31)
                _stmt_stack[-1].append(value_32)
                value_33 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsConstruct_93031____6c343b9dd2(state, value_9, value_32)
                _stmt_stack[-1].append(value_33)
                _roots.operands[0].append(value_33)
                return value_33
            except (_Return, _Thrown) as _stmt_error:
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
                value_34 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _roots.operands[0].append(value_34)
                return value_34
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_398caa0b18 = False
def fn____npm_cache_packages_e149b34141797f1bdf_398caa0b18(state, local_t2p_l705_e7f5534963_0, local_t2p_l706_09657225a7_1, local_t2p_l707_808941561b_2, local_t2p_l708_5e30f2c0b4_3, local_t2p_l709_b1faa52625_4):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_398caa0b18"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_398caa0b18, unit_00eb3e0eb282, unit_3d0c4d3b503e, unit_4d89f1d7a209, unit_7b3fe7ddb961, unit_d79bc5f7d0bd, unit_e5be3c197458, unit_f3e69b8f1871, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_398caa0b18:
        from pcc_npm_zod.units.v4.classic import schemas_9c70400467 as unit_00eb3e0eb282
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_npm_zod.units.v4.classic.schemas_9c70400467.functions import part_2 as unit_e5be3c197458
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_398caa0b18 = True
    with state._heap.frame(state, (local_t2p_l705_e7f5534963_0, local_t2p_l706_09657225a7_1, local_t2p_l707_808941561b_2, local_t2p_l708_5e30f2c0b4_3, local_t2p_l709_b1faa52625_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_6 = state.global____npm_cache_packages_e149b34141797f1bdf_34f8dea74b.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell("ZodDefault")
                _stmt_stack[-1].append(value_8)
                value_9 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_7, value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                value_11 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsObjectNew_20922____a57459e7b5(state)
                                _stmt_stack[-1].append(value_11)
                                local_t2p_l710_4392852b6a_11 = value_11
                                _roots.scopes[-1].append(local_t2p_l710_4392852b6a_11)
                            except (_Return, _Thrown) as _stmt_error:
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
                                value_13 = local_t2p_l710_4392852b6a_11
                                value_14 = _Cell(value_13)
                                _stmt_stack[-1].append(value_14)
                                value_15 = _Cell("type")
                                _stmt_stack[-1].append(value_15)
                                value_16 = "default"
                                value_17 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_16,))
                                _stmt_stack[-1].append(value_17)
                                value_18 = _Cell(value_17)
                                _stmt_stack[-1].append(value_18)
                                value_19 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_14, value_15, value_18)
                            except (_Return, _Thrown) as _stmt_error:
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
                                value_20 = local_t2p_l710_4392852b6a_11
                                value_21 = _Cell(value_20)
                                _stmt_stack[-1].append(value_21)
                                value_22 = _Cell("innerType")
                                _stmt_stack[-1].append(value_22)
                                value_23 = local_t2p_l708_5e30f2c0b4_3.get()
                                _stmt_stack[-1].append(value_23)
                                value_24 = _Cell(value_23)
                                _stmt_stack[-1].append(value_24)
                                value_25 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_21, value_22, value_24)
                            except (_Return, _Thrown) as _stmt_error:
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
                                value_26 = local_t2p_l710_4392852b6a_11
                                value_27 = _Cell(value_26)
                                _stmt_stack[-1].append(value_27)
                                value_28 = _Cell("defaultValue")
                                _stmt_stack[-1].append(value_28)
                                value_29 = _Cell("defaultValue")
                                _stmt_stack[-1].append(value_29)
                                value_30 = _Cell(0.0)
                                _stmt_stack[-1].append(value_30)
                                value_31 = _Cell("get defaultValue() {\n            return typeof defaultValue === \"function\" ? defaultValue() : util.shallowClone(defaultValue);\n        }")
                                _stmt_stack[-1].append(value_31)
                                value_32 = _Cell(False)
                                _stmt_stack[-1].append(value_32)
                                value_33 = _Cell(True)
                                _stmt_stack[-1].append(value_33)
                                value_34 = local_t2p_l709_b1faa52625_4.get()
                                _stmt_stack[-1].append(value_34)
                                value_35 = _Cell(value_34)
                                _stmt_stack[-1].append(value_35)
                                def value_36(capture0):
                                    def invoke(argument1, argument2, argument3, argument4):
                                        return unit_e5be3c197458.fn____npm_cache_packages_e149b34141797f1bdf_becdafafdd(state, capture0, _Cell(argument1), _Cell(argument2), _Cell(argument3), _Cell(argument4))
                                    def clone():
                                        value_37 = capture0.get()
                                        value_38 = _storage._copy_e18b50ad06c684(value_37, True)
                                        value_39 = _Cell(value_38)
                                        return value_36(value_39)
                                    return _Function(unit_e5be3c197458.fn____npm_cache_packages_e149b34141797f1bdf_becdafafdd, invoke, clone, state._function_code(unit_e5be3c197458.fn____npm_cache_packages_e149b34141797f1bdf_becdafafdd), (state, capture0,))
                                value_40 = _roots.keep(value_36(value_35))
                                value_41 = _Cell(value_40)
                                _stmt_stack[-1].append(value_41)
                                value_42 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSourceCallable_69742____9385e20999(state, value_29, value_30, value_31, value_32, value_33, value_41)
                                _stmt_stack[-1].append(value_42)
                                value_43 = _Cell(value_42)
                                _stmt_stack[-1].append(value_43)
                                value_44 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                _stmt_stack[-1].append(value_44)
                                value_45 = _Cell(value_44)
                                _stmt_stack[-1].append(value_45)
                                value_46 = _Cell(True)
                                _stmt_stack[-1].append(value_46)
                                value_47 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefineAccessor_37147____d595bd9f95(state, value_27, value_28, value_43, value_45, value_46)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_48 = local_t2p_l710_4392852b6a_11
                            value_49 = value_48
                        value_50 = _Cell(value_49)
                        _stmt_stack[-1].append(value_50)
                        value_51 = _roots.keep(_Vector([value_50], 1))
                        local_t2p_l711_e6ca9a797e_51 = _roots.bind(_Cell(value_51))
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_53 = _roots.keep(local_t2p_l711_e6ca9a797e_51)
                    value_54 = value_53
                value_55 = _Cell(value_54)
                _stmt_stack[-1].append(value_55)
                value_56 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsConstruct_93031____6c343b9dd2(state, value_10, value_55)
                _stmt_stack[-1].append(value_56)
                _roots.operands[0].append(value_56)
                return value_56
            except (_Return, _Thrown) as _stmt_error:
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
                value_57 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _roots.operands[0].append(value_57)
                return value_57
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_067ae1c230 = False
def fn____npm_cache_packages_e149b34141797f1bdf_067ae1c230(state, local_t2p_l806_16615175a1_0, local_t2p_l807_11a7516021_1, local_t2p_l808_fcfd6368a8_2, local_t2p_l809_89e6ac0d34_3):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_067ae1c230"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_067ae1c230, unit_00eb3e0eb282, unit_1b50368bf055, unit_232313f05355, unit_3d0c4d3b503e, unit_8bbb157562b1, unit_978244ecfe9e, unit_9cf40e83cb9a, unit_a3f5c78ce292, unit_ac73ed8aef22, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f3e69b8f1871, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_067ae1c230:
        from pcc_npm_zod.units.v4.classic import schemas_9c70400467 as unit_00eb3e0eb282
        from pcc_npm_zod.units.v4.classic.schemas_9c70400467.functions import part_0 as unit_1b50368bf055
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_067ae1c230 = True
    with state._heap.frame(state, (local_t2p_l806_16615175a1_0, local_t2p_l807_11a7516021_1, local_t2p_l808_fcfd6368a8_2, local_t2p_l809_89e6ac0d34_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            with _roots.heap.statement_context:
                value_5 = state.global____npm_cache_packages_e149b34141797f1bdf_ef49421e83.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell("ZodFunction")
                _stmt_stack[-1].append(value_7)
                value_8 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_6, value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                with _roots.heap.scope_context:
                    with _roots.heap.statement_context:
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                value_10 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsObjectNew_20922____a57459e7b5(state)
                                _stmt_stack[-1].append(value_10)
                                local_t2p_l810_81e3dd0f30_10 = value_10
                                _roots.scopes[-1].append(local_t2p_l810_81e3dd0f30_10)
                            except (_Return, _Thrown) as _stmt_error:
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
                                value_12 = local_t2p_l810_81e3dd0f30_10
                                value_13 = _Cell(value_12)
                                _stmt_stack[-1].append(value_13)
                                value_14 = _Cell("type")
                                _stmt_stack[-1].append(value_14)
                                value_15 = "function"
                                value_16 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_15,))
                                _stmt_stack[-1].append(value_16)
                                value_17 = _Cell(value_16)
                                _stmt_stack[-1].append(value_17)
                                value_18 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_13, value_14, value_17)
                            except (_Return, _Thrown) as _stmt_error:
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
                                value_19 = local_t2p_l810_81e3dd0f30_10
                                value_20 = _Cell(value_19)
                                _stmt_stack[-1].append(value_20)
                                value_21 = _Cell("input")
                                _stmt_stack[-1].append(value_21)
                                with _roots.heap.scope_context:
                                    _stmt_stack.append([])
                                    try:
                                        value_22 = _Cell("Array")
                                        _stmt_stack[-1].append(value_22)
                                        value_23 = _Cell(True)
                                        _stmt_stack[-1].append(value_23)
                                        value_24 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_22, value_23)
                                        _stmt_stack[-1].append(value_24)
                                        local_t2p_l811_dbc73851c1_24 = value_24
                                        _roots.scopes[-1].append(local_t2p_l811_dbc73851c1_24)
                                    except (_Return, _Thrown) as _stmt_error:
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
                                        value_26 = local_t2p_l811_dbc73851c1_24
                                        value_27 = _Cell(value_26)
                                        _stmt_stack[-1].append(value_27)
                                        value_28 = "isArray"
                                        value_29 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_28,))
                                        _stmt_stack[-1].append(value_29)
                                        value_30 = _Cell(value_29)
                                        _stmt_stack[-1].append(value_30)
                                        value_31 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_27, value_30)
                                        _stmt_stack[-1].append(value_31)
                                        local_t2p_l812_8be75d12a9_31 = value_31
                                        _roots.scopes[-1].append(local_t2p_l812_8be75d12a9_31)
                                    except (_Return, _Thrown) as _stmt_error:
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
                                        value_33 = local_t2p_l811_dbc73851c1_24
                                        value_34 = _Cell(value_33)
                                        _stmt_stack[-1].append(value_34)
                                        value_35 = local_t2p_l812_8be75d12a9_31
                                        value_36 = _Cell(value_35)
                                        _stmt_stack[-1].append(value_36)
                                        value_37 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_34, value_36)
                                        _stmt_stack[-1].append(value_37)
                                        local_t2p_l813_c80be2be52_37 = value_37
                                        _roots.scopes[-1].append(local_t2p_l813_c80be2be52_37)
                                    except (_Return, _Thrown) as _stmt_error:
                                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                            _stmt_stack[-2].append(_stmt_error.value)
                                        raise
                                    finally:
                                        _stmt_stack.pop()
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_39 = local_t2p_l813_c80be2be52_37
                                    value_40 = _Cell(value_39)
                                    _stmt_stack[-1].append(value_40)
                                    value_41 = local_t2p_l811_dbc73851c1_24
                                    value_42 = _Cell(value_41)
                                    _stmt_stack[-1].append(value_42)
                                    value_43 = local_t2p_l812_8be75d12a9_31
                                    value_44 = _Cell(value_43)
                                    _stmt_stack[-1].append(value_44)
                                    with _roots.heap.scope_context:
                                        with _roots.heap.statement_context:
                                            def value_45():
                                                with _roots.heap.scope_context:
                                                    try:
                                                        value_46 = local_t2p_l809_89e6ac0d34_3.get()
                                                        local_t2p_l814_96e50a172b_46 = value_46
                                                        _roots.scopes[-1].append(local_t2p_l814_96e50a172b_46)
                                                    finally:
                                                        if _stmt_heap.tables:
                                                            _stmt_heap.work += 1
                                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                _stmt_heap.collect()
                                                    value_48 = local_t2p_l814_96e50a172b_46
                                                    value_49 = value_48.tag
                                                    value_50 = value_49 == 0
                                                    value_51 = value_50
                                                    if not value_50:
                                                        value_52 = local_t2p_l814_96e50a172b_46
                                                        value_53 = value_52.tag
                                                        value_54 = value_53 == 1
                                                        value_51 = value_54
                                                    if value_51:
                                                        value_56 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                                        _stmt_stack[-1].append(value_56)
                                                        value_55 = value_56
                                                    else:
                                                        value_57 = local_t2p_l814_96e50a172b_46
                                                        value_58 = _Cell(value_57)
                                                        _stmt_stack[-1].append(value_58)
                                                        value_59 = _Cell("input")
                                                        _stmt_stack[-1].append(value_59)
                                                        value_60 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_58, value_59)
                                                        _stmt_stack[-1].append(value_60)
                                                        value_55 = value_60
                                                    value_61 = _roots.keep(value_55)
                                                return value_61
                                            value_62 = _roots.keep(value_45())
                                            value_63 = _Cell(value_62)
                                            _stmt_stack[-1].append(value_63)
                                            value_64 = _roots.keep(_Vector([value_63], 1))
                                            local_t2p_l815_2b5c5f8886_64 = _roots.bind(_Cell(value_64))
                                        value_66 = _roots.keep(local_t2p_l815_2b5c5f8886_64)
                                        value_67 = value_66
                                    value_68 = _Cell(value_67)
                                    _stmt_stack[-1].append(value_68)
                                    value_69 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_40, value_42, value_44, value_68)
                                    _stmt_stack[-1].append(value_69)
                                    value_70 = value_69
                                value_71 = _Cell(value_70)
                                _stmt_stack[-1].append(value_71)
                                value_72 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_71)
                                if value_72:
                                    value_74 = _Cell("___npm_cache_packages_e149b34141797f1bdf7181e56e30667a353ec3e85b0e7585c78692f24071ee73c11dc3b64aa3dba401bcb276dd83e5ec7b8a5179f47df2182316020c088fd484_package_v4_classic_schemas_js:34333")
                                    _stmt_stack[-1].append(value_74)
                                    value_75 = _Cell("tuple")
                                    _stmt_stack[-1].append(value_75)
                                    value_76 = _Cell(3.0)
                                    _stmt_stack[-1].append(value_76)
                                    value_77 = _Cell("function tuple(items, _paramsOrRest, _params) {\n    const hasRest = _paramsOrRest instanceof core.$ZodType;\n    const params = hasRest ? _params : _paramsOrRest;\n    const rest = hasRest ? _paramsOrRest : null;\n    return new ZodTuple({\n        type: \"tuple\",\n        items: items,\n        rest,\n        ...util.normalizeParams(params),\n    });\n}")
                                    _stmt_stack[-1].append(value_77)
                                    value_78 = _Cell(True)
                                    _stmt_stack[-1].append(value_78)
                                    value_79 = _Cell(True)
                                    _stmt_stack[-1].append(value_79)
                                    def value_80():
                                        def invoke(argument0, argument1, argument2, argument3):
                                            return fn____npm_cache_packages_e149b34141797f1bdf_bd8e17c61b(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                                        def clone():
                                            return value_80()
                                        return _Function(fn____npm_cache_packages_e149b34141797f1bdf_bd8e17c61b, invoke, clone, state._function_code(fn____npm_cache_packages_e149b34141797f1bdf_bd8e17c61b), (state, ))
                                    value_81 = _roots.keep(value_80())
                                    value_82 = _Cell(value_81)
                                    _stmt_stack[-1].append(value_82)
                                    value_83 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_a11e3bfdc4(state, value_74, value_75, value_76, value_77, value_78, value_79, value_82)
                                    _stmt_stack[-1].append(value_83)
                                    value_84 = _Cell(value_83)
                                    _stmt_stack[-1].append(value_84)
                                    value_85 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                    _stmt_stack[-1].append(value_85)
                                    value_86 = _Cell(value_85)
                                    _stmt_stack[-1].append(value_86)
                                    with _roots.heap.scope_context:
                                        with _roots.heap.statement_context:
                                            def value_87():
                                                with _roots.heap.scope_context:
                                                    try:
                                                        value_88 = local_t2p_l809_89e6ac0d34_3.get()
                                                        local_t2p_l816_7a38bb7514_88 = value_88
                                                        _roots.scopes[-1].append(local_t2p_l816_7a38bb7514_88)
                                                    finally:
                                                        if _stmt_heap.tables:
                                                            _stmt_heap.work += 1
                                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                _stmt_heap.collect()
                                                    value_90 = local_t2p_l816_7a38bb7514_88
                                                    value_91 = value_90.tag
                                                    value_92 = value_91 == 0
                                                    value_93 = value_92
                                                    if not value_92:
                                                        value_94 = local_t2p_l816_7a38bb7514_88
                                                        value_95 = value_94.tag
                                                        value_96 = value_95 == 1
                                                        value_93 = value_96
                                                    if value_93:
                                                        value_98 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                                        _stmt_stack[-1].append(value_98)
                                                        value_97 = value_98
                                                    else:
                                                        value_99 = local_t2p_l816_7a38bb7514_88
                                                        value_100 = _Cell(value_99)
                                                        _stmt_stack[-1].append(value_100)
                                                        value_101 = _Cell("input")
                                                        _stmt_stack[-1].append(value_101)
                                                        value_102 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_100, value_101)
                                                        _stmt_stack[-1].append(value_102)
                                                        value_97 = value_102
                                                    value_103 = _roots.keep(value_97)
                                                return value_103
                                            value_104 = _roots.keep(value_87())
                                            value_105 = _Cell(value_104)
                                            _stmt_stack[-1].append(value_105)
                                            value_106 = _roots.keep(_Vector([value_105], 1))
                                            local_t2p_l817_3c945fe32a_106 = _roots.bind(_Cell(value_106))
                                        value_108 = _roots.keep(local_t2p_l817_3c945fe32a_106)
                                        value_109 = value_108
                                    value_110 = _Cell(value_109)
                                    _stmt_stack[-1].append(value_110)
                                    value_111 = _Cell("tuple")
                                    _stmt_stack[-1].append(value_111)
                                    value_112 = _Cell(True)
                                    _stmt_stack[-1].append(value_112)
                                    value_113 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_84, value_86, value_110, value_111, value_112)
                                    _stmt_stack[-1].append(value_113)
                                    value_73 = value_113
                                else:
                                    with _roots.heap.scope_context:
                                        with _roots.heap.statement_context:
                                            def value_114():
                                                with _roots.heap.scope_context:
                                                    try:
                                                        value_115 = local_t2p_l809_89e6ac0d34_3.get()
                                                        local_t2p_l818_9c61db4393_115 = value_115
                                                        _roots.scopes[-1].append(local_t2p_l818_9c61db4393_115)
                                                    finally:
                                                        if _stmt_heap.tables:
                                                            _stmt_heap.work += 1
                                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                _stmt_heap.collect()
                                                    value_117 = local_t2p_l818_9c61db4393_115
                                                    value_118 = value_117.tag
                                                    value_119 = value_118 == 0
                                                    value_120 = value_119
                                                    if not value_119:
                                                        value_121 = local_t2p_l818_9c61db4393_115
                                                        value_122 = value_121.tag
                                                        value_123 = value_122 == 1
                                                        value_120 = value_123
                                                    if value_120:
                                                        value_125 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                                        _stmt_stack[-1].append(value_125)
                                                        value_124 = value_125
                                                    else:
                                                        value_126 = local_t2p_l818_9c61db4393_115
                                                        value_127 = _Cell(value_126)
                                                        _stmt_stack[-1].append(value_127)
                                                        value_128 = _Cell("input")
                                                        _stmt_stack[-1].append(value_128)
                                                        value_129 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_127, value_128)
                                                        _stmt_stack[-1].append(value_129)
                                                        value_124 = value_129
                                                    value_130 = _roots.keep(value_124)
                                                return value_130
                                            value_131 = _roots.keep(value_114())
                                            local_t2p_l819_ac1b72ef0e_131 = value_131
                                            _roots.scopes[-1].append(local_t2p_l819_ac1b72ef0e_131)
                                        value_133 = local_t2p_l819_ac1b72ef0e_131
                                        value_134 = value_133.tag
                                        value_135 = value_134 == 0
                                        value_136 = value_135
                                        if not value_135:
                                            value_137 = local_t2p_l819_ac1b72ef0e_131
                                            value_138 = value_137.tag
                                            value_139 = value_138 == 1
                                            value_136 = value_139
                                        if value_136:
                                            value_141 = _Cell("___npm_cache_packages_e149b34141797f1bdf7181e56e30667a353ec3e85b0e7585c78692f24071ee73c11dc3b64aa3dba401bcb276dd83e5ec7b8a5179f47df2182316020c088fd484_package_v4_classic_schemas_js:28834")
                                            _stmt_stack[-1].append(value_141)
                                            value_142 = _Cell("array")
                                            _stmt_stack[-1].append(value_142)
                                            value_143 = _Cell(2.0)
                                            _stmt_stack[-1].append(value_143)
                                            value_144 = _Cell("function array(element, params) {\n    return core._array(ZodArray, element, params);\n}")
                                            _stmt_stack[-1].append(value_144)
                                            value_145 = _Cell(True)
                                            _stmt_stack[-1].append(value_145)
                                            value_146 = _Cell(True)
                                            _stmt_stack[-1].append(value_146)
                                            def value_147():
                                                def invoke(argument0, argument1, argument2, argument3):
                                                    return unit_1b50368bf055.fn____npm_cache_packages_e149b34141797f1bdf_3d072aaeb9(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                                                def clone():
                                                    return value_147()
                                                return _Function(unit_1b50368bf055.fn____npm_cache_packages_e149b34141797f1bdf_3d072aaeb9, invoke, clone, state._function_code(unit_1b50368bf055.fn____npm_cache_packages_e149b34141797f1bdf_3d072aaeb9), (state, ))
                                            value_148 = _roots.keep(value_147())
                                            value_149 = _Cell(value_148)
                                            _stmt_stack[-1].append(value_149)
                                            value_150 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_a11e3bfdc4(state, value_141, value_142, value_143, value_144, value_145, value_146, value_149)
                                            _stmt_stack[-1].append(value_150)
                                            value_151 = _Cell(value_150)
                                            _stmt_stack[-1].append(value_151)
                                            value_152 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                            _stmt_stack[-1].append(value_152)
                                            value_153 = _Cell(value_152)
                                            _stmt_stack[-1].append(value_153)
                                            def value_154():
                                                with _roots.heap.scope_context:
                                                    with _roots.heap.statement_context:
                                                        value_155 = _Cell("___npm_cache_packages_e149b34141797f1bdf7181e56e30667a353ec3e85b0e7585c78692f24071ee73c11dc3b64aa3dba401bcb276dd83e5ec7b8a5179f47df2182316020c088fd484_package_v4_classic_schemas_js:26550")
                                                        _stmt_stack[-1].append(value_155)
                                                        value_156 = _Cell("unknown")
                                                        _stmt_stack[-1].append(value_156)
                                                        value_157 = _Cell(0.0)
                                                        _stmt_stack[-1].append(value_157)
                                                        value_158 = _Cell("function unknown() {\n    return core._unknown(ZodUnknown);\n}")
                                                        _stmt_stack[-1].append(value_158)
                                                        value_159 = _Cell(True)
                                                        _stmt_stack[-1].append(value_159)
                                                        value_160 = _Cell(True)
                                                        _stmt_stack[-1].append(value_160)
                                                        def value_161():
                                                            def invoke(argument0, argument1, argument2, argument3):
                                                                return unit_1b50368bf055.fn____npm_cache_packages_e149b34141797f1bdf_4476a0d69f(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                                                            def clone():
                                                                return value_161()
                                                            return _Function(unit_1b50368bf055.fn____npm_cache_packages_e149b34141797f1bdf_4476a0d69f, invoke, clone, state._function_code(unit_1b50368bf055.fn____npm_cache_packages_e149b34141797f1bdf_4476a0d69f), (state, ))
                                                        value_162 = _roots.keep(value_161())
                                                        value_163 = _Cell(value_162)
                                                        _stmt_stack[-1].append(value_163)
                                                        value_164 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_a11e3bfdc4(state, value_155, value_156, value_157, value_158, value_159, value_160, value_163)
                                                        _stmt_stack[-1].append(value_164)
                                                        value_165 = _Cell(value_164)
                                                        _stmt_stack[-1].append(value_165)
                                                        value_166 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                                        _stmt_stack[-1].append(value_166)
                                                        value_167 = _Cell(value_166)
                                                        _stmt_stack[-1].append(value_167)
                                                        with _roots.heap.scope_context:
                                                            try:
                                                                value_168 = _Vector([], 0)
                                                                local_t2p_l820_155c17c366_168 = _roots.bind(_Cell(value_168))
                                                            finally:
                                                                if _stmt_heap.tables:
                                                                    _stmt_heap.work += 1
                                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                        _stmt_heap.collect()
                                                            value_170 = _roots.keep(local_t2p_l820_155c17c366_168)
                                                            value_171 = value_170
                                                        value_172 = _Cell(value_171)
                                                        _stmt_stack[-1].append(value_172)
                                                        value_173 = _Cell("unknown")
                                                        _stmt_stack[-1].append(value_173)
                                                        value_174 = _Cell(True)
                                                        _stmt_stack[-1].append(value_174)
                                                        value_175 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_165, value_167, value_172, value_173, value_174)
                                                        _stmt_stack[-1].append(value_175)
                                                        value_176 = _Cell(value_175)
                                                        _stmt_stack[-1].append(value_176)
                                                        value_177 = _roots.keep(_Vector([value_176], 1))
                                                        local_t2p_l821_1fd1a58e33_177 = _roots.bind(_Cell(value_177))
                                                    value_179 = _roots.keep(local_t2p_l821_1fd1a58e33_177)
                                                    value_180 = value_179
                                                return value_180
                                            value_181 = _roots.keep(value_154())
                                            value_182 = _Cell(value_181)
                                            _stmt_stack[-1].append(value_182)
                                            value_183 = _Cell("array")
                                            _stmt_stack[-1].append(value_183)
                                            value_184 = _Cell(True)
                                            _stmt_stack[-1].append(value_184)
                                            value_185 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_151, value_153, value_182, value_183, value_184)
                                            _stmt_stack[-1].append(value_185)
                                            value_140 = value_185
                                        else:
                                            value_186 = local_t2p_l819_ac1b72ef0e_131
                                            value_140 = value_186
                                        value_187 = _roots.keep(value_140)
                                    value_73 = value_187
                                value_188 = _Cell(value_73)
                                _stmt_stack[-1].append(value_188)
                                value_189 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_20, value_21, value_188)
                            _stmt_stack.append([])
                            try:
                                value_190 = local_t2p_l810_81e3dd0f30_10
                                value_191 = _Cell(value_190)
                                _stmt_stack[-1].append(value_191)
                                value_192 = _Cell("output")
                                _stmt_stack[-1].append(value_192)
                                with _roots.heap.scope_context:
                                    _stmt_stack.append([])
                                    try:
                                        def value_193():
                                            with _roots.heap.scope_context:
                                                try:
                                                    value_194 = local_t2p_l809_89e6ac0d34_3.get()
                                                    local_t2p_l822_2e65f76d5d_194 = value_194
                                                    _roots.scopes[-1].append(local_t2p_l822_2e65f76d5d_194)
                                                finally:
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                                value_196 = local_t2p_l822_2e65f76d5d_194
                                                value_197 = value_196.tag
                                                value_198 = value_197 == 0
                                                value_199 = value_198
                                                if not value_198:
                                                    value_200 = local_t2p_l822_2e65f76d5d_194
                                                    value_201 = value_200.tag
                                                    value_202 = value_201 == 1
                                                    value_199 = value_202
                                                if value_199:
                                                    value_204 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                                    _stmt_stack[-1].append(value_204)
                                                    value_203 = value_204
                                                else:
                                                    value_205 = local_t2p_l822_2e65f76d5d_194
                                                    value_206 = _Cell(value_205)
                                                    _stmt_stack[-1].append(value_206)
                                                    value_207 = _Cell("output")
                                                    _stmt_stack[-1].append(value_207)
                                                    value_208 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_206, value_207)
                                                    _stmt_stack[-1].append(value_208)
                                                    value_203 = value_208
                                                value_209 = _roots.keep(value_203)
                                            return value_209
                                        value_210 = _roots.keep(value_193())
                                        local_t2p_l823_f61a35aebc_210 = value_210
                                        _roots.scopes[-1].append(local_t2p_l823_f61a35aebc_210)
                                    except (_Return, _Thrown) as _stmt_error:
                                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                            _stmt_stack[-2].append(_stmt_error.value)
                                        raise
                                    finally:
                                        _stmt_stack.pop()
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_212 = local_t2p_l823_f61a35aebc_210
                                    value_213 = value_212.tag
                                    value_214 = value_213 == 0
                                    value_215 = value_214
                                    if not value_214:
                                        value_216 = local_t2p_l823_f61a35aebc_210
                                        value_217 = value_216.tag
                                        value_218 = value_217 == 1
                                        value_215 = value_218
                                    if value_215:
                                        value_220 = _Cell("___npm_cache_packages_e149b34141797f1bdf7181e56e30667a353ec3e85b0e7585c78692f24071ee73c11dc3b64aa3dba401bcb276dd83e5ec7b8a5179f47df2182316020c088fd484_package_v4_classic_schemas_js:26550")
                                        _stmt_stack[-1].append(value_220)
                                        value_221 = _Cell("unknown")
                                        _stmt_stack[-1].append(value_221)
                                        value_222 = _Cell(0.0)
                                        _stmt_stack[-1].append(value_222)
                                        value_223 = _Cell("function unknown() {\n    return core._unknown(ZodUnknown);\n}")
                                        _stmt_stack[-1].append(value_223)
                                        value_224 = _Cell(True)
                                        _stmt_stack[-1].append(value_224)
                                        value_225 = _Cell(True)
                                        _stmt_stack[-1].append(value_225)
                                        def value_226():
                                            def invoke(argument0, argument1, argument2, argument3):
                                                return unit_1b50368bf055.fn____npm_cache_packages_e149b34141797f1bdf_4476a0d69f(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                                            def clone():
                                                return value_226()
                                            return _Function(unit_1b50368bf055.fn____npm_cache_packages_e149b34141797f1bdf_4476a0d69f, invoke, clone, state._function_code(unit_1b50368bf055.fn____npm_cache_packages_e149b34141797f1bdf_4476a0d69f), (state, ))
                                        value_227 = _roots.keep(value_226())
                                        value_228 = _Cell(value_227)
                                        _stmt_stack[-1].append(value_228)
                                        value_229 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_a11e3bfdc4(state, value_220, value_221, value_222, value_223, value_224, value_225, value_228)
                                        _stmt_stack[-1].append(value_229)
                                        value_230 = _Cell(value_229)
                                        _stmt_stack[-1].append(value_230)
                                        value_231 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                        _stmt_stack[-1].append(value_231)
                                        value_232 = _Cell(value_231)
                                        _stmt_stack[-1].append(value_232)
                                        def value_233():
                                            with _roots.heap.scope_context:
                                                try:
                                                    value_234 = _Vector([], 0)
                                                    local_t2p_l824_24222d541b_234 = _roots.bind(_Cell(value_234))
                                                finally:
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                                value_236 = _roots.keep(local_t2p_l824_24222d541b_234)
                                                value_237 = value_236
                                            return value_237
                                        value_238 = _roots.keep(value_233())
                                        value_239 = _Cell(value_238)
                                        _stmt_stack[-1].append(value_239)
                                        value_240 = _Cell("unknown")
                                        _stmt_stack[-1].append(value_240)
                                        value_241 = _Cell(True)
                                        _stmt_stack[-1].append(value_241)
                                        value_242 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_230, value_232, value_239, value_240, value_241)
                                        _stmt_stack[-1].append(value_242)
                                        value_219 = value_242
                                    else:
                                        value_243 = local_t2p_l823_f61a35aebc_210
                                        value_219 = value_243
                                    value_244 = _roots.keep(value_219)
                                value_245 = _Cell(value_244)
                                _stmt_stack[-1].append(value_245)
                                value_246 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_191, value_192, value_245)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_247 = local_t2p_l810_81e3dd0f30_10
                            value_248 = value_247
                        value_249 = _Cell(value_248)
                        _stmt_stack[-1].append(value_249)
                        value_250 = _roots.keep(_Vector([value_249], 1))
                        local_t2p_l825_ee2860b1a6_250 = _roots.bind(_Cell(value_250))
                    value_252 = _roots.keep(local_t2p_l825_ee2860b1a6_250)
                    value_253 = value_252
                value_254 = _Cell(value_253)
                _stmt_stack[-1].append(value_254)
                value_255 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsConstruct_93031____6c343b9dd2(state, value_9, value_254)
                _stmt_stack[-1].append(value_255)
                _roots.operands[0].append(value_255)
                return value_255
            try:
                value_256 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _roots.operands[0].append(value_256)
                return value_256
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_c3c3e980e3 = False
def fn____npm_cache_packages_e149b34141797f1bdf_c3c3e980e3(state, local_t2p_l1376_1843ceeb01_0, local_t2p_l1377_36a11e78b3_1, local_t2p_l1378_074fdf6454_2, local_t2p_l1379_4a04cc4616_3):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_c3c3e980e3"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_c3c3e980e3, unit_a5207ceb8459, unit_c5fed1039dd5
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_c3c3e980e3:
        from pcc_npm_zod.units.v4.classic.schemas_9c70400467.functions import part_e as unit_a5207ceb8459
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_c3c3e980e3 = True
    with state._heap.frame(state, (local_t2p_l1376_1843ceeb01_0, local_t2p_l1377_36a11e78b3_1, local_t2p_l1378_074fdf6454_2, local_t2p_l1379_4a04cc4616_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l1379_4a04cc4616_3.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l1376_1843ceeb01_0.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l1377_36a11e78b3_1.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l1378_074fdf6454_2.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = local_t2p_l1379_4a04cc4616_3.get()
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(0.0)
                _stmt_stack[-1].append(value_15)
                value_16 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_14, value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = local_t2p_l1379_4a04cc4616_3.get()
                _stmt_stack[-1].append(value_18)
                value_19 = _Cell(value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(1.0)
                _stmt_stack[-1].append(value_20)
                value_21 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_19, value_20)
                _stmt_stack[-1].append(value_21)
                value_22 = _Cell(value_21)
                _stmt_stack[-1].append(value_22)
                value_23 = unit_a5207ceb8459.fn____npm_cache_packages_e149b34141797f1bdf_cb90dd90c9(state, value_6, value_8, value_10, value_12, value_17, value_22)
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
            return None
        except _Return as returned:
            return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_ab0aa61010 = False
def fn____npm_cache_packages_e149b34141797f1bdf_ab0aa61010(state, local_t2p_l1425_1dcc05f7da_0, local_t2p_l1426_ff7fc8d328_1, local_t2p_l1427_6d872f23b1_2, local_t2p_l1428_22cf8ad1d7_3):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_ab0aa61010"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_ab0aa61010, unit_a35211fef9ef
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_ab0aa61010:
        from pcc_npm_zod.units.v4.classic.schemas_9c70400467.functions import part_9 as unit_a35211fef9ef
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_ab0aa61010 = True
    with state._heap.frame(state, (local_t2p_l1425_1dcc05f7da_0, local_t2p_l1426_ff7fc8d328_1, local_t2p_l1427_6d872f23b1_2, local_t2p_l1428_22cf8ad1d7_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l1428_22cf8ad1d7_3.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l1425_1dcc05f7da_0.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l1426_ff7fc8d328_1.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l1427_6d872f23b1_2.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = unit_a35211fef9ef.fn____npm_cache_packages_e149b34141797f1bdf_3488011a26(state, value_6, value_8, value_10, value_12)
                _stmt_stack[-1].append(value_13)
                _roots.operands[0].append(value_13)
                return value_13
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_fc3817b8ef = False
def fn____npm_cache_packages_e149b34141797f1bdf_fc3817b8ef(state, local_t2p_l1442_929abd217e_0, local_t2p_l1443_15e02f24ea_1, local_t2p_l1444_54e75e0d24_2, local_t2p_l1445_e3624a5e63_3):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_fc3817b8ef"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_fc3817b8ef, unit_a5207ceb8459, unit_c5fed1039dd5
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_fc3817b8ef:
        from pcc_npm_zod.units.v4.classic.schemas_9c70400467.functions import part_e as unit_a5207ceb8459
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_fc3817b8ef = True
    with state._heap.frame(state, (local_t2p_l1442_929abd217e_0, local_t2p_l1443_15e02f24ea_1, local_t2p_l1444_54e75e0d24_2, local_t2p_l1445_e3624a5e63_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l1443_15e02f24ea_1.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l1445_e3624a5e63_3.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l1442_929abd217e_0.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l1445_e3624a5e63_3.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(0.0)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_12, value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = unit_a5207ceb8459.fn____npm_cache_packages_e149b34141797f1bdf_bb3efd3ec6(state, value_6, value_8, value_10, value_15)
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_254966681c = False
def fn____npm_cache_packages_e149b34141797f1bdf_254966681c(state, local_t2p_l1521_01997123cb_0, local_t2p_l1522_212f692a1a_1, local_t2p_l1523_60ece38d42_2, local_t2p_l1524_0d5aecad37_3):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_254966681c"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_254966681c, unit_8370d0d48394, unit_c5fed1039dd5
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_254966681c:
        from pcc_npm_zod.units.v4.classic.schemas_9c70400467.functions import part_5 as unit_8370d0d48394
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_254966681c = True
    with state._heap.frame(state, (local_t2p_l1521_01997123cb_0, local_t2p_l1522_212f692a1a_1, local_t2p_l1523_60ece38d42_2, local_t2p_l1524_0d5aecad37_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l1522_212f692a1a_1.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l1524_0d5aecad37_3.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l1521_01997123cb_0.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l1524_0d5aecad37_3.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(0.0)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_12, value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = local_t2p_l1524_0d5aecad37_3.get()
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(1.0)
                _stmt_stack[-1].append(value_18)
                value_19 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_17, value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = unit_8370d0d48394.fn____npm_cache_packages_e149b34141797f1bdf_7d0bcb9949(state, value_6, value_8, value_10, value_15, value_20)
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_2f9fb58e49 = False
def fn____npm_cache_packages_e149b34141797f1bdf_2f9fb58e49(state, local_t2p_l1582_c8f5bd2fef_0, local_t2p_l1583_a645ce4491_1, local_t2p_l1584_dc044e874b_2, local_t2p_l1585_321631bf4c_3, local_t2p_l1586_768e866e13_4):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_2f9fb58e49"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_2f9fb58e49, unit_232313f05355, unit_8bbb157562b1, unit_d79bc5f7d0bd
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_2f9fb58e49:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_2f9fb58e49 = True
    with state._heap.frame(state, (local_t2p_l1582_c8f5bd2fef_0, local_t2p_l1583_a645ce4491_1, local_t2p_l1584_dc044e874b_2, local_t2p_l1585_321631bf4c_3, local_t2p_l1586_768e866e13_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_6 = _Cell("___npm_cache_packages_e149b34141797f1bdf7181e56e30667a353ec3e85b0e7585c78692f24071ee73c11dc3b64aa3dba401bcb276dd83e5ec7b8a5179f47df2182316020c088fd484_package_v4_classic_schemas_js:47576")
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell("pipe")
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(2.0)
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell("function pipe(in_, out) {\n    return new ZodPipe({\n        type: \"pipe\",\n        in: in_,\n        out: out,\n        // ...util.normalizeParams(params),\n    });\n}")
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(True)
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(True)
                _stmt_stack[-1].append(value_11)
                def value_12():
                    def invoke(argument0, argument1, argument2, argument3):
                        return fn____npm_cache_packages_e149b34141797f1bdf_254966681c(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                    def clone():
                        return value_12()
                    return _Function(fn____npm_cache_packages_e149b34141797f1bdf_254966681c, invoke, clone, state._function_code(fn____npm_cache_packages_e149b34141797f1bdf_254966681c), (state, ))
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
                        value_19 = local_t2p_l1585_321631bf4c_3.get()
                        value_20 = _Cell(value_19)
                        value_21 = local_t2p_l1586_768e866e13_4.get()
                        value_22 = _Cell(value_21)
                        value_23 = _Vector([value_20, value_22], 2)
                        local_t2p_l1587_003c71ccc2_23 = _roots.bind(_Cell(value_23))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_25 = _roots.keep(local_t2p_l1587_003c71ccc2_23)
                    value_26 = value_25
                value_27 = _Cell(value_26)
                _stmt_stack[-1].append(value_27)
                value_28 = _Cell("pipe")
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
            try:
                value_31 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _roots.operands[0].append(value_31)
                return value_31
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_090a7e094f = False
def fn____npm_cache_packages_e149b34141797f1bdf_090a7e094f(state, local_t2p_l1592_e56ce52d78_0, local_t2p_l1593_28a1848bf9_1, local_t2p_l1594_3dcc330c67_2, local_t2p_l1595_1da9b876fe_3):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_090a7e094f"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_090a7e094f, unit_8919bab78af2, unit_c5fed1039dd5
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_090a7e094f:
        from pcc_npm_zod.units.v4.classic.schemas_9c70400467.functions import part_7 as unit_8919bab78af2
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_090a7e094f = True
    with state._heap.frame(state, (local_t2p_l1592_e56ce52d78_0, local_t2p_l1593_28a1848bf9_1, local_t2p_l1594_3dcc330c67_2, local_t2p_l1595_1da9b876fe_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l1593_28a1848bf9_1.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l1595_1da9b876fe_3.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l1592_e56ce52d78_0.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l1595_1da9b876fe_3.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(0.0)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_12, value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = unit_8919bab78af2.fn____npm_cache_packages_e149b34141797f1bdf_263813fe25(state, value_6, value_8, value_10, value_15)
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_3e011cac3f = False
def fn____npm_cache_packages_e149b34141797f1bdf_3e011cac3f(state, local_t2p_l1855_109a78123b_0, local_t2p_l1856_7b4f91d086_1, local_t2p_l1857_e754516cbe_2, local_t2p_l1858_9f52d502c9_3, local_t2p_l1859_4515f94886_4, local_t2p_l1860_88df748d5e_5):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_3e011cac3f"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_3e011cac3f, unit_3d0c4d3b503e, unit_5f1acd6a945c, unit_7c32103ba8d2, unit_a3f5c78ce292, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f3e69b8f1871
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_3e011cac3f:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from pcc_npm_zod.units.v4.classic import parse_22b990672e as unit_7c32103ba8d2
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_3e011cac3f = True
    with state._heap.frame(state, (local_t2p_l1855_109a78123b_0, local_t2p_l1856_7b4f91d086_1, local_t2p_l1857_e754516cbe_2, local_t2p_l1858_9f52d502c9_3, local_t2p_l1859_4515f94886_4, local_t2p_l1860_88df748d5e_5,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            try:
                value_7 = local_t2p_l1856_7b4f91d086_1.get()
                local_t2p_l1861_7f3083a11d_7 = value_7
                _roots.scopes[-1].append(local_t2p_l1861_7f3083a11d_7)
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_9 = state.global____npm_cache_packages_e149b34141797f1bdf_86da4499d0.get()
                        _stmt_stack[-1].append(value_9)
                        value_10 = _Cell(value_9)
                        _stmt_stack[-1].append(value_10)
                        value_11 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleGetName_7e1a8f3bbb(state, value_10)
                        _stmt_stack[-1].append(value_11)
                        local_t2p_l1862_6ea945241b_11 = value_11
                        _roots.scopes[-1].append(local_t2p_l1862_6ea945241b_11)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_13 = local_t2p_l1862_6ea945241b_11
                        value_14 = _Cell(value_13)
                        _stmt_stack[-1].append(value_14)
                        value_15 = "decode"
                        value_16 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_15,))
                        _stmt_stack[-1].append(value_16)
                        value_17 = _Cell(value_16)
                        _stmt_stack[-1].append(value_17)
                        value_18 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_14, value_17)
                        _stmt_stack[-1].append(value_18)
                        local_t2p_l1863_e76151f006_18 = value_18
                        _roots.scopes[-1].append(local_t2p_l1863_e76151f006_18)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_20 = local_t2p_l1862_6ea945241b_11
                        value_21 = _Cell(value_20)
                        _stmt_stack[-1].append(value_21)
                        value_22 = local_t2p_l1863_e76151f006_18
                        value_23 = _Cell(value_22)
                        _stmt_stack[-1].append(value_23)
                        value_24 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_21, value_23)
                        _stmt_stack[-1].append(value_24)
                        local_t2p_l1864_a067946e3c_24 = value_24
                        _roots.scopes[-1].append(local_t2p_l1864_a067946e3c_24)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_26 = local_t2p_l1864_a067946e3c_24
                    value_27 = _Cell(value_26)
                    _stmt_stack[-1].append(value_27)
                    value_28 = local_t2p_l1862_6ea945241b_11
                    value_29 = _Cell(value_28)
                    _stmt_stack[-1].append(value_29)
                    value_30 = local_t2p_l1863_e76151f006_18
                    value_31 = _Cell(value_30)
                    _stmt_stack[-1].append(value_31)
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_32 = local_t2p_l1858_9f52d502c9_3.get()
                            _stmt_stack[-1].append(value_32)
                            value_33 = _Cell(value_32)
                            _stmt_stack[-1].append(value_33)
                            value_34 = local_t2p_l1859_4515f94886_4.get()
                            _stmt_stack[-1].append(value_34)
                            value_35 = _Cell(value_34)
                            _stmt_stack[-1].append(value_35)
                            value_36 = local_t2p_l1860_88df748d5e_5.get()
                            _stmt_stack[-1].append(value_36)
                            value_37 = _Cell(value_36)
                            _stmt_stack[-1].append(value_37)
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    value_38 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsObjectNew_20922____a57459e7b5(state)
                                    _stmt_stack[-1].append(value_38)
                                    local_t2p_l1865_3054ec7dc7_38 = value_38
                                    _roots.scopes[-1].append(local_t2p_l1865_3054ec7dc7_38)
                                except (_Return, _Thrown) as _stmt_error:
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
                                    value_40 = local_t2p_l1865_3054ec7dc7_38
                                    value_41 = _Cell(value_40)
                                    _stmt_stack[-1].append(value_41)
                                    value_42 = _Cell("callee")
                                    _stmt_stack[-1].append(value_42)
                                    value_43 = local_t2p_l1861_7f3083a11d_7
                                    value_44 = _Cell(value_43)
                                    _stmt_stack[-1].append(value_44)
                                    value_45 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_41, value_42, value_44)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_46 = local_t2p_l1865_3054ec7dc7_38
                                value_47 = value_46
                            value_48 = _Cell(value_47)
                            _stmt_stack[-1].append(value_48)
                            value_49 = _roots.keep(_Vector([value_33, value_35, value_37, value_48], 4))
                            local_t2p_l1866_e0aae943ee_49 = _roots.bind(_Cell(value_49))
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_51 = _roots.keep(local_t2p_l1866_e0aae943ee_49)
                        value_52 = value_51
                    value_53 = _Cell(value_52)
                    _stmt_stack[-1].append(value_53)
                    value_54 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_27, value_29, value_31, value_53)
                    _stmt_stack[-1].append(value_54)
                    value_55 = value_54
                _roots.operands[0].append(value_55)
                return value_55
            except (_Return, _Thrown) as _stmt_error:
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
                value_56 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _roots.operands[0].append(value_56)
                return value_56
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_95b7901d5b = False
def fn____npm_cache_packages_e149b34141797f1bdf_95b7901d5b(state, local_t2p_l1964_7d83f17a53_0) -> None:
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_95b7901d5b"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_95b7901d5b, unit_a28d0c353178, unit_a35211fef9ef
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_95b7901d5b:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_npm_zod.units.v4.classic.schemas_9c70400467.functions import part_9 as unit_a35211fef9ef
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_95b7901d5b = True
    with state._heap.frame(state, (local_t2p_l1964_7d83f17a53_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_2 = local_t2p_l1964_7d83f17a53_0.get()
                _stmt_stack[-1].append(value_2)
                value_3 = _Cell(value_2)
                _stmt_stack[-1].append(value_3)
                value_4 = local_t2p_l1964_7d83f17a53_0.get()
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell("@t2:async:6080:6086:parameterInput")
                _stmt_stack[-1].append(value_6)
                value_7 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_7238____71252ce387(state, value_5, value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncSetValue_8875____c00cfb70de(state, value_3, value_8)
            except (_Return, _Thrown) as _stmt_error:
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
                value_10 = local_t2p_l1964_7d83f17a53_0.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                def value_12():
                    def invoke(argument0):
                        return unit_a35211fef9ef.fn____npm_cache_packages_e149b34141797f1bdf_91e56b4995(state, _Cell(argument0))
                    def clone():
                        return value_12()
                    return _Function(unit_a35211fef9ef.fn____npm_cache_packages_e149b34141797f1bdf_91e56b4995, invoke, clone, state._function_code(unit_a35211fef9ef.fn____npm_cache_packages_e149b34141797f1bdf_91e56b4995), (state, ))
                value_13 = _roots.keep(value_12())
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_11, value_14)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_7a24cd4f9c = False
def fn____npm_cache_packages_e149b34141797f1bdf_7a24cd4f9c(state, local_t2p_l1971_717629dd55_0) -> None:
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_7a24cd4f9c"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_7a24cd4f9c, unit_a28d0c353178, unit_d79bc5f7d0bd
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_7a24cd4f9c:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_7a24cd4f9c = True
    with state._heap.frame(state, (local_t2p_l1971_717629dd55_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_2 = local_t2p_l1971_717629dd55_0.get()
                _stmt_stack[-1].append(value_2)
                value_3 = _Cell(value_2)
                _stmt_stack[-1].append(value_3)
                value_4 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReturn_13797____5118ba0995(state, value_3, value_5)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_69bb8ca267 = False
def fn____npm_cache_packages_e149b34141797f1bdf_69bb8ca267(state, local_t2p_l1980_83959ea4b5_0) -> None:
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_69bb8ca267"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_69bb8ca267, unit_56e7b1093746, unit_a28d0c353178
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_69bb8ca267:
        from pcc_npm_zod.units.v4.classic.schemas_9c70400467.functions import part_a as unit_56e7b1093746
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_69bb8ca267 = True
    with state._heap.frame(state, (local_t2p_l1980_83959ea4b5_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_2 = local_t2p_l1980_83959ea4b5_0.get()
                _stmt_stack[-1].append(value_2)
                value_3 = _Cell(value_2)
                _stmt_stack[-1].append(value_3)
                value_4 = local_t2p_l1980_83959ea4b5_0.get()
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell("@t2:async:6187:6193:parameterInput")
                _stmt_stack[-1].append(value_6)
                value_7 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_7238____71252ce387(state, value_5, value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncSetValue_8875____c00cfb70de(state, value_3, value_8)
            except (_Return, _Thrown) as _stmt_error:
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
                value_10 = local_t2p_l1980_83959ea4b5_0.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                def value_12():
                    def invoke(argument0):
                        return unit_56e7b1093746.fn____npm_cache_packages_e149b34141797f1bdf_b2fbc24579(state, _Cell(argument0))
                    def clone():
                        return value_12()
                    return _Function(unit_56e7b1093746.fn____npm_cache_packages_e149b34141797f1bdf_b2fbc24579, invoke, clone, state._function_code(unit_56e7b1093746.fn____npm_cache_packages_e149b34141797f1bdf_b2fbc24579), (state, ))
                value_13 = _roots.keep(value_12())
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_11, value_14)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_5273443a44 = False
def fn____npm_cache_packages_e149b34141797f1bdf_5273443a44(state, local_t2p_l1987_b6d538e9cc_0, local_t2p_l1988_484bf9175f_1, local_t2p_l1989_b097d7e915_2, local_t2p_l1990_3d7817d003_3, local_t2p_l1991_c8a5228dd7_4):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_5273443a44"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_5273443a44, unit_1cd8e40752bf, unit_232313f05355, unit_3d0c4d3b503e, unit_5f1acd6a945c, unit_d79bc5f7d0bd
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_5273443a44:
        from pcc_npm_zod.units.v4.core import to_json_schema_2660ebdc59 as unit_1cd8e40752bf
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_5273443a44 = True
    with state._heap.frame(state, (local_t2p_l1987_b6d538e9cc_0, local_t2p_l1988_484bf9175f_1, local_t2p_l1989_b097d7e915_2, local_t2p_l1990_3d7817d003_3, local_t2p_l1991_c8a5228dd7_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_6 = state.global____npm_cache_packages_e149b34141797f1bdf_9f9ee1bdbc.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell("createToJSONSchemaMethod")
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell("createToJSONSchemaMethod")
                _stmt_stack[-1].append(value_9)
                value_10 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleReadImp_0de124bd2a(state, value_7, value_8, value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_14 = local_t2p_l1990_3d7817d003_3.get()
                        _stmt_stack[-1].append(value_14)
                        value_15 = _Cell(value_14)
                        _stmt_stack[-1].append(value_15)
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                value_16 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsObjectNew_20922____a57459e7b5(state)
                                _stmt_stack[-1].append(value_16)
                                local_t2p_l1992_067d0656f1_16 = value_16
                                _roots.scopes[-1].append(local_t2p_l1992_067d0656f1_16)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_18 = local_t2p_l1992_067d0656f1_16
                            value_19 = value_18
                        value_20 = _Cell(value_19)
                        _stmt_stack[-1].append(value_20)
                        value_21 = _roots.keep(_Vector([value_15, value_20], 2))
                        local_t2p_l1993_5c4acc44af_21 = _roots.bind(_Cell(value_21))
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_23 = _roots.keep(local_t2p_l1993_5c4acc44af_21)
                    value_24 = value_23
                value_25 = _Cell(value_24)
                _stmt_stack[-1].append(value_25)
                value_26 = _Cell("createToJSONSchemaMethod")
                _stmt_stack[-1].append(value_26)
                value_27 = _Cell(True)
                _stmt_stack[-1].append(value_27)
                value_28 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_11, value_13, value_25, value_26, value_27)
                _stmt_stack[-1].append(value_28)
                value_29 = _Cell(value_28)
                _stmt_stack[-1].append(value_29)
                value_30 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_30)
                value_31 = _Cell(value_30)
                _stmt_stack[-1].append(value_31)
                with _roots.heap.scope_context:
                    try:
                        value_32 = local_t2p_l1991_c8a5228dd7_4.get()
                        value_33 = _Cell(value_32)
                        value_34 = _Vector([value_33], 1)
                        local_t2p_l1994_71b75ba5a0_34 = _roots.bind(_Cell(value_34))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_36 = _roots.keep(local_t2p_l1994_71b75ba5a0_34)
                    value_37 = value_36
                value_38 = _Cell(value_37)
                _stmt_stack[-1].append(value_38)
                value_39 = _Cell("createToJSONSchemaMethod(...)")
                _stmt_stack[-1].append(value_39)
                value_40 = _Cell(True)
                _stmt_stack[-1].append(value_40)
                value_41 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_29, value_31, value_38, value_39, value_40)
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
            try:
                value_42 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _roots.operands[0].append(value_42)
                return value_42
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_b729cc036d = False
def fn____npm_cache_packages_e149b34141797f1bdf_b729cc036d(state, local_t2p_l2069_8a3b829e20_0, local_t2p_l2070_dfad6d69bb_1, local_t2p_l2071_b6da5a1728_2, local_t2p_l2072_1a51a01082_3):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_b729cc036d"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_b729cc036d, unit_0ff292b212bb, unit_5f1acd6a945c, unit_a3f5c78ce292, unit_ac73ed8aef22, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f3e69b8f1871
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_b729cc036d:
        from pcc_npm_zod.units.v4.core import json_schema_processors_4f9652e92f as unit_0ff292b212bb
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_b729cc036d = True
    with state._heap.frame(state, (local_t2p_l2069_8a3b829e20_0, local_t2p_l2070_dfad6d69bb_1, local_t2p_l2071_b6da5a1728_2, local_t2p_l2072_1a51a01082_3,)) as _roots:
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
                                value_5 = state.global____npm_cache_packages_e149b34141797f1bdf_c7617a175f.get()
                                _stmt_stack[-1].append(value_5)
                                value_6 = _Cell(value_5)
                                _stmt_stack[-1].append(value_6)
                                value_7 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleGetName_7e1a8f3bbb(state, value_6)
                                _stmt_stack[-1].append(value_7)
                                local_t2p_l2073_d9ae32f1cd_7 = value_7
                                _roots.scopes[-1].append(local_t2p_l2073_d9ae32f1cd_7)
                            except (_Return, _Thrown) as _stmt_error:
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
                                value_9 = local_t2p_l2073_d9ae32f1cd_7
                                value_10 = _Cell(value_9)
                                _stmt_stack[-1].append(value_10)
                                value_11 = "aggregateChecks"
                                value_12 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_11,))
                                _stmt_stack[-1].append(value_12)
                                value_13 = _Cell(value_12)
                                _stmt_stack[-1].append(value_13)
                                value_14 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_10, value_13)
                                _stmt_stack[-1].append(value_14)
                                local_t2p_l2074_aa09c032c7_14 = value_14
                                _roots.scopes[-1].append(local_t2p_l2074_aa09c032c7_14)
                            except (_Return, _Thrown) as _stmt_error:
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
                                value_16 = local_t2p_l2073_d9ae32f1cd_7
                                value_17 = _Cell(value_16)
                                _stmt_stack[-1].append(value_17)
                                value_18 = local_t2p_l2074_aa09c032c7_14
                                value_19 = _Cell(value_18)
                                _stmt_stack[-1].append(value_19)
                                value_20 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_17, value_19)
                                _stmt_stack[-1].append(value_20)
                                local_t2p_l2075_a1551d4a7a_20 = value_20
                                _roots.scopes[-1].append(local_t2p_l2075_a1551d4a7a_20)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_22 = local_t2p_l2075_a1551d4a7a_20
                            value_23 = _Cell(value_22)
                            _stmt_stack[-1].append(value_23)
                            value_24 = local_t2p_l2073_d9ae32f1cd_7
                            value_25 = _Cell(value_24)
                            _stmt_stack[-1].append(value_25)
                            value_26 = local_t2p_l2074_aa09c032c7_14
                            value_27 = _Cell(value_26)
                            _stmt_stack[-1].append(value_27)
                            with _roots.heap.scope_context:
                                try:
                                    value_28 = local_t2p_l2072_1a51a01082_3.get()
                                    value_29 = _Cell(value_28)
                                    value_30 = _Vector([value_29], 1)
                                    local_t2p_l2076_9111a9729a_30 = _roots.bind(_Cell(value_30))
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_32 = _roots.keep(local_t2p_l2076_9111a9729a_30)
                                value_33 = value_32
                            value_34 = _Cell(value_33)
                            _stmt_stack[-1].append(value_34)
                            value_35 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_23, value_25, value_27, value_34)
                            _stmt_stack[-1].append(value_35)
                            value_36 = value_35
                        value_37 = _Cell(value_36)
                        _stmt_stack[-1].append(value_37)
                        value_38 = _Cell("minimum")
                        _stmt_stack[-1].append(value_38)
                        value_39 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_37, value_38)
                        _stmt_stack[-1].append(value_39)
                        local_t2p_l2077_098d73c45b_39 = value_39
                        _roots.scopes[-1].append(local_t2p_l2077_098d73c45b_39)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_41 = local_t2p_l2077_098d73c45b_39
                    value_42 = value_41.tag
                    value_43 = value_42 == 0
                    value_44 = value_43
                    if not value_43:
                        value_45 = local_t2p_l2077_098d73c45b_39
                        value_46 = value_45.tag
                        value_47 = value_46 == 1
                        value_44 = value_47
                    if value_44:
                        value_49 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_1
                        _stmt_stack[-1].append(value_49)
                        value_48 = value_49
                    else:
                        value_50 = local_t2p_l2077_098d73c45b_39
                        value_48 = value_50
                    value_51 = _roots.keep(value_48)
                _roots.operands[0].append(value_51)
                return value_51
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_10daa6eb98 = False
def fn____npm_cache_packages_e149b34141797f1bdf_10daa6eb98(state, local_t2p_l2197_874d0bf6f4_0, local_t2p_l2198_0cc618c779_1, local_t2p_l2199_cf8cf7ed6a_2, local_t2p_l2200_6ccf5f0f22_3, local_t2p_l2201_f1a41e2beb_4):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_10daa6eb98"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_10daa6eb98, unit_5f1acd6a945c, unit_7b3fe7ddb961, unit_9afd73769868, unit_a3f5c78ce292, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f3e69b8f1871
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_10daa6eb98:
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_npm_zod.units.v4.classic import checks_5618dc4382 as unit_9afd73769868
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_10daa6eb98 = True
    with state._heap.frame(state, (local_t2p_l2197_874d0bf6f4_0, local_t2p_l2198_0cc618c779_1, local_t2p_l2199_cf8cf7ed6a_2, local_t2p_l2200_6ccf5f0f22_3, local_t2p_l2201_f1a41e2beb_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    try:
                        value_6 = local_t2p_l2200_6ccf5f0f22_3.get()
                        local_t2p_l2202_b1dbdc3107_6 = value_6
                        _roots.scopes[-1].append(local_t2p_l2202_b1dbdc3107_6)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_8 = local_t2p_l2202_b1dbdc3107_6
                        value_9 = _Cell(value_8)
                        _stmt_stack[-1].append(value_9)
                        value_10 = "check"
                        value_11 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_10,))
                        _stmt_stack[-1].append(value_11)
                        value_12 = _Cell(value_11)
                        _stmt_stack[-1].append(value_12)
                        value_13 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_9, value_12)
                        _stmt_stack[-1].append(value_13)
                        local_t2p_l2203_03124d8564_13 = value_13
                        _roots.scopes[-1].append(local_t2p_l2203_03124d8564_13)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_15 = local_t2p_l2202_b1dbdc3107_6
                        value_16 = _Cell(value_15)
                        _stmt_stack[-1].append(value_16)
                        value_17 = local_t2p_l2203_03124d8564_13
                        value_18 = _Cell(value_17)
                        _stmt_stack[-1].append(value_18)
                        value_19 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_16, value_18)
                        _stmt_stack[-1].append(value_19)
                        local_t2p_l2204_b1cee2ea92_19 = value_19
                        _roots.scopes[-1].append(local_t2p_l2204_b1cee2ea92_19)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_21 = local_t2p_l2204_b1cee2ea92_19
                    value_22 = _Cell(value_21)
                    _stmt_stack[-1].append(value_22)
                    value_23 = local_t2p_l2202_b1dbdc3107_6
                    value_24 = _Cell(value_23)
                    _stmt_stack[-1].append(value_24)
                    value_25 = local_t2p_l2203_03124d8564_13
                    value_26 = _Cell(value_25)
                    _stmt_stack[-1].append(value_26)
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    value_27 = state.global____npm_cache_packages_e149b34141797f1bdf_39709d3d23.get()
                                    _stmt_stack[-1].append(value_27)
                                    value_28 = _Cell(value_27)
                                    _stmt_stack[-1].append(value_28)
                                    value_29 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleGetName_7e1a8f3bbb(state, value_28)
                                    _stmt_stack[-1].append(value_29)
                                    local_t2p_l2205_6b8e7f2aa9_29 = value_29
                                    _roots.scopes[-1].append(local_t2p_l2205_6b8e7f2aa9_29)
                                except (_Return, _Thrown) as _stmt_error:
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
                                    value_31 = local_t2p_l2205_6b8e7f2aa9_29
                                    value_32 = _Cell(value_31)
                                    _stmt_stack[-1].append(value_32)
                                    value_33 = "length"
                                    value_34 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_33,))
                                    _stmt_stack[-1].append(value_34)
                                    value_35 = _Cell(value_34)
                                    _stmt_stack[-1].append(value_35)
                                    value_36 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_32, value_35)
                                    _stmt_stack[-1].append(value_36)
                                    local_t2p_l2206_50b2a06aa9_36 = value_36
                                    _roots.scopes[-1].append(local_t2p_l2206_50b2a06aa9_36)
                                except (_Return, _Thrown) as _stmt_error:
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
                                    value_38 = local_t2p_l2205_6b8e7f2aa9_29
                                    value_39 = _Cell(value_38)
                                    _stmt_stack[-1].append(value_39)
                                    value_40 = local_t2p_l2206_50b2a06aa9_36
                                    value_41 = _Cell(value_40)
                                    _stmt_stack[-1].append(value_41)
                                    value_42 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_39, value_41)
                                    _stmt_stack[-1].append(value_42)
                                    local_t2p_l2207_7e6b794f58_42 = value_42
                                    _roots.scopes[-1].append(local_t2p_l2207_7e6b794f58_42)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_44 = local_t2p_l2207_7e6b794f58_42
                                value_45 = _Cell(value_44)
                                _stmt_stack[-1].append(value_45)
                                value_46 = local_t2p_l2205_6b8e7f2aa9_29
                                value_47 = _Cell(value_46)
                                _stmt_stack[-1].append(value_47)
                                value_48 = local_t2p_l2206_50b2a06aa9_36
                                value_49 = _Cell(value_48)
                                _stmt_stack[-1].append(value_49)
                                with _roots.heap.scope_context:
                                    try:
                                        value_50 = _Vector([], 0)
                                        local_t2p_l2208_2e513eded3_50 = _roots.bind(_Cell(value_50))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    _stmt_stack.append([])
                                    try:
                                        value_52 = _roots.keep(local_t2p_l2208_2e513eded3_50)
                                        value_53 = _Cell(value_52)
                                        _stmt_stack[-1].append(value_53)
                                        value_54 = local_t2p_l2201_f1a41e2beb_4.get()
                                        _stmt_stack[-1].append(value_54)
                                        value_55 = _Cell(value_54)
                                        _stmt_stack[-1].append(value_55)
                                        value_56 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsSpreadInto_288579____b1ff4e4db0(state, value_53, value_55)
                                    except (_Return, _Thrown) as _stmt_error:
                                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                            _stmt_stack[-2].append(_stmt_error.value)
                                        raise
                                    finally:
                                        _stmt_stack.pop()
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_57 = _roots.keep(local_t2p_l2208_2e513eded3_50)
                                    value_58 = value_57
                                value_59 = _Cell(value_58)
                                _stmt_stack[-1].append(value_59)
                                value_60 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_45, value_47, value_49, value_59)
                                _stmt_stack[-1].append(value_60)
                                value_61 = value_60
                            value_62 = _Cell(value_61)
                            _stmt_stack[-1].append(value_62)
                            value_63 = _roots.keep(_Vector([value_62], 1))
                            local_t2p_l2209_153e489c1a_63 = _roots.bind(_Cell(value_63))
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_65 = _roots.keep(local_t2p_l2209_153e489c1a_63)
                        value_66 = value_65
                    value_67 = _Cell(value_66)
                    _stmt_stack[-1].append(value_67)
                    value_68 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_22, value_24, value_26, value_67)
                    _stmt_stack[-1].append(value_68)
                    value_69 = value_68
                _roots.operands[0].append(value_69)
                return value_69
            except (_Return, _Thrown) as _stmt_error:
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
                value_70 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _roots.operands[0].append(value_70)
                return value_70
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_19276ee655 = False
def fn____npm_cache_packages_e149b34141797f1bdf_19276ee655(state, local_t2p_l2465_780bb27ad6_0, local_t2p_l2466_3e6af022c2_1, local_t2p_l2467_37015ba4b4_2, local_t2p_l2468_49bea95f7b_3, local_t2p_l2469_0abe71dbcf_4):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_19276ee655"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_19276ee655, unit_00eb3e0eb282, unit_5f1acd6a945c, unit_6b5c5ea96b87, unit_a3f5c78ce292, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f3e69b8f1871, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_19276ee655:
        from pcc_npm_zod.units.v4.classic import schemas_9c70400467 as unit_00eb3e0eb282
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from pcc_npm_zod.units.v4.core import index_0c60495e46 as unit_6b5c5ea96b87
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_19276ee655 = True
    with state._heap.frame(state, (local_t2p_l2465_780bb27ad6_0, local_t2p_l2466_3e6af022c2_1, local_t2p_l2467_37015ba4b4_2, local_t2p_l2468_49bea95f7b_3, local_t2p_l2469_0abe71dbcf_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    try:
                        value_6 = local_t2p_l2468_49bea95f7b_3.get()
                        local_t2p_l2470_7d04291b05_6 = value_6
                        _roots.scopes[-1].append(local_t2p_l2470_7d04291b05_6)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_8 = local_t2p_l2470_7d04291b05_6
                        value_9 = _Cell(value_8)
                        _stmt_stack[-1].append(value_9)
                        value_10 = "check"
                        value_11 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_10,))
                        _stmt_stack[-1].append(value_11)
                        value_12 = _Cell(value_11)
                        _stmt_stack[-1].append(value_12)
                        value_13 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_9, value_12)
                        _stmt_stack[-1].append(value_13)
                        local_t2p_l2471_eb2834472f_13 = value_13
                        _roots.scopes[-1].append(local_t2p_l2471_eb2834472f_13)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_15 = local_t2p_l2470_7d04291b05_6
                        value_16 = _Cell(value_15)
                        _stmt_stack[-1].append(value_16)
                        value_17 = local_t2p_l2471_eb2834472f_13
                        value_18 = _Cell(value_17)
                        _stmt_stack[-1].append(value_18)
                        value_19 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_16, value_18)
                        _stmt_stack[-1].append(value_19)
                        local_t2p_l2472_1dd63f55ca_19 = value_19
                        _roots.scopes[-1].append(local_t2p_l2472_1dd63f55ca_19)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_21 = local_t2p_l2472_1dd63f55ca_19
                    value_22 = _Cell(value_21)
                    _stmt_stack[-1].append(value_22)
                    value_23 = local_t2p_l2470_7d04291b05_6
                    value_24 = _Cell(value_23)
                    _stmt_stack[-1].append(value_24)
                    value_25 = local_t2p_l2471_eb2834472f_13
                    value_26 = _Cell(value_25)
                    _stmt_stack[-1].append(value_26)
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    value_27 = state.global____npm_cache_packages_e149b34141797f1bdf_add16e8266.get()
                                    _stmt_stack[-1].append(value_27)
                                    value_28 = _Cell(value_27)
                                    _stmt_stack[-1].append(value_28)
                                    value_29 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleGetName_7e1a8f3bbb(state, value_28)
                                    _stmt_stack[-1].append(value_29)
                                    local_t2p_l2473_648257109e_29 = value_29
                                    _roots.scopes[-1].append(local_t2p_l2473_648257109e_29)
                                except (_Return, _Thrown) as _stmt_error:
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
                                    value_31 = local_t2p_l2473_648257109e_29
                                    value_32 = _Cell(value_31)
                                    _stmt_stack[-1].append(value_32)
                                    value_33 = "_uuidv4"
                                    value_34 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_33,))
                                    _stmt_stack[-1].append(value_34)
                                    value_35 = _Cell(value_34)
                                    _stmt_stack[-1].append(value_35)
                                    value_36 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_32, value_35)
                                    _stmt_stack[-1].append(value_36)
                                    local_t2p_l2474_9d82f96cae_36 = value_36
                                    _roots.scopes[-1].append(local_t2p_l2474_9d82f96cae_36)
                                except (_Return, _Thrown) as _stmt_error:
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
                                    value_38 = local_t2p_l2473_648257109e_29
                                    value_39 = _Cell(value_38)
                                    _stmt_stack[-1].append(value_39)
                                    value_40 = local_t2p_l2474_9d82f96cae_36
                                    value_41 = _Cell(value_40)
                                    _stmt_stack[-1].append(value_41)
                                    value_42 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_39, value_41)
                                    _stmt_stack[-1].append(value_42)
                                    local_t2p_l2475_4c16e8c6e2_42 = value_42
                                    _roots.scopes[-1].append(local_t2p_l2475_4c16e8c6e2_42)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_44 = local_t2p_l2475_4c16e8c6e2_42
                                value_45 = _Cell(value_44)
                                _stmt_stack[-1].append(value_45)
                                value_46 = local_t2p_l2473_648257109e_29
                                value_47 = _Cell(value_46)
                                _stmt_stack[-1].append(value_47)
                                value_48 = local_t2p_l2474_9d82f96cae_36
                                value_49 = _Cell(value_48)
                                _stmt_stack[-1].append(value_49)
                                with _roots.heap.scope_context:
                                    _stmt_stack.append([])
                                    try:
                                        value_50 = state.global____npm_cache_packages_e149b34141797f1bdf_12e5019e37.get()
                                        _stmt_stack[-1].append(value_50)
                                        value_51 = _Cell(value_50)
                                        _stmt_stack[-1].append(value_51)
                                        value_52 = _Cell("ZodUUID")
                                        _stmt_stack[-1].append(value_52)
                                        value_53 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_51, value_52)
                                        _stmt_stack[-1].append(value_53)
                                        value_54 = _Cell(value_53)
                                        _stmt_stack[-1].append(value_54)
                                        value_55 = local_t2p_l2469_0abe71dbcf_4.get()
                                        _stmt_stack[-1].append(value_55)
                                        value_56 = _Cell(value_55)
                                        _stmt_stack[-1].append(value_56)
                                        value_57 = _roots.keep(_Vector([value_54, value_56], 2))
                                        local_t2p_l2476_09940a1f15_57 = _roots.bind(_Cell(value_57))
                                    except (_Return, _Thrown) as _stmt_error:
                                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                            _stmt_stack[-2].append(_stmt_error.value)
                                        raise
                                    finally:
                                        _stmt_stack.pop()
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_59 = _roots.keep(local_t2p_l2476_09940a1f15_57)
                                    value_60 = value_59
                                value_61 = _Cell(value_60)
                                _stmt_stack[-1].append(value_61)
                                value_62 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_45, value_47, value_49, value_61)
                                _stmt_stack[-1].append(value_62)
                                value_63 = value_62
                            value_64 = _Cell(value_63)
                            _stmt_stack[-1].append(value_64)
                            value_65 = _roots.keep(_Vector([value_64], 1))
                            local_t2p_l2477_e40d9d8c69_65 = _roots.bind(_Cell(value_65))
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_67 = _roots.keep(local_t2p_l2477_e40d9d8c69_65)
                        value_68 = value_67
                    value_69 = _Cell(value_68)
                    _stmt_stack[-1].append(value_69)
                    value_70 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_22, value_24, value_26, value_69)
                    _stmt_stack[-1].append(value_70)
                    value_71 = value_70
                _roots.operands[0].append(value_71)
                return value_71
            except (_Return, _Thrown) as _stmt_error:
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
                value_72 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _roots.operands[0].append(value_72)
                return value_72
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_19cd595c9a = False
def fn____npm_cache_packages_e149b34141797f1bdf_19cd595c9a(state, local_t2p_l2716_054f26c0c1_0, local_t2p_l2717_54581630c9_1, local_t2p_l2718_f163cd2b53_2, local_t2p_l2719_2e5d3ec7e6_3):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_19cd595c9a"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_19cd595c9a, unit_56e7b1093746, unit_c5fed1039dd5
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_19cd595c9a:
        from pcc_npm_zod.units.v4.classic.schemas_9c70400467.functions import part_a as unit_56e7b1093746
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_19cd595c9a = True
    with state._heap.frame(state, (local_t2p_l2716_054f26c0c1_0, local_t2p_l2717_54581630c9_1, local_t2p_l2718_f163cd2b53_2, local_t2p_l2719_2e5d3ec7e6_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l2719_2e5d3ec7e6_3.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l2716_054f26c0c1_0.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l2717_54581630c9_1.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l2718_f163cd2b53_2.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = local_t2p_l2719_2e5d3ec7e6_3.get()
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(0.0)
                _stmt_stack[-1].append(value_15)
                value_16 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_14, value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = unit_56e7b1093746.fn____npm_cache_packages_e149b34141797f1bdf_4ff451edf4(state, value_6, value_8, value_10, value_12, value_17)
                _stmt_stack[-1].append(value_18)
                _roots.operands[0].append(value_18)
                return value_18
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_963e919f10 = False
def fn____npm_cache_packages_e149b34141797f1bdf_963e919f10(state, local_t2p_l2750_14e7bdb24f_0, local_t2p_l2751_aff6bbbb2e_1, local_t2p_l2752_685f9fc9f1_2, local_t2p_l2753_88e58148f8_3):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_963e919f10"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_963e919f10, unit_56e7b1093746, unit_c5fed1039dd5
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_963e919f10:
        from pcc_npm_zod.units.v4.classic.schemas_9c70400467.functions import part_a as unit_56e7b1093746
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_963e919f10 = True
    with state._heap.frame(state, (local_t2p_l2750_14e7bdb24f_0, local_t2p_l2751_aff6bbbb2e_1, local_t2p_l2752_685f9fc9f1_2, local_t2p_l2753_88e58148f8_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l2753_88e58148f8_3.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l2750_14e7bdb24f_0.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l2751_aff6bbbb2e_1.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l2752_685f9fc9f1_2.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = local_t2p_l2753_88e58148f8_3.get()
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(0.0)
                _stmt_stack[-1].append(value_15)
                value_16 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_14, value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = unit_56e7b1093746.fn____npm_cache_packages_e149b34141797f1bdf_46b0f8cd7b(state, value_6, value_8, value_10, value_12, value_17)
                _stmt_stack[-1].append(value_18)
                _roots.operands[0].append(value_18)
                return value_18
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_0094f142a1 = False
def fn____npm_cache_packages_e149b34141797f1bdf_0094f142a1(state, local_t2p_l2767_ae24c9406f_0, local_t2p_l2768_93acb6b521_1, local_t2p_l2769_022f3063b1_2, local_t2p_l2770_a2500dc49a_3):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_0094f142a1"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_0094f142a1, unit_a5207ceb8459, unit_c5fed1039dd5
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_0094f142a1:
        from pcc_npm_zod.units.v4.classic.schemas_9c70400467.functions import part_e as unit_a5207ceb8459
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_0094f142a1 = True
    with state._heap.frame(state, (local_t2p_l2767_ae24c9406f_0, local_t2p_l2768_93acb6b521_1, local_t2p_l2769_022f3063b1_2, local_t2p_l2770_a2500dc49a_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l2770_a2500dc49a_3.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l2767_ae24c9406f_0.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l2768_93acb6b521_1.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l2769_022f3063b1_2.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = local_t2p_l2770_a2500dc49a_3.get()
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(0.0)
                _stmt_stack[-1].append(value_15)
                value_16 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_14, value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = unit_a5207ceb8459.fn____npm_cache_packages_e149b34141797f1bdf_5e1ddb8c52(state, value_6, value_8, value_10, value_12, value_17)
                _stmt_stack[-1].append(value_18)
                _roots.operands[0].append(value_18)
                return value_18
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_aa963e5826 = False
def fn____npm_cache_packages_e149b34141797f1bdf_aa963e5826(state, local_t2p_l2937_830ad60c4b_0, local_t2p_l2938_2c4543433e_1, local_t2p_l2939_cce6236fbd_2, local_t2p_l2940_0287974719_3):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_aa963e5826"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_aa963e5826, unit_2e7fff15e28b, unit_c5fed1039dd5
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_aa963e5826:
        from pcc_npm_zod.units.v4.classic.schemas_9c70400467.functions import part_8 as unit_2e7fff15e28b
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_aa963e5826 = True
    with state._heap.frame(state, (local_t2p_l2937_830ad60c4b_0, local_t2p_l2938_2c4543433e_1, local_t2p_l2939_cce6236fbd_2, local_t2p_l2940_0287974719_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l2940_0287974719_3.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l2937_830ad60c4b_0.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l2938_2c4543433e_1.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l2940_0287974719_3.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(0.0)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_12, value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = local_t2p_l2940_0287974719_3.get()
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(1.0)
                _stmt_stack[-1].append(value_18)
                value_19 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_17, value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = unit_2e7fff15e28b.fn____npm_cache_packages_e149b34141797f1bdf_d0ddd6b7a8(state, value_6, value_8, value_10, value_15, value_20)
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_4edf843737 = False
def fn____npm_cache_packages_e149b34141797f1bdf_4edf843737(state, local_t2p_l2958_1aef39de95_0, local_t2p_l2959_8b3942af24_1, local_t2p_l2960_92b5eae8dd_2, local_t2p_l2961_d12fe6e4bb_3, local_t2p_l2962_c6d30f3e06_4):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_4edf843737"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_4edf843737, unit_00eb3e0eb282, unit_5f1acd6a945c, unit_6b5c5ea96b87, unit_a3f5c78ce292, unit_ac73ed8aef22, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f3e69b8f1871, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_4edf843737:
        from pcc_npm_zod.units.v4.classic import schemas_9c70400467 as unit_00eb3e0eb282
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from pcc_npm_zod.units.v4.core import index_0c60495e46 as unit_6b5c5ea96b87
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_4edf843737 = True
    with state._heap.frame(state, (local_t2p_l2958_1aef39de95_0, local_t2p_l2959_8b3942af24_1, local_t2p_l2960_92b5eae8dd_2, local_t2p_l2961_d12fe6e4bb_3, local_t2p_l2962_c6d30f3e06_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_6 = state.global____npm_cache_packages_e149b34141797f1bdf_add16e8266.get()
                        _stmt_stack[-1].append(value_6)
                        value_7 = _Cell(value_6)
                        _stmt_stack[-1].append(value_7)
                        value_8 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleGetName_7e1a8f3bbb(state, value_7)
                        _stmt_stack[-1].append(value_8)
                        value_9 = _Cell(value_8)
                        _stmt_stack[-1].append(value_9)
                        value_10 = _Cell("$ZodEmoji")
                        _stmt_stack[-1].append(value_10)
                        value_11 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_9, value_10)
                        _stmt_stack[-1].append(value_11)
                        local_t2p_l2963_2048be8036_11 = value_11
                        _roots.scopes[-1].append(local_t2p_l2963_2048be8036_11)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_13 = local_t2p_l2963_2048be8036_11
                        value_14 = _Cell(value_13)
                        _stmt_stack[-1].append(value_14)
                        value_15 = "init"
                        value_16 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_15,))
                        _stmt_stack[-1].append(value_16)
                        value_17 = _Cell(value_16)
                        _stmt_stack[-1].append(value_17)
                        value_18 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_14, value_17)
                        _stmt_stack[-1].append(value_18)
                        local_t2p_l2964_14861fe307_18 = value_18
                        _roots.scopes[-1].append(local_t2p_l2964_14861fe307_18)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_20 = local_t2p_l2963_2048be8036_11
                        value_21 = _Cell(value_20)
                        _stmt_stack[-1].append(value_21)
                        value_22 = local_t2p_l2964_14861fe307_18
                        value_23 = _Cell(value_22)
                        _stmt_stack[-1].append(value_23)
                        value_24 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_21, value_23)
                        _stmt_stack[-1].append(value_24)
                        local_t2p_l2965_732eec0d1f_24 = value_24
                        _roots.scopes[-1].append(local_t2p_l2965_732eec0d1f_24)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_26 = local_t2p_l2965_732eec0d1f_24
                    value_27 = _Cell(value_26)
                    _stmt_stack[-1].append(value_27)
                    value_28 = local_t2p_l2963_2048be8036_11
                    value_29 = _Cell(value_28)
                    _stmt_stack[-1].append(value_29)
                    value_30 = local_t2p_l2964_14861fe307_18
                    value_31 = _Cell(value_30)
                    _stmt_stack[-1].append(value_31)
                    with _roots.heap.scope_context:
                        try:
                            value_32 = local_t2p_l2961_d12fe6e4bb_3.get()
                            value_33 = _Cell(value_32)
                            value_34 = local_t2p_l2962_c6d30f3e06_4.get()
                            value_35 = _Cell(value_34)
                            value_36 = _Vector([value_33, value_35], 2)
                            local_t2p_l2966_87a1a1fcc1_36 = _roots.bind(_Cell(value_36))
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_38 = _roots.keep(local_t2p_l2966_87a1a1fcc1_36)
                        value_39 = value_38
                    value_40 = _Cell(value_39)
                    _stmt_stack[-1].append(value_40)
                    value_41 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_27, value_29, value_31, value_40)
                    _stmt_stack[-1].append(value_41)
                    value_42 = value_41
            except (_Return, _Thrown) as _stmt_error:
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
                        value_43 = state.global____npm_cache_packages_e149b34141797f1bdf_587fba413f.get()
                        _stmt_stack[-1].append(value_43)
                        value_44 = _Cell(value_43)
                        _stmt_stack[-1].append(value_44)
                        value_45 = _Cell("ZodStringFormat")
                        _stmt_stack[-1].append(value_45)
                        value_46 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_44, value_45)
                        _stmt_stack[-1].append(value_46)
                        local_t2p_l2967_7e3f89cce7_46 = value_46
                        _roots.scopes[-1].append(local_t2p_l2967_7e3f89cce7_46)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_48 = local_t2p_l2967_7e3f89cce7_46
                        value_49 = _Cell(value_48)
                        _stmt_stack[-1].append(value_49)
                        value_50 = "init"
                        value_51 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_50,))
                        _stmt_stack[-1].append(value_51)
                        value_52 = _Cell(value_51)
                        _stmt_stack[-1].append(value_52)
                        value_53 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_49, value_52)
                        _stmt_stack[-1].append(value_53)
                        local_t2p_l2968_14d9bf9c0d_53 = value_53
                        _roots.scopes[-1].append(local_t2p_l2968_14d9bf9c0d_53)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_55 = local_t2p_l2967_7e3f89cce7_46
                        value_56 = _Cell(value_55)
                        _stmt_stack[-1].append(value_56)
                        value_57 = local_t2p_l2968_14d9bf9c0d_53
                        value_58 = _Cell(value_57)
                        _stmt_stack[-1].append(value_58)
                        value_59 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_56, value_58)
                        _stmt_stack[-1].append(value_59)
                        local_t2p_l2969_b7268b6272_59 = value_59
                        _roots.scopes[-1].append(local_t2p_l2969_b7268b6272_59)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_61 = local_t2p_l2969_b7268b6272_59
                    value_62 = _Cell(value_61)
                    _stmt_stack[-1].append(value_62)
                    value_63 = local_t2p_l2967_7e3f89cce7_46
                    value_64 = _Cell(value_63)
                    _stmt_stack[-1].append(value_64)
                    value_65 = local_t2p_l2968_14d9bf9c0d_53
                    value_66 = _Cell(value_65)
                    _stmt_stack[-1].append(value_66)
                    with _roots.heap.scope_context:
                        try:
                            value_67 = local_t2p_l2961_d12fe6e4bb_3.get()
                            value_68 = _Cell(value_67)
                            value_69 = local_t2p_l2962_c6d30f3e06_4.get()
                            value_70 = _Cell(value_69)
                            value_71 = _Vector([value_68, value_70], 2)
                            local_t2p_l2970_da61af7284_71 = _roots.bind(_Cell(value_71))
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_73 = _roots.keep(local_t2p_l2970_da61af7284_71)
                        value_74 = value_73
                    value_75 = _Cell(value_74)
                    _stmt_stack[-1].append(value_75)
                    value_76 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_62, value_64, value_66, value_75)
                    _stmt_stack[-1].append(value_76)
                    value_77 = value_76
            except (_Return, _Thrown) as _stmt_error:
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
                value_78 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _roots.operands[0].append(value_78)
                return value_78
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_01bf9afbc6 = False
def fn____npm_cache_packages_e149b34141797f1bdf_01bf9afbc6(state, local_t2p_l3005_9c00d9758b_0, local_t2p_l3006_1fb9c51a75_1, local_t2p_l3007_ea8d16d77c_2, local_t2p_l3008_50fe057c14_3):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_01bf9afbc6"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_01bf9afbc6, unit_c5fed1039dd5, unit_e53d153a4575
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_01bf9afbc6:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_npm_zod.units.v4.classic.schemas_9c70400467.functions import part_b as unit_e53d153a4575
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_01bf9afbc6 = True
    with state._heap.frame(state, (local_t2p_l3005_9c00d9758b_0, local_t2p_l3006_1fb9c51a75_1, local_t2p_l3007_ea8d16d77c_2, local_t2p_l3008_50fe057c14_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l3008_50fe057c14_3.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l3005_9c00d9758b_0.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l3006_1fb9c51a75_1.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l3008_50fe057c14_3.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(0.0)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_12, value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = local_t2p_l3008_50fe057c14_3.get()
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(1.0)
                _stmt_stack[-1].append(value_18)
                value_19 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_17, value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = unit_e53d153a4575.fn____npm_cache_packages_e149b34141797f1bdf_9af91c5451(state, value_6, value_8, value_10, value_15, value_20)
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_addefdced0 = False
def fn____npm_cache_packages_e149b34141797f1bdf_addefdced0(state, local_t2p_l3549_ce3a1af4fc_0, local_t2p_l3550_609913fe4d_1, local_t2p_l3551_4f9f5f909a_2, local_t2p_l3552_4dad09ffde_3):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_addefdced0"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_addefdced0, unit_b340f7e42b41, unit_c5fed1039dd5
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_addefdced0:
        from pcc_npm_zod.units.v4.classic.schemas_9c70400467.functions import part_f as unit_b340f7e42b41
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_addefdced0 = True
    with state._heap.frame(state, (local_t2p_l3549_ce3a1af4fc_0, local_t2p_l3550_609913fe4d_1, local_t2p_l3551_4f9f5f909a_2, local_t2p_l3552_4dad09ffde_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l3552_4dad09ffde_3.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l3549_ce3a1af4fc_0.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l3550_609913fe4d_1.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l3551_4f9f5f909a_2.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = local_t2p_l3552_4dad09ffde_3.get()
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(0.0)
                _stmt_stack[-1].append(value_15)
                value_16 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_14, value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = unit_b340f7e42b41.fn____npm_cache_packages_e149b34141797f1bdf_4f17faef4e(state, value_6, value_8, value_10, value_12, value_17)
                _stmt_stack[-1].append(value_18)
                _roots.operands[0].append(value_18)
                return value_18
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_3c21f5ed2d = False
def fn____npm_cache_packages_e149b34141797f1bdf_3c21f5ed2d(state, local_t2p_l4038_ef8d4a3a99_0, local_t2p_l4039_d88dae1636_1, local_t2p_l4040_4a9909cdee_2, local_t2p_l4041_0ab93b487e_3, local_t2p_l4042_2cf130ce05_4):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_3c21f5ed2d"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_3c21f5ed2d, unit_c2860a9a99e2, unit_c5fed1039dd5
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_3c21f5ed2d:
        from pcc_npm_zod.units.v4.classic.schemas_9c70400467.functions import part_1 as unit_c2860a9a99e2
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_3c21f5ed2d = True
    with state._heap.frame(state, (local_t2p_l4038_ef8d4a3a99_0, local_t2p_l4039_d88dae1636_1, local_t2p_l4040_4a9909cdee_2, local_t2p_l4041_0ab93b487e_3, local_t2p_l4042_2cf130ce05_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_6 = local_t2p_l4038_ef8d4a3a99_0.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = local_t2p_l4042_2cf130ce05_4.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = local_t2p_l4039_d88dae1636_1.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = local_t2p_l4040_4a9909cdee_2.get()
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = local_t2p_l4042_2cf130ce05_4.get()
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(0.0)
                _stmt_stack[-1].append(value_16)
                value_17 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_15, value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = local_t2p_l4042_2cf130ce05_4.get()
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell(1.0)
                _stmt_stack[-1].append(value_21)
                value_22 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_20, value_21)
                _stmt_stack[-1].append(value_22)
                value_23 = _Cell(value_22)
                _stmt_stack[-1].append(value_23)
                value_24 = local_t2p_l4042_2cf130ce05_4.get()
                _stmt_stack[-1].append(value_24)
                value_25 = _Cell(value_24)
                _stmt_stack[-1].append(value_25)
                value_26 = _Cell(2.0)
                _stmt_stack[-1].append(value_26)
                value_27 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_25, value_26)
                _stmt_stack[-1].append(value_27)
                value_28 = _Cell(value_27)
                _stmt_stack[-1].append(value_28)
                value_29 = unit_c2860a9a99e2.fn____npm_cache_packages_e149b34141797f1bdf_431fc063d8(state, value_7, value_9, value_11, value_13, value_18, value_23, value_28)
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_1793c631c1 = False
def fn____npm_cache_packages_e149b34141797f1bdf_1793c631c1(state, local_t2p_l4115_3b35d9eb44_0, local_t2p_l4116_074f872b18_1, local_t2p_l4117_3188006b9f_2, local_t2p_l4118_82e8a6ae5a_3, local_t2p_l4119_433d2e3278_4):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_1793c631c1"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_1793c631c1, unit_00eb3e0eb282, unit_0afbff367454, unit_4d89f1d7a209, unit_5f1acd6a945c, unit_6b5c5ea96b87, unit_7b3fe7ddb961, unit_a3f5c78ce292, unit_ac73ed8aef22, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f3e69b8f1871, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_1793c631c1:
        from pcc_npm_zod.units.v4.classic import schemas_9c70400467 as unit_00eb3e0eb282
        from pcc_npm_zod.units.v4.classic.schemas_9c70400467.functions import part_4 as unit_0afbff367454
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from pcc_npm_zod.units.v4.core import index_0c60495e46 as unit_6b5c5ea96b87
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_1793c631c1 = True
    with state._heap.frame(state, (local_t2p_l4115_3b35d9eb44_0, local_t2p_l4116_074f872b18_1, local_t2p_l4117_3188006b9f_2, local_t2p_l4118_82e8a6ae5a_3, local_t2p_l4119_433d2e3278_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_6 = state.global____npm_cache_packages_e149b34141797f1bdf_add16e8266.get()
                        _stmt_stack[-1].append(value_6)
                        value_7 = _Cell(value_6)
                        _stmt_stack[-1].append(value_7)
                        value_8 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleGetName_7e1a8f3bbb(state, value_7)
                        _stmt_stack[-1].append(value_8)
                        value_9 = _Cell(value_8)
                        _stmt_stack[-1].append(value_9)
                        value_10 = _Cell("$ZodAny")
                        _stmt_stack[-1].append(value_10)
                        value_11 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_9, value_10)
                        _stmt_stack[-1].append(value_11)
                        local_t2p_l4120_7a046de6a2_11 = value_11
                        _roots.scopes[-1].append(local_t2p_l4120_7a046de6a2_11)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_13 = local_t2p_l4120_7a046de6a2_11
                        value_14 = _Cell(value_13)
                        _stmt_stack[-1].append(value_14)
                        value_15 = "init"
                        value_16 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_15,))
                        _stmt_stack[-1].append(value_16)
                        value_17 = _Cell(value_16)
                        _stmt_stack[-1].append(value_17)
                        value_18 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_14, value_17)
                        _stmt_stack[-1].append(value_18)
                        local_t2p_l4121_d223039a50_18 = value_18
                        _roots.scopes[-1].append(local_t2p_l4121_d223039a50_18)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_20 = local_t2p_l4120_7a046de6a2_11
                        value_21 = _Cell(value_20)
                        _stmt_stack[-1].append(value_21)
                        value_22 = local_t2p_l4121_d223039a50_18
                        value_23 = _Cell(value_22)
                        _stmt_stack[-1].append(value_23)
                        value_24 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_21, value_23)
                        _stmt_stack[-1].append(value_24)
                        local_t2p_l4122_5101f5d3d0_24 = value_24
                        _roots.scopes[-1].append(local_t2p_l4122_5101f5d3d0_24)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_26 = local_t2p_l4122_5101f5d3d0_24
                    value_27 = _Cell(value_26)
                    _stmt_stack[-1].append(value_27)
                    value_28 = local_t2p_l4120_7a046de6a2_11
                    value_29 = _Cell(value_28)
                    _stmt_stack[-1].append(value_29)
                    value_30 = local_t2p_l4121_d223039a50_18
                    value_31 = _Cell(value_30)
                    _stmt_stack[-1].append(value_31)
                    with _roots.heap.scope_context:
                        try:
                            value_32 = local_t2p_l4118_82e8a6ae5a_3.get()
                            value_33 = _Cell(value_32)
                            value_34 = local_t2p_l4119_433d2e3278_4.get()
                            value_35 = _Cell(value_34)
                            value_36 = _Vector([value_33, value_35], 2)
                            local_t2p_l4123_e08087cbf6_36 = _roots.bind(_Cell(value_36))
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_38 = _roots.keep(local_t2p_l4123_e08087cbf6_36)
                        value_39 = value_38
                    value_40 = _Cell(value_39)
                    _stmt_stack[-1].append(value_40)
                    value_41 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_27, value_29, value_31, value_40)
                    _stmt_stack[-1].append(value_41)
                    value_42 = value_41
            except (_Return, _Thrown) as _stmt_error:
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
                        value_43 = state.global____npm_cache_packages_e149b34141797f1bdf_f96d644f6b.get()
                        _stmt_stack[-1].append(value_43)
                        value_44 = _Cell(value_43)
                        _stmt_stack[-1].append(value_44)
                        value_45 = _Cell("ZodType")
                        _stmt_stack[-1].append(value_45)
                        value_46 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_44, value_45)
                        _stmt_stack[-1].append(value_46)
                        local_t2p_l4124_75a8497273_46 = value_46
                        _roots.scopes[-1].append(local_t2p_l4124_75a8497273_46)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_48 = local_t2p_l4124_75a8497273_46
                        value_49 = _Cell(value_48)
                        _stmt_stack[-1].append(value_49)
                        value_50 = "init"
                        value_51 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_50,))
                        _stmt_stack[-1].append(value_51)
                        value_52 = _Cell(value_51)
                        _stmt_stack[-1].append(value_52)
                        value_53 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_49, value_52)
                        _stmt_stack[-1].append(value_53)
                        local_t2p_l4125_91372ee6be_53 = value_53
                        _roots.scopes[-1].append(local_t2p_l4125_91372ee6be_53)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_55 = local_t2p_l4124_75a8497273_46
                        value_56 = _Cell(value_55)
                        _stmt_stack[-1].append(value_56)
                        value_57 = local_t2p_l4125_91372ee6be_53
                        value_58 = _Cell(value_57)
                        _stmt_stack[-1].append(value_58)
                        value_59 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_56, value_58)
                        _stmt_stack[-1].append(value_59)
                        local_t2p_l4126_930318b9f3_59 = value_59
                        _roots.scopes[-1].append(local_t2p_l4126_930318b9f3_59)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_61 = local_t2p_l4126_930318b9f3_59
                    value_62 = _Cell(value_61)
                    _stmt_stack[-1].append(value_62)
                    value_63 = local_t2p_l4124_75a8497273_46
                    value_64 = _Cell(value_63)
                    _stmt_stack[-1].append(value_64)
                    value_65 = local_t2p_l4125_91372ee6be_53
                    value_66 = _Cell(value_65)
                    _stmt_stack[-1].append(value_66)
                    with _roots.heap.scope_context:
                        try:
                            value_67 = local_t2p_l4118_82e8a6ae5a_3.get()
                            value_68 = _Cell(value_67)
                            value_69 = local_t2p_l4119_433d2e3278_4.get()
                            value_70 = _Cell(value_69)
                            value_71 = _Vector([value_68, value_70], 2)
                            local_t2p_l4127_6c655f8061_71 = _roots.bind(_Cell(value_71))
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_73 = _roots.keep(local_t2p_l4127_6c655f8061_71)
                        value_74 = value_73
                    value_75 = _Cell(value_74)
                    _stmt_stack[-1].append(value_75)
                    value_76 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_62, value_64, value_66, value_75)
                    _stmt_stack[-1].append(value_76)
                    value_77 = value_76
            except (_Return, _Thrown) as _stmt_error:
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
                        value_78 = local_t2p_l4118_82e8a6ae5a_3.get()
                        _stmt_stack[-1].append(value_78)
                        value_79 = _Cell(value_78)
                        _stmt_stack[-1].append(value_79)
                        value_80 = _Cell("_zod")
                        _stmt_stack[-1].append(value_80)
                        value_81 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_79, value_80)
                        _stmt_stack[-1].append(value_81)
                        local_t2p_l4128_8377bd7df0_81 = value_81
                        _roots.scopes[-1].append(local_t2p_l4128_8377bd7df0_81)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_83 = "processJSONSchema"
                        value_84 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_83,))
                        local_t2p_l4129_b6e6d2a2b4_84 = value_84
                        _roots.scopes[-1].append(local_t2p_l4129_b6e6d2a2b4_84)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_86 = _Cell("")
                            _stmt_stack[-1].append(value_86)
                            value_87 = _Cell(3.0)
                            _stmt_stack[-1].append(value_87)
                            value_88 = _Cell("(ctx, json, params) => processors.anyProcessor(inst, ctx, json, params)")
                            _stmt_stack[-1].append(value_88)
                            value_89 = _Cell(False)
                            _stmt_stack[-1].append(value_89)
                            value_90 = _Cell(True)
                            _stmt_stack[-1].append(value_90)
                            value_91 = local_t2p_l4118_82e8a6ae5a_3.get()
                            _stmt_stack[-1].append(value_91)
                            value_92 = _Cell(value_91)
                            _stmt_stack[-1].append(value_92)
                            def value_93(capture0):
                                def invoke(argument1, argument2, argument3, argument4):
                                    return unit_0afbff367454.fn____npm_cache_packages_e149b34141797f1bdf_456b15ecc4(state, capture0, _Cell(argument1), _Cell(argument2), _Cell(argument3), _Cell(argument4))
                                def clone():
                                    value_94 = capture0.get()
                                    value_95 = _storage._copy_e18b50ad06c684(value_94, True)
                                    value_96 = _Cell(value_95)
                                    return value_93(value_96)
                                return _Function(unit_0afbff367454.fn____npm_cache_packages_e149b34141797f1bdf_456b15ecc4, invoke, clone, state._function_code(unit_0afbff367454.fn____npm_cache_packages_e149b34141797f1bdf_456b15ecc4), (state, capture0,))
                            value_97 = _roots.keep(value_93(value_92))
                            value_98 = _Cell(value_97)
                            _stmt_stack[-1].append(value_98)
                            value_99 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSourceCallable_69742____9385e20999(state, value_86, value_87, value_88, value_89, value_90, value_98)
                            _stmt_stack[-1].append(value_99)
                            local_t2p_l4130_e1626dc40e_99 = value_99
                            _roots.scopes[-1].append(local_t2p_l4130_e1626dc40e_99)
                        except (_Return, _Thrown) as _stmt_error:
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
                            value_101 = local_t2p_l4128_8377bd7df0_81
                            value_102 = _Cell(value_101)
                            _stmt_stack[-1].append(value_102)
                            value_103 = local_t2p_l4129_b6e6d2a2b4_84
                            value_104 = _Cell(value_103)
                            _stmt_stack[-1].append(value_104)
                            value_105 = local_t2p_l4130_e1626dc40e_99
                            value_106 = _Cell(value_105)
                            _stmt_stack[-1].append(value_106)
                            value_107 = _Cell(True)
                            _stmt_stack[-1].append(value_107)
                            value_108 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsSetKeyMode_350822____ffe83925bb(state, value_102, value_104, value_106, value_107)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_109 = local_t2p_l4130_e1626dc40e_99
                        value_110 = value_109
                    value_111 = _roots.keep(value_110)
            except (_Return, _Thrown) as _stmt_error:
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
                value_112 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _roots.operands[0].append(value_112)
                return value_112
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_a5f68def2f = False
def fn____npm_cache_packages_e149b34141797f1bdf_a5f68def2f(state, local_t2p_l4278_937884eb08_0, local_t2p_l4279_964c692a8f_1, local_t2p_l4280_f484d919b3_2, local_t2p_l4281_46d64b3d15_3, local_t2p_l4282_31a240acd7_4, local_t2p_l4283_c7fccaae41_5):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_a5f68def2f"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_a5f68def2f, unit_5f1acd6a945c, unit_9afd73769868, unit_a3f5c78ce292, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f3e69b8f1871
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_a5f68def2f:
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from pcc_npm_zod.units.v4.classic import checks_5618dc4382 as unit_9afd73769868
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_a5f68def2f = True
    with state._heap.frame(state, (local_t2p_l4278_937884eb08_0, local_t2p_l4279_964c692a8f_1, local_t2p_l4280_f484d919b3_2, local_t2p_l4281_46d64b3d15_3, local_t2p_l4282_31a240acd7_4, local_t2p_l4283_c7fccaae41_5,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    try:
                        value_7 = local_t2p_l4278_937884eb08_0.get()
                        local_t2p_l4284_dab42161b0_7 = value_7
                        _roots.scopes[-1].append(local_t2p_l4284_dab42161b0_7)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_9 = local_t2p_l4284_dab42161b0_7
                        value_10 = _Cell(value_9)
                        _stmt_stack[-1].append(value_10)
                        value_11 = "check"
                        value_12 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_11,))
                        _stmt_stack[-1].append(value_12)
                        value_13 = _Cell(value_12)
                        _stmt_stack[-1].append(value_13)
                        value_14 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_10, value_13)
                        _stmt_stack[-1].append(value_14)
                        local_t2p_l4285_a52ad4008d_14 = value_14
                        _roots.scopes[-1].append(local_t2p_l4285_a52ad4008d_14)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_16 = local_t2p_l4284_dab42161b0_7
                        value_17 = _Cell(value_16)
                        _stmt_stack[-1].append(value_17)
                        value_18 = local_t2p_l4285_a52ad4008d_14
                        value_19 = _Cell(value_18)
                        _stmt_stack[-1].append(value_19)
                        value_20 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_17, value_19)
                        _stmt_stack[-1].append(value_20)
                        local_t2p_l4286_514436db6c_20 = value_20
                        _roots.scopes[-1].append(local_t2p_l4286_514436db6c_20)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_22 = local_t2p_l4286_514436db6c_20
                    value_23 = _Cell(value_22)
                    _stmt_stack[-1].append(value_23)
                    value_24 = local_t2p_l4284_dab42161b0_7
                    value_25 = _Cell(value_24)
                    _stmt_stack[-1].append(value_25)
                    value_26 = local_t2p_l4285_a52ad4008d_14
                    value_27 = _Cell(value_26)
                    _stmt_stack[-1].append(value_27)
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    value_28 = state.global____npm_cache_packages_e149b34141797f1bdf_39709d3d23.get()
                                    _stmt_stack[-1].append(value_28)
                                    value_29 = _Cell(value_28)
                                    _stmt_stack[-1].append(value_29)
                                    value_30 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleGetName_7e1a8f3bbb(state, value_29)
                                    _stmt_stack[-1].append(value_30)
                                    local_t2p_l4287_78a9bb7e94_30 = value_30
                                    _roots.scopes[-1].append(local_t2p_l4287_78a9bb7e94_30)
                                except (_Return, _Thrown) as _stmt_error:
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
                                    value_32 = local_t2p_l4287_78a9bb7e94_30
                                    value_33 = _Cell(value_32)
                                    _stmt_stack[-1].append(value_33)
                                    value_34 = "lte"
                                    value_35 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_34,))
                                    _stmt_stack[-1].append(value_35)
                                    value_36 = _Cell(value_35)
                                    _stmt_stack[-1].append(value_36)
                                    value_37 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_33, value_36)
                                    _stmt_stack[-1].append(value_37)
                                    local_t2p_l4288_bb71eeed3c_37 = value_37
                                    _roots.scopes[-1].append(local_t2p_l4288_bb71eeed3c_37)
                                except (_Return, _Thrown) as _stmt_error:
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
                                    value_39 = local_t2p_l4287_78a9bb7e94_30
                                    value_40 = _Cell(value_39)
                                    _stmt_stack[-1].append(value_40)
                                    value_41 = local_t2p_l4288_bb71eeed3c_37
                                    value_42 = _Cell(value_41)
                                    _stmt_stack[-1].append(value_42)
                                    value_43 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_40, value_42)
                                    _stmt_stack[-1].append(value_43)
                                    local_t2p_l4289_96c43f19d3_43 = value_43
                                    _roots.scopes[-1].append(local_t2p_l4289_96c43f19d3_43)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_45 = local_t2p_l4289_96c43f19d3_43
                                value_46 = _Cell(value_45)
                                _stmt_stack[-1].append(value_46)
                                value_47 = local_t2p_l4287_78a9bb7e94_30
                                value_48 = _Cell(value_47)
                                _stmt_stack[-1].append(value_48)
                                value_49 = local_t2p_l4288_bb71eeed3c_37
                                value_50 = _Cell(value_49)
                                _stmt_stack[-1].append(value_50)
                                with _roots.heap.scope_context:
                                    try:
                                        value_51 = local_t2p_l4282_31a240acd7_4.get()
                                        value_52 = _Cell(value_51)
                                        value_53 = local_t2p_l4283_c7fccaae41_5.get()
                                        value_54 = _Cell(value_53)
                                        value_55 = _Vector([value_52, value_54], 2)
                                        local_t2p_l4290_48f6d03f1f_55 = _roots.bind(_Cell(value_55))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_57 = _roots.keep(local_t2p_l4290_48f6d03f1f_55)
                                    value_58 = value_57
                                value_59 = _Cell(value_58)
                                _stmt_stack[-1].append(value_59)
                                value_60 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_46, value_48, value_50, value_59)
                                _stmt_stack[-1].append(value_60)
                                value_61 = value_60
                            value_62 = _Cell(value_61)
                            _stmt_stack[-1].append(value_62)
                            value_63 = _roots.keep(_Vector([value_62], 1))
                            local_t2p_l4291_a93d966478_63 = _roots.bind(_Cell(value_63))
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_65 = _roots.keep(local_t2p_l4291_a93d966478_63)
                        value_66 = value_65
                    value_67 = _Cell(value_66)
                    _stmt_stack[-1].append(value_67)
                    value_68 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_23, value_25, value_27, value_67)
                    _stmt_stack[-1].append(value_68)
                    value_69 = value_68
                _roots.operands[0].append(value_69)
                return value_69
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_4f0239b13e = False
def fn____npm_cache_packages_e149b34141797f1bdf_4f0239b13e(state, local_t2p_l4323_656f5dfdcb_0, local_t2p_l4324_a48a89fd0f_1, local_t2p_l4325_b5aa6e0875_2, local_t2p_l4326_532073a9bf_3):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_4f0239b13e"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_4f0239b13e, unit_0ff292b212bb, unit_5f1acd6a945c, unit_978244ecfe9e, unit_9cf40e83cb9a, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac73ed8aef22, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f3e69b8f1871, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_4f0239b13e:
        from pcc_npm_zod.units.v4.core import json_schema_processors_4f9652e92f as unit_0ff292b212bb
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
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_4f0239b13e = True
    with state._heap.frame(state, (local_t2p_l4323_656f5dfdcb_0, local_t2p_l4324_a48a89fd0f_1, local_t2p_l4325_b5aa6e0875_2, local_t2p_l4326_532073a9bf_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = _Cell("minimum")
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(False)
                _stmt_stack[-1].append(value_6)
                value_7 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_5, value_6)
                _stmt_stack[-1].append(value_7)
                local_t2p_l4327_60778b0a06_7 = value_7
                _roots.scopes[-1].append(local_t2p_l4327_60778b0a06_7)
            except (_Return, _Thrown) as _stmt_error:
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
                        value_9 = state.global____npm_cache_packages_e149b34141797f1bdf_c7617a175f.get()
                        _stmt_stack[-1].append(value_9)
                        value_10 = _Cell(value_9)
                        _stmt_stack[-1].append(value_10)
                        value_11 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleGetName_7e1a8f3bbb(state, value_10)
                        _stmt_stack[-1].append(value_11)
                        local_t2p_l4328_fa8c40996a_11 = value_11
                        _roots.scopes[-1].append(local_t2p_l4328_fa8c40996a_11)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_13 = local_t2p_l4328_fa8c40996a_11
                        value_14 = _Cell(value_13)
                        _stmt_stack[-1].append(value_14)
                        value_15 = "aggregateChecks"
                        value_16 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_15,))
                        _stmt_stack[-1].append(value_16)
                        value_17 = _Cell(value_16)
                        _stmt_stack[-1].append(value_17)
                        value_18 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_14, value_17)
                        _stmt_stack[-1].append(value_18)
                        local_t2p_l4329_4d69d6f241_18 = value_18
                        _roots.scopes[-1].append(local_t2p_l4329_4d69d6f241_18)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_20 = local_t2p_l4328_fa8c40996a_11
                        value_21 = _Cell(value_20)
                        _stmt_stack[-1].append(value_21)
                        value_22 = local_t2p_l4329_4d69d6f241_18
                        value_23 = _Cell(value_22)
                        _stmt_stack[-1].append(value_23)
                        value_24 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_21, value_23)
                        _stmt_stack[-1].append(value_24)
                        local_t2p_l4330_20a0f63e1a_24 = value_24
                        _roots.scopes[-1].append(local_t2p_l4330_20a0f63e1a_24)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_26 = local_t2p_l4330_20a0f63e1a_24
                    value_27 = _Cell(value_26)
                    _stmt_stack[-1].append(value_27)
                    value_28 = local_t2p_l4328_fa8c40996a_11
                    value_29 = _Cell(value_28)
                    _stmt_stack[-1].append(value_29)
                    value_30 = local_t2p_l4329_4d69d6f241_18
                    value_31 = _Cell(value_30)
                    _stmt_stack[-1].append(value_31)
                    with _roots.heap.scope_context:
                        try:
                            value_32 = local_t2p_l4326_532073a9bf_3.get()
                            value_33 = _Cell(value_32)
                            value_34 = _Vector([value_33], 1)
                            local_t2p_l4331_935fde7894_34 = _roots.bind(_Cell(value_34))
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_36 = _roots.keep(local_t2p_l4331_935fde7894_34)
                        value_37 = value_36
                    value_38 = _Cell(value_37)
                    _stmt_stack[-1].append(value_38)
                    value_39 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_27, value_29, value_31, value_38)
                    _stmt_stack[-1].append(value_39)
                    value_40 = value_39
                value_41 = _Cell(value_40)
                _stmt_stack[-1].append(value_41)
                value_42 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsDestructurable_396415___b71040f2c2(state, value_41)
                _stmt_stack[-1].append(value_42)
                local_t2p_l4332_0829010def_42 = value_42
                _roots.scopes[-1].append(local_t2p_l4332_0829010def_42)
            except (_Return, _Thrown) as _stmt_error:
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
                value_44 = local_t2p_l4327_60778b0a06_7
                value_45 = _Cell(value_44)
                _stmt_stack[-1].append(value_45)
                value_46 = local_t2p_l4332_0829010def_42
                value_47 = _Cell(value_46)
                _stmt_stack[-1].append(value_47)
                value_48 = _Cell("minimum")
                _stmt_stack[-1].append(value_48)
                value_49 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_47, value_48)
                _stmt_stack[-1].append(value_49)
                value_50 = _Cell(value_49)
                _stmt_stack[-1].append(value_50)
                value_51 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_45, value_50)
            except (_Return, _Thrown) as _stmt_error:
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
                value_52 = local_t2p_l4327_60778b0a06_7
                value_53 = _Cell(value_52)
                _stmt_stack[-1].append(value_53)
                value_54 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_53)
                _stmt_stack[-1].append(value_54)
                value_55 = _Cell(value_54)
                _stmt_stack[-1].append(value_55)
                value_56 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_55)
                if value_56:
                    value_58 = _Cell("Date")
                    _stmt_stack[-1].append(value_58)
                    value_59 = _Cell(True)
                    _stmt_stack[-1].append(value_59)
                    value_60 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_58, value_59)
                    _stmt_stack[-1].append(value_60)
                    value_61 = _Cell(value_60)
                    _stmt_stack[-1].append(value_61)
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_62 = local_t2p_l4327_60778b0a06_7
                            value_63 = _Cell(value_62)
                            _stmt_stack[-1].append(value_63)
                            value_64 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_63)
                            _stmt_stack[-1].append(value_64)
                            value_65 = _Cell(value_64)
                            _stmt_stack[-1].append(value_65)
                            value_66 = _roots.keep(_Vector([value_65], 1))
                            local_t2p_l4333_0d107f8b4b_66 = _roots.bind(_Cell(value_66))
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_68 = _roots.keep(local_t2p_l4333_0d107f8b4b_66)
                        value_69 = value_68
                    value_70 = _Cell(value_69)
                    _stmt_stack[-1].append(value_70)
                    value_71 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsConstruct_93031____6c343b9dd2(state, value_61, value_70)
                    _stmt_stack[-1].append(value_71)
                    value_57 = value_71
                else:
                    value_72 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_1
                    _stmt_stack[-1].append(value_72)
                    value_57 = value_72
                _roots.operands[0].append(value_57)
                return value_57
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_5d056d1c22 = False
def fn____npm_cache_packages_e149b34141797f1bdf_5d056d1c22(state, local_t2p_l4353_e874e62071_0, local_t2p_l4354_3adce3c0e7_1, local_t2p_l4355_6722a799b8_2, local_t2p_l4356_179738b0be_3):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_5d056d1c22"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_5d056d1c22, unit_a5207ceb8459
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_5d056d1c22:
        from pcc_npm_zod.units.v4.classic.schemas_9c70400467.functions import part_e as unit_a5207ceb8459
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_5d056d1c22 = True
    with state._heap.frame(state, (local_t2p_l4353_e874e62071_0, local_t2p_l4354_3adce3c0e7_1, local_t2p_l4355_6722a799b8_2, local_t2p_l4356_179738b0be_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l4354_3adce3c0e7_1.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l4356_179738b0be_3.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l4353_e874e62071_0.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = unit_a5207ceb8459.fn____npm_cache_packages_e149b34141797f1bdf_795e7455c8(state, value_6, value_8, value_10)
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_816aeaddec = False
def fn____npm_cache_packages_e149b34141797f1bdf_816aeaddec(state, local_t2p_l4713_ac9138a00d_0, local_t2p_l4714_118e3aa40c_1, local_t2p_l4715_7f044388d8_2, local_t2p_l4716_a412701576_3):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_816aeaddec"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_816aeaddec, unit_de618a50001c, unit_e5be3c197458
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_816aeaddec:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        from pcc_npm_zod.units.v4.classic.schemas_9c70400467.functions import part_2 as unit_e5be3c197458
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_816aeaddec = True
    with state._heap.frame(state, (local_t2p_l4713_ac9138a00d_0, local_t2p_l4714_118e3aa40c_1, local_t2p_l4715_7f044388d8_2, local_t2p_l4716_a412701576_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l4716_a412701576_3.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l4713_ac9138a00d_0.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l4714_118e3aa40c_1.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l4715_7f044388d8_2.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = local_t2p_l4716_a412701576_3.get()
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(0.0)
                _stmt_stack[-1].append(value_15)
                value_16 = unit_de618a50001c.fn_t2p_rt_core_ts_jsArgsFrom_102063____f77b86cb42(state, value_14, value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = unit_e5be3c197458.fn____npm_cache_packages_e149b34141797f1bdf_824d16df92(state, value_6, value_8, value_10, value_12, value_17)
                _stmt_stack[-1].append(value_18)
                _roots.operands[0].append(value_18)
                return value_18
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_7bf942c281 = False
def fn____npm_cache_packages_e149b34141797f1bdf_7bf942c281(state, local_t2p_l4971_656114e1e7_0, local_t2p_l4972_9678b4c25b_1, local_t2p_l4973_5ac391e602_2, local_t2p_l4974_010eda32a1_3, local_t2p_l4975_9bd5e57b26_4):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_7bf942c281"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_7bf942c281, unit_00eb3e0eb282, unit_232313f05355, unit_4d89f1d7a209, unit_5f1acd6a945c, unit_6b5c5ea96b87, unit_7b3fe7ddb961, unit_8bbb157562b1, unit_a3f5c78ce292, unit_ac73ed8aef22, unit_d79bc5f7d0bd, unit_e5be3c197458, unit_eb829ee37b31, unit_f3e69b8f1871, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_7bf942c281:
        from pcc_npm_zod.units.v4.classic import schemas_9c70400467 as unit_00eb3e0eb282
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from pcc_npm_zod.units.v4.core import index_0c60495e46 as unit_6b5c5ea96b87
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_npm_zod.units.v4.classic.schemas_9c70400467.functions import part_2 as unit_e5be3c197458
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_7bf942c281 = True
    with state._heap.frame(state, (local_t2p_l4971_656114e1e7_0, local_t2p_l4972_9678b4c25b_1, local_t2p_l4973_5ac391e602_2, local_t2p_l4974_010eda32a1_3, local_t2p_l4975_9bd5e57b26_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_6 = _Cell("___npm_cache_packages_e149b34141797f1bdf7181e56e30667a353ec3e85b0e7585c78692f24071ee73c11dc3b64aa3dba401bcb276dd83e5ec7b8a5179f47df2182316020c088fd484_package_v4_classic_schemas_js:1034")
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell("_ensureDefaultMemoizer")
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(0.0)
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell("function _ensureDefaultMemoizer() {\n    if (!core.globalConfig.memoizer)\n        core.config({ memoizer: core.memoizer() });\n}")
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(True)
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(True)
                _stmt_stack[-1].append(value_11)
                def value_12():
                    def invoke(argument0, argument1, argument2, argument3):
                        return fn____npm_cache_packages_e149b34141797f1bdf_5d056d1c22(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                    def clone():
                        return value_12()
                    return _Function(fn____npm_cache_packages_e149b34141797f1bdf_5d056d1c22, invoke, clone, state._function_code(fn____npm_cache_packages_e149b34141797f1bdf_5d056d1c22), (state, ))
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
                        value_19 = _Vector([], 0)
                        local_t2p_l4976_74bafde528_19 = _roots.bind(_Cell(value_19))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_21 = _roots.keep(local_t2p_l4976_74bafde528_19)
                    value_22 = value_21
                value_23 = _Cell(value_22)
                _stmt_stack[-1].append(value_23)
                value_24 = _Cell("_ensureDefaultMemoizer")
                _stmt_stack[-1].append(value_24)
                value_25 = _Cell(True)
                _stmt_stack[-1].append(value_25)
                value_26 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_16, value_18, value_23, value_24, value_25)
                _stmt_stack[-1].append(value_26)
            except (_Return, _Thrown) as _stmt_error:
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
                        value_27 = state.global____npm_cache_packages_e149b34141797f1bdf_add16e8266.get()
                        _stmt_stack[-1].append(value_27)
                        value_28 = _Cell(value_27)
                        _stmt_stack[-1].append(value_28)
                        value_29 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleGetName_7e1a8f3bbb(state, value_28)
                        _stmt_stack[-1].append(value_29)
                        value_30 = _Cell(value_29)
                        _stmt_stack[-1].append(value_30)
                        value_31 = _Cell("$ZodRecord")
                        _stmt_stack[-1].append(value_31)
                        value_32 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_30, value_31)
                        _stmt_stack[-1].append(value_32)
                        local_t2p_l4977_b5e66d4efe_32 = value_32
                        _roots.scopes[-1].append(local_t2p_l4977_b5e66d4efe_32)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_34 = local_t2p_l4977_b5e66d4efe_32
                        value_35 = _Cell(value_34)
                        _stmt_stack[-1].append(value_35)
                        value_36 = "init"
                        value_37 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_36,))
                        _stmt_stack[-1].append(value_37)
                        value_38 = _Cell(value_37)
                        _stmt_stack[-1].append(value_38)
                        value_39 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_35, value_38)
                        _stmt_stack[-1].append(value_39)
                        local_t2p_l4978_6295989631_39 = value_39
                        _roots.scopes[-1].append(local_t2p_l4978_6295989631_39)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_41 = local_t2p_l4977_b5e66d4efe_32
                        value_42 = _Cell(value_41)
                        _stmt_stack[-1].append(value_42)
                        value_43 = local_t2p_l4978_6295989631_39
                        value_44 = _Cell(value_43)
                        _stmt_stack[-1].append(value_44)
                        value_45 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_42, value_44)
                        _stmt_stack[-1].append(value_45)
                        local_t2p_l4979_41f5800dbe_45 = value_45
                        _roots.scopes[-1].append(local_t2p_l4979_41f5800dbe_45)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_47 = local_t2p_l4979_41f5800dbe_45
                    value_48 = _Cell(value_47)
                    _stmt_stack[-1].append(value_48)
                    value_49 = local_t2p_l4977_b5e66d4efe_32
                    value_50 = _Cell(value_49)
                    _stmt_stack[-1].append(value_50)
                    value_51 = local_t2p_l4978_6295989631_39
                    value_52 = _Cell(value_51)
                    _stmt_stack[-1].append(value_52)
                    with _roots.heap.scope_context:
                        try:
                            value_53 = local_t2p_l4974_010eda32a1_3.get()
                            value_54 = _Cell(value_53)
                            value_55 = local_t2p_l4975_9bd5e57b26_4.get()
                            value_56 = _Cell(value_55)
                            value_57 = _Vector([value_54, value_56], 2)
                            local_t2p_l4980_1dcee79976_57 = _roots.bind(_Cell(value_57))
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_59 = _roots.keep(local_t2p_l4980_1dcee79976_57)
                        value_60 = value_59
                    value_61 = _Cell(value_60)
                    _stmt_stack[-1].append(value_61)
                    value_62 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_48, value_50, value_52, value_61)
                    _stmt_stack[-1].append(value_62)
                    value_63 = value_62
            except (_Return, _Thrown) as _stmt_error:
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
                        value_64 = state.global____npm_cache_packages_e149b34141797f1bdf_f96d644f6b.get()
                        _stmt_stack[-1].append(value_64)
                        value_65 = _Cell(value_64)
                        _stmt_stack[-1].append(value_65)
                        value_66 = _Cell("ZodType")
                        _stmt_stack[-1].append(value_66)
                        value_67 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_65, value_66)
                        _stmt_stack[-1].append(value_67)
                        local_t2p_l4981_9c05299ddb_67 = value_67
                        _roots.scopes[-1].append(local_t2p_l4981_9c05299ddb_67)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_69 = local_t2p_l4981_9c05299ddb_67
                        value_70 = _Cell(value_69)
                        _stmt_stack[-1].append(value_70)
                        value_71 = "init"
                        value_72 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_71,))
                        _stmt_stack[-1].append(value_72)
                        value_73 = _Cell(value_72)
                        _stmt_stack[-1].append(value_73)
                        value_74 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_70, value_73)
                        _stmt_stack[-1].append(value_74)
                        local_t2p_l4982_347124378a_74 = value_74
                        _roots.scopes[-1].append(local_t2p_l4982_347124378a_74)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_76 = local_t2p_l4981_9c05299ddb_67
                        value_77 = _Cell(value_76)
                        _stmt_stack[-1].append(value_77)
                        value_78 = local_t2p_l4982_347124378a_74
                        value_79 = _Cell(value_78)
                        _stmt_stack[-1].append(value_79)
                        value_80 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_77, value_79)
                        _stmt_stack[-1].append(value_80)
                        local_t2p_l4983_71f7452db8_80 = value_80
                        _roots.scopes[-1].append(local_t2p_l4983_71f7452db8_80)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_82 = local_t2p_l4983_71f7452db8_80
                    value_83 = _Cell(value_82)
                    _stmt_stack[-1].append(value_83)
                    value_84 = local_t2p_l4981_9c05299ddb_67
                    value_85 = _Cell(value_84)
                    _stmt_stack[-1].append(value_85)
                    value_86 = local_t2p_l4982_347124378a_74
                    value_87 = _Cell(value_86)
                    _stmt_stack[-1].append(value_87)
                    with _roots.heap.scope_context:
                        try:
                            value_88 = local_t2p_l4974_010eda32a1_3.get()
                            value_89 = _Cell(value_88)
                            value_90 = local_t2p_l4975_9bd5e57b26_4.get()
                            value_91 = _Cell(value_90)
                            value_92 = _Vector([value_89, value_91], 2)
                            local_t2p_l4984_0ab21c1248_92 = _roots.bind(_Cell(value_92))
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_94 = _roots.keep(local_t2p_l4984_0ab21c1248_92)
                        value_95 = value_94
                    value_96 = _Cell(value_95)
                    _stmt_stack[-1].append(value_96)
                    value_97 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_83, value_85, value_87, value_96)
                    _stmt_stack[-1].append(value_97)
                    value_98 = value_97
            except (_Return, _Thrown) as _stmt_error:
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
                        value_99 = local_t2p_l4974_010eda32a1_3.get()
                        _stmt_stack[-1].append(value_99)
                        value_100 = _Cell(value_99)
                        _stmt_stack[-1].append(value_100)
                        value_101 = _Cell("_zod")
                        _stmt_stack[-1].append(value_101)
                        value_102 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_100, value_101)
                        _stmt_stack[-1].append(value_102)
                        local_t2p_l4985_8f5132e604_102 = value_102
                        _roots.scopes[-1].append(local_t2p_l4985_8f5132e604_102)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_104 = "processJSONSchema"
                        value_105 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_104,))
                        local_t2p_l4986_fbf36d5d91_105 = value_105
                        _roots.scopes[-1].append(local_t2p_l4986_fbf36d5d91_105)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_107 = _Cell("")
                            _stmt_stack[-1].append(value_107)
                            value_108 = _Cell(3.0)
                            _stmt_stack[-1].append(value_108)
                            value_109 = _Cell("(ctx, json, params) => processors.recordProcessor(inst, ctx, json, params)")
                            _stmt_stack[-1].append(value_109)
                            value_110 = _Cell(False)
                            _stmt_stack[-1].append(value_110)
                            value_111 = _Cell(True)
                            _stmt_stack[-1].append(value_111)
                            value_112 = local_t2p_l4974_010eda32a1_3.get()
                            _stmt_stack[-1].append(value_112)
                            value_113 = _Cell(value_112)
                            _stmt_stack[-1].append(value_113)
                            def value_114(capture0):
                                def invoke(argument1, argument2, argument3, argument4):
                                    return unit_e5be3c197458.fn____npm_cache_packages_e149b34141797f1bdf_d5fb8b137c(state, capture0, _Cell(argument1), _Cell(argument2), _Cell(argument3), _Cell(argument4))
                                def clone():
                                    value_115 = capture0.get()
                                    value_116 = _storage._copy_e18b50ad06c684(value_115, True)
                                    value_117 = _Cell(value_116)
                                    return value_114(value_117)
                                return _Function(unit_e5be3c197458.fn____npm_cache_packages_e149b34141797f1bdf_d5fb8b137c, invoke, clone, state._function_code(unit_e5be3c197458.fn____npm_cache_packages_e149b34141797f1bdf_d5fb8b137c), (state, capture0,))
                            value_118 = _roots.keep(value_114(value_113))
                            value_119 = _Cell(value_118)
                            _stmt_stack[-1].append(value_119)
                            value_120 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSourceCallable_69742____9385e20999(state, value_107, value_108, value_109, value_110, value_111, value_119)
                            _stmt_stack[-1].append(value_120)
                            local_t2p_l4987_a4d42c3c58_120 = value_120
                            _roots.scopes[-1].append(local_t2p_l4987_a4d42c3c58_120)
                        except (_Return, _Thrown) as _stmt_error:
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
                            value_122 = local_t2p_l4985_8f5132e604_102
                            value_123 = _Cell(value_122)
                            _stmt_stack[-1].append(value_123)
                            value_124 = local_t2p_l4986_fbf36d5d91_105
                            value_125 = _Cell(value_124)
                            _stmt_stack[-1].append(value_125)
                            value_126 = local_t2p_l4987_a4d42c3c58_120
                            value_127 = _Cell(value_126)
                            _stmt_stack[-1].append(value_127)
                            value_128 = _Cell(True)
                            _stmt_stack[-1].append(value_128)
                            value_129 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsSetKeyMode_350822____ffe83925bb(state, value_123, value_125, value_127, value_128)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_130 = local_t2p_l4987_a4d42c3c58_120
                        value_131 = value_130
                    value_132 = _roots.keep(value_131)
            except (_Return, _Thrown) as _stmt_error:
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
                        value_133 = local_t2p_l4974_010eda32a1_3.get()
                        local_t2p_l4988_b2b8d4f60c_133 = value_133
                        _roots.scopes[-1].append(local_t2p_l4988_b2b8d4f60c_133)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    try:
                        value_135 = "keyType"
                        value_136 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_135,))
                        local_t2p_l4989_b29631f5a9_136 = value_136
                        _roots.scopes[-1].append(local_t2p_l4989_b29631f5a9_136)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_138 = local_t2p_l4975_9bd5e57b26_4.get()
                            _stmt_stack[-1].append(value_138)
                            value_139 = _Cell(value_138)
                            _stmt_stack[-1].append(value_139)
                            value_140 = _Cell("keyType")
                            _stmt_stack[-1].append(value_140)
                            value_141 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_139, value_140)
                            _stmt_stack[-1].append(value_141)
                            local_t2p_l4990_71c915dc7b_141 = value_141
                            _roots.scopes[-1].append(local_t2p_l4990_71c915dc7b_141)
                        except (_Return, _Thrown) as _stmt_error:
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
                            value_143 = local_t2p_l4988_b2b8d4f60c_133
                            value_144 = _Cell(value_143)
                            _stmt_stack[-1].append(value_144)
                            value_145 = local_t2p_l4989_b29631f5a9_136
                            value_146 = _Cell(value_145)
                            _stmt_stack[-1].append(value_146)
                            value_147 = local_t2p_l4990_71c915dc7b_141
                            value_148 = _Cell(value_147)
                            _stmt_stack[-1].append(value_148)
                            value_149 = _Cell(True)
                            _stmt_stack[-1].append(value_149)
                            value_150 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsSetKeyMode_350822____ffe83925bb(state, value_144, value_146, value_148, value_149)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_151 = local_t2p_l4990_71c915dc7b_141
                        value_152 = value_151
                    value_153 = _roots.keep(value_152)
            except (_Return, _Thrown) as _stmt_error:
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
                        value_154 = local_t2p_l4974_010eda32a1_3.get()
                        local_t2p_l4991_f612db7398_154 = value_154
                        _roots.scopes[-1].append(local_t2p_l4991_f612db7398_154)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    try:
                        value_156 = "valueType"
                        value_157 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_156,))
                        local_t2p_l4992_a54e8a09a6_157 = value_157
                        _roots.scopes[-1].append(local_t2p_l4992_a54e8a09a6_157)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_159 = local_t2p_l4975_9bd5e57b26_4.get()
                            _stmt_stack[-1].append(value_159)
                            value_160 = _Cell(value_159)
                            _stmt_stack[-1].append(value_160)
                            value_161 = _Cell("valueType")
                            _stmt_stack[-1].append(value_161)
                            value_162 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_160, value_161)
                            _stmt_stack[-1].append(value_162)
                            local_t2p_l4993_c1ea911e88_162 = value_162
                            _roots.scopes[-1].append(local_t2p_l4993_c1ea911e88_162)
                        except (_Return, _Thrown) as _stmt_error:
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
                            value_164 = local_t2p_l4991_f612db7398_154
                            value_165 = _Cell(value_164)
                            _stmt_stack[-1].append(value_165)
                            value_166 = local_t2p_l4992_a54e8a09a6_157
                            value_167 = _Cell(value_166)
                            _stmt_stack[-1].append(value_167)
                            value_168 = local_t2p_l4993_c1ea911e88_162
                            value_169 = _Cell(value_168)
                            _stmt_stack[-1].append(value_169)
                            value_170 = _Cell(True)
                            _stmt_stack[-1].append(value_170)
                            value_171 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsSetKeyMode_350822____ffe83925bb(state, value_165, value_167, value_169, value_170)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_172 = local_t2p_l4993_c1ea911e88_162
                        value_173 = value_172
                    value_174 = _roots.keep(value_173)
            except (_Return, _Thrown) as _stmt_error:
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
                value_175 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _roots.operands[0].append(value_175)
                return value_175
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_1569dc6bea = False
def fn____npm_cache_packages_e149b34141797f1bdf_1569dc6bea(state, local_t2p_l5815_a80a176eb3_0, local_t2p_l5816_0c46a33c96_1, local_t2p_l5817_969fbe9b53_2, local_t2p_l5818_3c972083ac_3, local_t2p_l5819_e1c38f280e_4, local_t2p_l5820_02d32e081a_5, local_t2p_l5821_bd232b2ed3_6):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_1569dc6bea"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_1569dc6bea, unit_0ff292b212bb, unit_5f1acd6a945c, unit_a3f5c78ce292, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f3e69b8f1871
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_1569dc6bea:
        from pcc_npm_zod.units.v4.core import json_schema_processors_4f9652e92f as unit_0ff292b212bb
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_1569dc6bea = True
    with state._heap.frame(state, (local_t2p_l5815_a80a176eb3_0, local_t2p_l5816_0c46a33c96_1, local_t2p_l5817_969fbe9b53_2, local_t2p_l5818_3c972083ac_3, local_t2p_l5819_e1c38f280e_4, local_t2p_l5820_02d32e081a_5, local_t2p_l5821_bd232b2ed3_6,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_8 = state.global____npm_cache_packages_e149b34141797f1bdf_c7617a175f.get()
                        _stmt_stack[-1].append(value_8)
                        value_9 = _Cell(value_8)
                        _stmt_stack[-1].append(value_9)
                        value_10 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleGetName_7e1a8f3bbb(state, value_9)
                        _stmt_stack[-1].append(value_10)
                        local_t2p_l5822_aadebae360_10 = value_10
                        _roots.scopes[-1].append(local_t2p_l5822_aadebae360_10)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_12 = local_t2p_l5822_aadebae360_10
                        value_13 = _Cell(value_12)
                        _stmt_stack[-1].append(value_13)
                        value_14 = "defaultProcessor"
                        value_15 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_14,))
                        _stmt_stack[-1].append(value_15)
                        value_16 = _Cell(value_15)
                        _stmt_stack[-1].append(value_16)
                        value_17 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_13, value_16)
                        _stmt_stack[-1].append(value_17)
                        local_t2p_l5823_b658080f79_17 = value_17
                        _roots.scopes[-1].append(local_t2p_l5823_b658080f79_17)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_19 = local_t2p_l5822_aadebae360_10
                        value_20 = _Cell(value_19)
                        _stmt_stack[-1].append(value_20)
                        value_21 = local_t2p_l5823_b658080f79_17
                        value_22 = _Cell(value_21)
                        _stmt_stack[-1].append(value_22)
                        value_23 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_20, value_22)
                        _stmt_stack[-1].append(value_23)
                        local_t2p_l5824_36b44df07d_23 = value_23
                        _roots.scopes[-1].append(local_t2p_l5824_36b44df07d_23)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_25 = local_t2p_l5824_36b44df07d_23
                    value_26 = _Cell(value_25)
                    _stmt_stack[-1].append(value_26)
                    value_27 = local_t2p_l5822_aadebae360_10
                    value_28 = _Cell(value_27)
                    _stmt_stack[-1].append(value_28)
                    value_29 = local_t2p_l5823_b658080f79_17
                    value_30 = _Cell(value_29)
                    _stmt_stack[-1].append(value_30)
                    with _roots.heap.scope_context:
                        try:
                            value_31 = local_t2p_l5815_a80a176eb3_0.get()
                            value_32 = _Cell(value_31)
                            value_33 = local_t2p_l5819_e1c38f280e_4.get()
                            value_34 = _Cell(value_33)
                            value_35 = local_t2p_l5820_02d32e081a_5.get()
                            value_36 = _Cell(value_35)
                            value_37 = local_t2p_l5821_bd232b2ed3_6.get()
                            value_38 = _Cell(value_37)
                            value_39 = _Vector([value_32, value_34, value_36, value_38], 4)
                            local_t2p_l5825_46fb9f0040_39 = _roots.bind(_Cell(value_39))
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_41 = _roots.keep(local_t2p_l5825_46fb9f0040_39)
                        value_42 = value_41
                    value_43 = _Cell(value_42)
                    _stmt_stack[-1].append(value_43)
                    value_44 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_26, value_28, value_30, value_43)
                    _stmt_stack[-1].append(value_44)
                    value_45 = value_44
                _roots.operands[0].append(value_45)
                return value_45
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_cf255467cc = False
def fn____npm_cache_packages_e149b34141797f1bdf_cf255467cc(state, local_t2p_l5881_56a2804643_0, local_t2p_l5882_3a4bf48825_1, local_t2p_l5883_9028cb13bc_2, local_t2p_l5884_8d5b4c8380_3, local_t2p_l5885_6b00ad584b_4, local_t2p_l5886_84654ab800_5, local_t2p_l5887_03a9f76394_6):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_cf255467cc"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_cf255467cc, unit_0ff292b212bb, unit_5f1acd6a945c, unit_a3f5c78ce292, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f3e69b8f1871
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_cf255467cc:
        from pcc_npm_zod.units.v4.core import json_schema_processors_4f9652e92f as unit_0ff292b212bb
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_cf255467cc = True
    with state._heap.frame(state, (local_t2p_l5881_56a2804643_0, local_t2p_l5882_3a4bf48825_1, local_t2p_l5883_9028cb13bc_2, local_t2p_l5884_8d5b4c8380_3, local_t2p_l5885_6b00ad584b_4, local_t2p_l5886_84654ab800_5, local_t2p_l5887_03a9f76394_6,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_8 = state.global____npm_cache_packages_e149b34141797f1bdf_c7617a175f.get()
                        _stmt_stack[-1].append(value_8)
                        value_9 = _Cell(value_8)
                        _stmt_stack[-1].append(value_9)
                        value_10 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleGetName_7e1a8f3bbb(state, value_9)
                        _stmt_stack[-1].append(value_10)
                        local_t2p_l5888_af8015def9_10 = value_10
                        _roots.scopes[-1].append(local_t2p_l5888_af8015def9_10)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_12 = local_t2p_l5888_af8015def9_10
                        value_13 = _Cell(value_12)
                        _stmt_stack[-1].append(value_13)
                        value_14 = "prefaultProcessor"
                        value_15 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_14,))
                        _stmt_stack[-1].append(value_15)
                        value_16 = _Cell(value_15)
                        _stmt_stack[-1].append(value_16)
                        value_17 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_13, value_16)
                        _stmt_stack[-1].append(value_17)
                        local_t2p_l5889_32e5aa0c16_17 = value_17
                        _roots.scopes[-1].append(local_t2p_l5889_32e5aa0c16_17)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_19 = local_t2p_l5888_af8015def9_10
                        value_20 = _Cell(value_19)
                        _stmt_stack[-1].append(value_20)
                        value_21 = local_t2p_l5889_32e5aa0c16_17
                        value_22 = _Cell(value_21)
                        _stmt_stack[-1].append(value_22)
                        value_23 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_20, value_22)
                        _stmt_stack[-1].append(value_23)
                        local_t2p_l5890_4488ead2d2_23 = value_23
                        _roots.scopes[-1].append(local_t2p_l5890_4488ead2d2_23)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_25 = local_t2p_l5890_4488ead2d2_23
                    value_26 = _Cell(value_25)
                    _stmt_stack[-1].append(value_26)
                    value_27 = local_t2p_l5888_af8015def9_10
                    value_28 = _Cell(value_27)
                    _stmt_stack[-1].append(value_28)
                    value_29 = local_t2p_l5889_32e5aa0c16_17
                    value_30 = _Cell(value_29)
                    _stmt_stack[-1].append(value_30)
                    with _roots.heap.scope_context:
                        try:
                            value_31 = local_t2p_l5881_56a2804643_0.get()
                            value_32 = _Cell(value_31)
                            value_33 = local_t2p_l5885_6b00ad584b_4.get()
                            value_34 = _Cell(value_33)
                            value_35 = local_t2p_l5886_84654ab800_5.get()
                            value_36 = _Cell(value_35)
                            value_37 = local_t2p_l5887_03a9f76394_6.get()
                            value_38 = _Cell(value_37)
                            value_39 = _Vector([value_32, value_34, value_36, value_38], 4)
                            local_t2p_l5891_ba80340dc6_39 = _roots.bind(_Cell(value_39))
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_41 = _roots.keep(local_t2p_l5891_ba80340dc6_39)
                        value_42 = value_41
                    value_43 = _Cell(value_42)
                    _stmt_stack[-1].append(value_43)
                    value_44 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_26, value_28, value_30, value_43)
                    _stmt_stack[-1].append(value_44)
                    value_45 = value_44
                _roots.operands[0].append(value_45)
                return value_45
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_7d2469996d = False
def fn____npm_cache_packages_e149b34141797f1bdf_7d2469996d(state, local_t2p_l5960_a70fdb23dd_0, local_t2p_l5961_2856949c0f_1, local_t2p_l5962_3131b4056c_2, local_t2p_l5963_b327ef9474_3):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_7d2469996d"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_7d2469996d, unit_ac73ed8aef22
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_7d2469996d:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_7d2469996d = True
    with state._heap.frame(state, (local_t2p_l5960_a70fdb23dd_0, local_t2p_l5961_2856949c0f_1, local_t2p_l5962_3131b4056c_2, local_t2p_l5963_b327ef9474_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l5960_a70fdb23dd_0.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell("_zod")
                _stmt_stack[-1].append(value_7)
                value_8 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_6, value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell("def")
                _stmt_stack[-1].append(value_10)
                value_11 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_9, value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell("innerType")
                _stmt_stack[-1].append(value_13)
                value_14 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_12, value_13)
                _stmt_stack[-1].append(value_14)
                _roots.operands[0].append(value_14)
                return value_14
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_8346baca57 = False
def fn____npm_cache_packages_e149b34141797f1bdf_8346baca57(state, local_t2p_l6017_6f22bd771a_0, local_t2p_l6018_2e15e523ca_1, local_t2p_l6019_13d88af7e0_2, local_t2p_l6020_b7742e6d12_3, local_t2p_l6021_f8e8a29c1d_4):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_8346baca57"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_8346baca57, unit_00eb3e0eb282, unit_4d89f1d7a209, unit_5f1acd6a945c, unit_6b5c5ea96b87, unit_7b3fe7ddb961, unit_8370d0d48394, unit_a3f5c78ce292, unit_ac73ed8aef22, unit_d79bc5f7d0bd, unit_e5be3c197458, unit_eb829ee37b31, unit_f3e69b8f1871, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_8346baca57:
        from pcc_npm_zod.units.v4.classic import schemas_9c70400467 as unit_00eb3e0eb282
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from pcc_npm_zod.units.v4.core import index_0c60495e46 as unit_6b5c5ea96b87
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_npm_zod.units.v4.classic.schemas_9c70400467.functions import part_5 as unit_8370d0d48394
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_npm_zod.units.v4.classic.schemas_9c70400467.functions import part_2 as unit_e5be3c197458
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_8346baca57 = True
    with state._heap.frame(state, (local_t2p_l6017_6f22bd771a_0, local_t2p_l6018_2e15e523ca_1, local_t2p_l6019_13d88af7e0_2, local_t2p_l6020_b7742e6d12_3, local_t2p_l6021_f8e8a29c1d_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_6 = state.global____npm_cache_packages_e149b34141797f1bdf_add16e8266.get()
                        _stmt_stack[-1].append(value_6)
                        value_7 = _Cell(value_6)
                        _stmt_stack[-1].append(value_7)
                        value_8 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleGetName_7e1a8f3bbb(state, value_7)
                        _stmt_stack[-1].append(value_8)
                        value_9 = _Cell(value_8)
                        _stmt_stack[-1].append(value_9)
                        value_10 = _Cell("$ZodSuccess")
                        _stmt_stack[-1].append(value_10)
                        value_11 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_9, value_10)
                        _stmt_stack[-1].append(value_11)
                        local_t2p_l6022_3c17caae3e_11 = value_11
                        _roots.scopes[-1].append(local_t2p_l6022_3c17caae3e_11)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_13 = local_t2p_l6022_3c17caae3e_11
                        value_14 = _Cell(value_13)
                        _stmt_stack[-1].append(value_14)
                        value_15 = "init"
                        value_16 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_15,))
                        _stmt_stack[-1].append(value_16)
                        value_17 = _Cell(value_16)
                        _stmt_stack[-1].append(value_17)
                        value_18 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_14, value_17)
                        _stmt_stack[-1].append(value_18)
                        local_t2p_l6023_4d53262a2f_18 = value_18
                        _roots.scopes[-1].append(local_t2p_l6023_4d53262a2f_18)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_20 = local_t2p_l6022_3c17caae3e_11
                        value_21 = _Cell(value_20)
                        _stmt_stack[-1].append(value_21)
                        value_22 = local_t2p_l6023_4d53262a2f_18
                        value_23 = _Cell(value_22)
                        _stmt_stack[-1].append(value_23)
                        value_24 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_21, value_23)
                        _stmt_stack[-1].append(value_24)
                        local_t2p_l6024_2c5261851f_24 = value_24
                        _roots.scopes[-1].append(local_t2p_l6024_2c5261851f_24)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_26 = local_t2p_l6024_2c5261851f_24
                    value_27 = _Cell(value_26)
                    _stmt_stack[-1].append(value_27)
                    value_28 = local_t2p_l6022_3c17caae3e_11
                    value_29 = _Cell(value_28)
                    _stmt_stack[-1].append(value_29)
                    value_30 = local_t2p_l6023_4d53262a2f_18
                    value_31 = _Cell(value_30)
                    _stmt_stack[-1].append(value_31)
                    with _roots.heap.scope_context:
                        try:
                            value_32 = local_t2p_l6020_b7742e6d12_3.get()
                            value_33 = _Cell(value_32)
                            value_34 = local_t2p_l6021_f8e8a29c1d_4.get()
                            value_35 = _Cell(value_34)
                            value_36 = _Vector([value_33, value_35], 2)
                            local_t2p_l6025_cda4f357e6_36 = _roots.bind(_Cell(value_36))
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_38 = _roots.keep(local_t2p_l6025_cda4f357e6_36)
                        value_39 = value_38
                    value_40 = _Cell(value_39)
                    _stmt_stack[-1].append(value_40)
                    value_41 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_27, value_29, value_31, value_40)
                    _stmt_stack[-1].append(value_41)
                    value_42 = value_41
            except (_Return, _Thrown) as _stmt_error:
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
                        value_43 = state.global____npm_cache_packages_e149b34141797f1bdf_f96d644f6b.get()
                        _stmt_stack[-1].append(value_43)
                        value_44 = _Cell(value_43)
                        _stmt_stack[-1].append(value_44)
                        value_45 = _Cell("ZodType")
                        _stmt_stack[-1].append(value_45)
                        value_46 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_44, value_45)
                        _stmt_stack[-1].append(value_46)
                        local_t2p_l6026_3ed998871c_46 = value_46
                        _roots.scopes[-1].append(local_t2p_l6026_3ed998871c_46)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_48 = local_t2p_l6026_3ed998871c_46
                        value_49 = _Cell(value_48)
                        _stmt_stack[-1].append(value_49)
                        value_50 = "init"
                        value_51 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_50,))
                        _stmt_stack[-1].append(value_51)
                        value_52 = _Cell(value_51)
                        _stmt_stack[-1].append(value_52)
                        value_53 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_49, value_52)
                        _stmt_stack[-1].append(value_53)
                        local_t2p_l6027_215d7b55d4_53 = value_53
                        _roots.scopes[-1].append(local_t2p_l6027_215d7b55d4_53)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_55 = local_t2p_l6026_3ed998871c_46
                        value_56 = _Cell(value_55)
                        _stmt_stack[-1].append(value_56)
                        value_57 = local_t2p_l6027_215d7b55d4_53
                        value_58 = _Cell(value_57)
                        _stmt_stack[-1].append(value_58)
                        value_59 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_56, value_58)
                        _stmt_stack[-1].append(value_59)
                        local_t2p_l6028_e91cc4b31b_59 = value_59
                        _roots.scopes[-1].append(local_t2p_l6028_e91cc4b31b_59)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_61 = local_t2p_l6028_e91cc4b31b_59
                    value_62 = _Cell(value_61)
                    _stmt_stack[-1].append(value_62)
                    value_63 = local_t2p_l6026_3ed998871c_46
                    value_64 = _Cell(value_63)
                    _stmt_stack[-1].append(value_64)
                    value_65 = local_t2p_l6027_215d7b55d4_53
                    value_66 = _Cell(value_65)
                    _stmt_stack[-1].append(value_66)
                    with _roots.heap.scope_context:
                        try:
                            value_67 = local_t2p_l6020_b7742e6d12_3.get()
                            value_68 = _Cell(value_67)
                            value_69 = local_t2p_l6021_f8e8a29c1d_4.get()
                            value_70 = _Cell(value_69)
                            value_71 = _Vector([value_68, value_70], 2)
                            local_t2p_l6029_0ad33225ae_71 = _roots.bind(_Cell(value_71))
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_73 = _roots.keep(local_t2p_l6029_0ad33225ae_71)
                        value_74 = value_73
                    value_75 = _Cell(value_74)
                    _stmt_stack[-1].append(value_75)
                    value_76 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_62, value_64, value_66, value_75)
                    _stmt_stack[-1].append(value_76)
                    value_77 = value_76
            except (_Return, _Thrown) as _stmt_error:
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
                        value_78 = local_t2p_l6020_b7742e6d12_3.get()
                        _stmt_stack[-1].append(value_78)
                        value_79 = _Cell(value_78)
                        _stmt_stack[-1].append(value_79)
                        value_80 = _Cell("_zod")
                        _stmt_stack[-1].append(value_80)
                        value_81 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_79, value_80)
                        _stmt_stack[-1].append(value_81)
                        local_t2p_l6030_af92ac0fac_81 = value_81
                        _roots.scopes[-1].append(local_t2p_l6030_af92ac0fac_81)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_83 = "processJSONSchema"
                        value_84 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_83,))
                        local_t2p_l6031_f937c749e4_84 = value_84
                        _roots.scopes[-1].append(local_t2p_l6031_f937c749e4_84)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_86 = _Cell("")
                            _stmt_stack[-1].append(value_86)
                            value_87 = _Cell(3.0)
                            _stmt_stack[-1].append(value_87)
                            value_88 = _Cell("(ctx, json, params) => processors.successProcessor(inst, ctx, json, params)")
                            _stmt_stack[-1].append(value_88)
                            value_89 = _Cell(False)
                            _stmt_stack[-1].append(value_89)
                            value_90 = _Cell(True)
                            _stmt_stack[-1].append(value_90)
                            value_91 = local_t2p_l6020_b7742e6d12_3.get()
                            _stmt_stack[-1].append(value_91)
                            value_92 = _Cell(value_91)
                            _stmt_stack[-1].append(value_92)
                            def value_93(capture0):
                                def invoke(argument1, argument2, argument3, argument4):
                                    return unit_e5be3c197458.fn____npm_cache_packages_e149b34141797f1bdf_e565ce015d(state, capture0, _Cell(argument1), _Cell(argument2), _Cell(argument3), _Cell(argument4))
                                def clone():
                                    value_94 = capture0.get()
                                    value_95 = _storage._copy_e18b50ad06c684(value_94, True)
                                    value_96 = _Cell(value_95)
                                    return value_93(value_96)
                                return _Function(unit_e5be3c197458.fn____npm_cache_packages_e149b34141797f1bdf_e565ce015d, invoke, clone, state._function_code(unit_e5be3c197458.fn____npm_cache_packages_e149b34141797f1bdf_e565ce015d), (state, capture0,))
                            value_97 = _roots.keep(value_93(value_92))
                            value_98 = _Cell(value_97)
                            _stmt_stack[-1].append(value_98)
                            value_99 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSourceCallable_69742____9385e20999(state, value_86, value_87, value_88, value_89, value_90, value_98)
                            _stmt_stack[-1].append(value_99)
                            local_t2p_l6032_392143a743_99 = value_99
                            _roots.scopes[-1].append(local_t2p_l6032_392143a743_99)
                        except (_Return, _Thrown) as _stmt_error:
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
                            value_101 = local_t2p_l6030_af92ac0fac_81
                            value_102 = _Cell(value_101)
                            _stmt_stack[-1].append(value_102)
                            value_103 = local_t2p_l6031_f937c749e4_84
                            value_104 = _Cell(value_103)
                            _stmt_stack[-1].append(value_104)
                            value_105 = local_t2p_l6032_392143a743_99
                            value_106 = _Cell(value_105)
                            _stmt_stack[-1].append(value_106)
                            value_107 = _Cell(True)
                            _stmt_stack[-1].append(value_107)
                            value_108 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsSetKeyMode_350822____ffe83925bb(state, value_102, value_104, value_106, value_107)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_109 = local_t2p_l6032_392143a743_99
                        value_110 = value_109
                    value_111 = _roots.keep(value_110)
            except (_Return, _Thrown) as _stmt_error:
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
                        value_112 = local_t2p_l6020_b7742e6d12_3.get()
                        local_t2p_l6033_d3d4feccfe_112 = value_112
                        _roots.scopes[-1].append(local_t2p_l6033_d3d4feccfe_112)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    try:
                        value_114 = "unwrap"
                        value_115 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_114,))
                        local_t2p_l6034_8a60659975_115 = value_115
                        _roots.scopes[-1].append(local_t2p_l6034_8a60659975_115)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_117 = _Cell("")
                            _stmt_stack[-1].append(value_117)
                            value_118 = _Cell(0.0)
                            _stmt_stack[-1].append(value_118)
                            value_119 = _Cell("() => inst._zod.def.innerType")
                            _stmt_stack[-1].append(value_119)
                            value_120 = _Cell(False)
                            _stmt_stack[-1].append(value_120)
                            value_121 = _Cell(True)
                            _stmt_stack[-1].append(value_121)
                            value_122 = local_t2p_l6020_b7742e6d12_3.get()
                            _stmt_stack[-1].append(value_122)
                            value_123 = _Cell(value_122)
                            _stmt_stack[-1].append(value_123)
                            def value_124(capture0):
                                def invoke(argument1, argument2, argument3, argument4):
                                    return unit_8370d0d48394.fn____npm_cache_packages_e149b34141797f1bdf_b0e2e25bfe(state, capture0, _Cell(argument1), _Cell(argument2), _Cell(argument3), _Cell(argument4))
                                def clone():
                                    value_125 = capture0.get()
                                    value_126 = _storage._copy_e18b50ad06c684(value_125, True)
                                    value_127 = _Cell(value_126)
                                    return value_124(value_127)
                                return _Function(unit_8370d0d48394.fn____npm_cache_packages_e149b34141797f1bdf_b0e2e25bfe, invoke, clone, state._function_code(unit_8370d0d48394.fn____npm_cache_packages_e149b34141797f1bdf_b0e2e25bfe), (state, capture0,))
                            value_128 = _roots.keep(value_124(value_123))
                            value_129 = _Cell(value_128)
                            _stmt_stack[-1].append(value_129)
                            value_130 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSourceCallable_69742____9385e20999(state, value_117, value_118, value_119, value_120, value_121, value_129)
                            _stmt_stack[-1].append(value_130)
                            local_t2p_l6035_2f5a8918e3_130 = value_130
                            _roots.scopes[-1].append(local_t2p_l6035_2f5a8918e3_130)
                        except (_Return, _Thrown) as _stmt_error:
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
                            value_132 = local_t2p_l6033_d3d4feccfe_112
                            value_133 = _Cell(value_132)
                            _stmt_stack[-1].append(value_133)
                            value_134 = local_t2p_l6034_8a60659975_115
                            value_135 = _Cell(value_134)
                            _stmt_stack[-1].append(value_135)
                            value_136 = local_t2p_l6035_2f5a8918e3_130
                            value_137 = _Cell(value_136)
                            _stmt_stack[-1].append(value_137)
                            value_138 = _Cell(True)
                            _stmt_stack[-1].append(value_138)
                            value_139 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsSetKeyMode_350822____ffe83925bb(state, value_133, value_135, value_137, value_138)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_140 = local_t2p_l6035_2f5a8918e3_130
                        value_141 = value_140
                    value_142 = _roots.keep(value_141)
            except (_Return, _Thrown) as _stmt_error:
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
                value_143 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _roots.operands[0].append(value_143)
                return value_143
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_0e8140c74d = False
def fn____npm_cache_packages_e149b34141797f1bdf_0e8140c74d(state, local_t2p_l6359_4199fbbcae_0, local_t2p_l6360_4da2700e68_1, local_t2p_l6361_b4ef647868_2, local_t2p_l6362_b382f491e1_3, local_t2p_l6363_e0bed81098_4):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_0e8140c74d"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_0e8140c74d, unit_2e7fff15e28b
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_0e8140c74d:
        from pcc_npm_zod.units.v4.classic.schemas_9c70400467.functions import part_8 as unit_2e7fff15e28b
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_0e8140c74d = True
    with state._heap.frame(state, (local_t2p_l6359_4199fbbcae_0, local_t2p_l6360_4da2700e68_1, local_t2p_l6361_b4ef647868_2, local_t2p_l6362_b382f491e1_3, local_t2p_l6363_e0bed81098_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_6 = local_t2p_l6359_4199fbbcae_0.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = local_t2p_l6363_e0bed81098_4.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = local_t2p_l6360_4da2700e68_1.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = local_t2p_l6361_b4ef647868_2.get()
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_2e7fff15e28b.fn____npm_cache_packages_e149b34141797f1bdf_a27e76a835(state, value_7, value_9, value_11, value_13)
                _stmt_stack[-1].append(value_14)
                _roots.operands[0].append(value_14)
                return value_14
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_bd8e17c61b = False
def fn____npm_cache_packages_e149b34141797f1bdf_bd8e17c61b(state, local_t2p_l6423_8e6c104431_0, local_t2p_l6424_fe1d9a9dbc_1, local_t2p_l6425_61ff743527_2, local_t2p_l6426_276ffa1285_3):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_bd8e17c61b"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_bd8e17c61b, unit_b340f7e42b41, unit_c5fed1039dd5
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_bd8e17c61b:
        from pcc_npm_zod.units.v4.classic.schemas_9c70400467.functions import part_f as unit_b340f7e42b41
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_bd8e17c61b = True
    with state._heap.frame(state, (local_t2p_l6423_8e6c104431_0, local_t2p_l6424_fe1d9a9dbc_1, local_t2p_l6425_61ff743527_2, local_t2p_l6426_276ffa1285_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l6424_fe1d9a9dbc_1.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l6426_276ffa1285_3.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l6423_8e6c104431_0.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l6426_276ffa1285_3.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(0.0)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_12, value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = local_t2p_l6426_276ffa1285_3.get()
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(1.0)
                _stmt_stack[-1].append(value_18)
                value_19 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_17, value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = local_t2p_l6426_276ffa1285_3.get()
                _stmt_stack[-1].append(value_21)
                value_22 = _Cell(value_21)
                _stmt_stack[-1].append(value_22)
                value_23 = _Cell(2.0)
                _stmt_stack[-1].append(value_23)
                value_24 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_22, value_23)
                _stmt_stack[-1].append(value_24)
                value_25 = _Cell(value_24)
                _stmt_stack[-1].append(value_25)
                value_26 = unit_b340f7e42b41.fn____npm_cache_packages_e149b34141797f1bdf_4ee8fb5bfb(state, value_6, value_8, value_10, value_15, value_20, value_25)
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_504a85e83c = False
def fn____npm_cache_packages_e149b34141797f1bdf_504a85e83c(state, local_t2p_l6483_05606bb492_0, local_t2p_l6484_77e93202fc_1, local_t2p_l6485_30737ed228_2, local_t2p_l6486_7bebc4b6b4_3, local_t2p_l6487_cf02ae708c_4, local_t2p_l6488_453b925a86_5):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_504a85e83c"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_504a85e83c, unit_5f1acd6a945c, unit_6b5c5ea96b87, unit_a3f5c78ce292, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f3e69b8f1871
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_504a85e83c:
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from pcc_npm_zod.units.v4.core import index_0c60495e46 as unit_6b5c5ea96b87
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_504a85e83c = True
    with state._heap.frame(state, (local_t2p_l6483_05606bb492_0, local_t2p_l6484_77e93202fc_1, local_t2p_l6485_30737ed228_2, local_t2p_l6486_7bebc4b6b4_3, local_t2p_l6487_cf02ae708c_4, local_t2p_l6488_453b925a86_5,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    try:
                        value_7 = local_t2p_l6486_7bebc4b6b4_3.get()
                        local_t2p_l6489_aed169b01d_7 = value_7
                        _roots.scopes[-1].append(local_t2p_l6489_aed169b01d_7)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_9 = local_t2p_l6489_aed169b01d_7
                        value_10 = _Cell(value_9)
                        _stmt_stack[-1].append(value_10)
                        value_11 = "check"
                        value_12 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_11,))
                        _stmt_stack[-1].append(value_12)
                        value_13 = _Cell(value_12)
                        _stmt_stack[-1].append(value_13)
                        value_14 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_10, value_13)
                        _stmt_stack[-1].append(value_14)
                        local_t2p_l6490_8b7e95dee0_14 = value_14
                        _roots.scopes[-1].append(local_t2p_l6490_8b7e95dee0_14)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_16 = local_t2p_l6489_aed169b01d_7
                        value_17 = _Cell(value_16)
                        _stmt_stack[-1].append(value_17)
                        value_18 = local_t2p_l6490_8b7e95dee0_14
                        value_19 = _Cell(value_18)
                        _stmt_stack[-1].append(value_19)
                        value_20 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_17, value_19)
                        _stmt_stack[-1].append(value_20)
                        local_t2p_l6491_9ebcab9aac_20 = value_20
                        _roots.scopes[-1].append(local_t2p_l6491_9ebcab9aac_20)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_22 = local_t2p_l6491_9ebcab9aac_20
                    value_23 = _Cell(value_22)
                    _stmt_stack[-1].append(value_23)
                    value_24 = local_t2p_l6489_aed169b01d_7
                    value_25 = _Cell(value_24)
                    _stmt_stack[-1].append(value_25)
                    value_26 = local_t2p_l6490_8b7e95dee0_14
                    value_27 = _Cell(value_26)
                    _stmt_stack[-1].append(value_27)
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    value_28 = state.global____npm_cache_packages_e149b34141797f1bdf_add16e8266.get()
                                    _stmt_stack[-1].append(value_28)
                                    value_29 = _Cell(value_28)
                                    _stmt_stack[-1].append(value_29)
                                    value_30 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleGetName_7e1a8f3bbb(state, value_29)
                                    _stmt_stack[-1].append(value_30)
                                    local_t2p_l6492_d2ed868afe_30 = value_30
                                    _roots.scopes[-1].append(local_t2p_l6492_d2ed868afe_30)
                                except (_Return, _Thrown) as _stmt_error:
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
                                    value_32 = local_t2p_l6492_d2ed868afe_30
                                    value_33 = _Cell(value_32)
                                    _stmt_stack[-1].append(value_33)
                                    value_34 = "_properties"
                                    value_35 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_34,))
                                    _stmt_stack[-1].append(value_35)
                                    value_36 = _Cell(value_35)
                                    _stmt_stack[-1].append(value_36)
                                    value_37 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_33, value_36)
                                    _stmt_stack[-1].append(value_37)
                                    local_t2p_l6493_2eae37dbf2_37 = value_37
                                    _roots.scopes[-1].append(local_t2p_l6493_2eae37dbf2_37)
                                except (_Return, _Thrown) as _stmt_error:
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
                                    value_39 = local_t2p_l6492_d2ed868afe_30
                                    value_40 = _Cell(value_39)
                                    _stmt_stack[-1].append(value_40)
                                    value_41 = local_t2p_l6493_2eae37dbf2_37
                                    value_42 = _Cell(value_41)
                                    _stmt_stack[-1].append(value_42)
                                    value_43 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_40, value_42)
                                    _stmt_stack[-1].append(value_43)
                                    local_t2p_l6494_f75bec2064_43 = value_43
                                    _roots.scopes[-1].append(local_t2p_l6494_f75bec2064_43)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_45 = local_t2p_l6494_f75bec2064_43
                                value_46 = _Cell(value_45)
                                _stmt_stack[-1].append(value_46)
                                value_47 = local_t2p_l6492_d2ed868afe_30
                                value_48 = _Cell(value_47)
                                _stmt_stack[-1].append(value_48)
                                value_49 = local_t2p_l6493_2eae37dbf2_37
                                value_50 = _Cell(value_49)
                                _stmt_stack[-1].append(value_50)
                                with _roots.heap.scope_context:
                                    try:
                                        value_51 = local_t2p_l6487_cf02ae708c_4.get()
                                        value_52 = _Cell(value_51)
                                        value_53 = local_t2p_l6488_453b925a86_5.get()
                                        value_54 = _Cell(value_53)
                                        value_55 = _Vector([value_52, value_54], 2)
                                        local_t2p_l6495_b297d3fd85_55 = _roots.bind(_Cell(value_55))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_57 = _roots.keep(local_t2p_l6495_b297d3fd85_55)
                                    value_58 = value_57
                                value_59 = _Cell(value_58)
                                _stmt_stack[-1].append(value_59)
                                value_60 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_46, value_48, value_50, value_59)
                                _stmt_stack[-1].append(value_60)
                                value_61 = value_60
                            value_62 = _Cell(value_61)
                            _stmt_stack[-1].append(value_62)
                            value_63 = _roots.keep(_Vector([value_62], 1))
                            local_t2p_l6496_9dad4dc7c3_63 = _roots.bind(_Cell(value_63))
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_65 = _roots.keep(local_t2p_l6496_9dad4dc7c3_63)
                        value_66 = value_65
                    value_67 = _Cell(value_66)
                    _stmt_stack[-1].append(value_67)
                    value_68 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_23, value_25, value_27, value_67)
                    _stmt_stack[-1].append(value_68)
                    value_69 = value_68
                _roots.operands[0].append(value_69)
                return value_69
            except (_Return, _Thrown) as _stmt_error:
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
                value_70 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _roots.operands[0].append(value_70)
                return value_70
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_99740a09fa = False
def fn____npm_cache_packages_e149b34141797f1bdf_99740a09fa(state, local_t2p_l6584_628556d803_0, local_t2p_l6585_293a58fd80_1, local_t2p_l6586_ce8f251851_2, local_t2p_l6587_075d050cd2_3):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_99740a09fa"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_99740a09fa, unit_56e7b1093746, unit_c5fed1039dd5
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_99740a09fa:
        from pcc_npm_zod.units.v4.classic.schemas_9c70400467.functions import part_a as unit_56e7b1093746
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_99740a09fa = True
    with state._heap.frame(state, (local_t2p_l6584_628556d803_0, local_t2p_l6585_293a58fd80_1, local_t2p_l6586_ce8f251851_2, local_t2p_l6587_075d050cd2_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l6585_293a58fd80_1.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l6587_075d050cd2_3.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l6584_628556d803_0.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l6587_075d050cd2_3.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(0.0)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_12, value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = unit_56e7b1093746.fn____npm_cache_packages_e149b34141797f1bdf_ae0fde527c(state, value_6, value_8, value_10, value_15)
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_72824a1b3e = False
def fn____npm_cache_packages_e149b34141797f1bdf_72824a1b3e(state, local_t2p_l6592_29aec3d64d_0, local_t2p_l6593_c67825b18c_1, local_t2p_l6594_027d0df1e8_2, local_t2p_l6595_8678eb5482_3):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_72824a1b3e"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_72824a1b3e, unit_0afbff367454, unit_c5fed1039dd5
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_72824a1b3e:
        from pcc_npm_zod.units.v4.classic.schemas_9c70400467.functions import part_4 as unit_0afbff367454
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_72824a1b3e = True
    with state._heap.frame(state, (local_t2p_l6592_29aec3d64d_0, local_t2p_l6593_c67825b18c_1, local_t2p_l6594_027d0df1e8_2, local_t2p_l6595_8678eb5482_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l6593_c67825b18c_1.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l6595_8678eb5482_3.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l6592_29aec3d64d_0.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l6595_8678eb5482_3.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(0.0)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_12, value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = unit_0afbff367454.fn____npm_cache_packages_e149b34141797f1bdf_82e2d06565(state, value_6, value_8, value_10, value_15)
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_4cdc0fd32d = False
def fn____npm_cache_packages_e149b34141797f1bdf_4cdc0fd32d(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_4cdc0fd32d"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_4cdc0fd32d, unit_8919bab78af2, unit_8bbb157562b1
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_4cdc0fd32d:
        from pcc_npm_zod.units.v4.classic.schemas_9c70400467.functions import part_7 as unit_8919bab78af2
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_4cdc0fd32d = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = _Cell("___npm_cache_packages_e149b34141797f1bdf7181e56e30667a353ec3e85b0e7585c78692f24071ee73c11dc3b64aa3dba401bcb276dd83e5ec7b8a5179f47df2182316020c088fd484_package_v4_classic_schemas_js:12792")
                _stmt_stack[-1].append(value_1)
                value_2 = _Cell("uuidv7")
                _stmt_stack[-1].append(value_2)
                value_3 = _Cell(1.0)
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell("function uuidv7(params) {\n    return core._uuidv7(ZodUUID, params);\n}")
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(True)
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(True)
                _stmt_stack[-1].append(value_6)
                def value_7():
                    def invoke(argument0, argument1, argument2, argument3):
                        return unit_8919bab78af2.fn____npm_cache_packages_e149b34141797f1bdf_c7066692f2(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                    def clone():
                        return value_7()
                    return _Function(unit_8919bab78af2.fn____npm_cache_packages_e149b34141797f1bdf_c7066692f2, invoke, clone, state._function_code(unit_8919bab78af2.fn____npm_cache_packages_e149b34141797f1bdf_c7066692f2), (state, ))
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_790eace3b2 = False
def fn____npm_cache_packages_e149b34141797f1bdf_790eace3b2(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_790eace3b2"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_790eace3b2, unit_00eb3e0eb282
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_790eace3b2:
        from pcc_npm_zod.units.v4.classic import schemas_9c70400467 as unit_00eb3e0eb282
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_790eace3b2 = True
    with state._heap.lock:
        _leaf_result = None
        try:
            value_1 = state.global____npm_cache_packages_e149b34141797f1bdf_e55ca83f7f.get()
            _leaf_result = value_1
            return _leaf_result
        finally:
            state._heap.poll((state, _leaf_result))

_linked_fn____npm_cache_packages_e149b34141797f1bdf_f6ab347a9f = False
def fn____npm_cache_packages_e149b34141797f1bdf_f6ab347a9f(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_f6ab347a9f"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_f6ab347a9f, unit_8bbb157562b1, unit_e53d153a4575
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_f6ab347a9f:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_npm_zod.units.v4.classic.schemas_9c70400467.functions import part_b as unit_e53d153a4575
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_f6ab347a9f = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = _Cell("___npm_cache_packages_e149b34141797f1bdf7181e56e30667a353ec3e85b0e7585c78692f24071ee73c11dc3b64aa3dba401bcb276dd83e5ec7b8a5179f47df2182316020c088fd484_package_v4_classic_schemas_js:14804")
                _stmt_stack[-1].append(value_1)
                value_2 = _Cell("cuid2")
                _stmt_stack[-1].append(value_2)
                value_3 = _Cell(1.0)
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell("function cuid2(params) {\n    return core._cuid2(ZodCUID2, params);\n}")
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(True)
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(True)
                _stmt_stack[-1].append(value_6)
                def value_7():
                    def invoke(argument0, argument1, argument2, argument3):
                        return unit_e53d153a4575.fn____npm_cache_packages_e149b34141797f1bdf_8c986d9e38(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                    def clone():
                        return value_7()
                    return _Function(unit_e53d153a4575.fn____npm_cache_packages_e149b34141797f1bdf_8c986d9e38, invoke, clone, state._function_code(unit_e53d153a4575.fn____npm_cache_packages_e149b34141797f1bdf_8c986d9e38), (state, ))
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_21b508f9c8 = False
def fn____npm_cache_packages_e149b34141797f1bdf_21b508f9c8(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_21b508f9c8"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_21b508f9c8, unit_8bbb157562b1, unit_b340f7e42b41
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_21b508f9c8:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_npm_zod.units.v4.classic.schemas_9c70400467.functions import part_f as unit_b340f7e42b41
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_21b508f9c8 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = _Cell("___npm_cache_packages_e149b34141797f1bdf7181e56e30667a353ec3e85b0e7585c78692f24071ee73c11dc3b64aa3dba401bcb276dd83e5ec7b8a5179f47df2182316020c088fd484_package_v4_classic_schemas_js:15079")
                _stmt_stack[-1].append(value_1)
                value_2 = _Cell("ulid")
                _stmt_stack[-1].append(value_2)
                value_3 = _Cell(1.0)
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell("function ulid(params) {\n    return core._ulid(ZodULID, params);\n}")
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(True)
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(True)
                _stmt_stack[-1].append(value_6)
                def value_7():
                    def invoke(argument0, argument1, argument2, argument3):
                        return unit_b340f7e42b41.fn____npm_cache_packages_e149b34141797f1bdf_a9240651fa(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                    def clone():
                        return value_7()
                    return _Function(unit_b340f7e42b41.fn____npm_cache_packages_e149b34141797f1bdf_a9240651fa, invoke, clone, state._function_code(unit_b340f7e42b41.fn____npm_cache_packages_e149b34141797f1bdf_a9240651fa), (state, ))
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_df08ca62c2 = False
def fn____npm_cache_packages_e149b34141797f1bdf_df08ca62c2(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_df08ca62c2"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_df08ca62c2, unit_00eb3e0eb282
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_df08ca62c2:
        from pcc_npm_zod.units.v4.classic import schemas_9c70400467 as unit_00eb3e0eb282
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_df08ca62c2 = True
    with state._heap.lock:
        _leaf_result = None
        try:
            value_1 = state.global____npm_cache_packages_e149b34141797f1bdf_67dc1cbc30.get()
            _leaf_result = value_1
            return _leaf_result
        finally:
            state._heap.poll((state, _leaf_result))

_linked_fn____npm_cache_packages_e149b34141797f1bdf_059e711f65 = False
def fn____npm_cache_packages_e149b34141797f1bdf_059e711f65(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_059e711f65"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_059e711f65, unit_8bbb157562b1, unit_e53d153a4575
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_059e711f65:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_npm_zod.units.v4.classic.schemas_9c70400467.functions import part_b as unit_e53d153a4575
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_059e711f65 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = _Cell("___npm_cache_packages_e149b34141797f1bdf7181e56e30667a353ec3e85b0e7585c78692f24071ee73c11dc3b64aa3dba401bcb276dd83e5ec7b8a5179f47df2182316020c088fd484_package_v4_classic_schemas_js:19254")
                _stmt_stack[-1].append(value_1)
                value_2 = _Cell("currencyCode")
                _stmt_stack[-1].append(value_2)
                value_3 = _Cell(1.0)
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell("function currencyCode(_params) {\n    return core._stringFormat(ZodCustomStringFormat, \"currency_code\", regexes.currencyCode, _params);\n}")
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(True)
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(True)
                _stmt_stack[-1].append(value_6)
                def value_7():
                    def invoke(argument0, argument1, argument2, argument3):
                        return unit_e53d153a4575.fn____npm_cache_packages_e149b34141797f1bdf_ec76b2b9c5(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                    def clone():
                        return value_7()
                    return _Function(unit_e53d153a4575.fn____npm_cache_packages_e149b34141797f1bdf_ec76b2b9c5, invoke, clone, state._function_code(unit_e53d153a4575.fn____npm_cache_packages_e149b34141797f1bdf_ec76b2b9c5), (state, ))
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_cd94318e42 = False
def fn____npm_cache_packages_e149b34141797f1bdf_cd94318e42(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_cd94318e42"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_cd94318e42, unit_8bbb157562b1, unit_a5207ceb8459
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_cd94318e42:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_npm_zod.units.v4.classic.schemas_9c70400467.functions import part_e as unit_a5207ceb8459
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_cd94318e42 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = _Cell("___npm_cache_packages_e149b34141797f1bdf7181e56e30667a353ec3e85b0e7585c78692f24071ee73c11dc3b64aa3dba401bcb276dd83e5ec7b8a5179f47df2182316020c088fd484_package_v4_classic_schemas_js:21926")
                _stmt_stack[-1].append(value_1)
                value_2 = _Cell("number")
                _stmt_stack[-1].append(value_2)
                value_3 = _Cell(1.0)
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell("function number(params) {\n    return core._number(ZodNumber, params);\n}")
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(True)
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(True)
                _stmt_stack[-1].append(value_6)
                def value_7():
                    def invoke(argument0, argument1, argument2, argument3):
                        return unit_a5207ceb8459.fn____npm_cache_packages_e149b34141797f1bdf_9f311b1f7d(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                    def clone():
                        return value_7()
                    return _Function(unit_a5207ceb8459.fn____npm_cache_packages_e149b34141797f1bdf_9f311b1f7d, invoke, clone, state._function_code(unit_a5207ceb8459.fn____npm_cache_packages_e149b34141797f1bdf_9f311b1f7d), (state, ))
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_f94b648376 = False
def fn____npm_cache_packages_e149b34141797f1bdf_f94b648376(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_f94b648376"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_f94b648376, unit_828088ed5a09, unit_8bbb157562b1
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_f94b648376:
        from pcc_npm_zod.units.v4.classic.schemas_9c70400467.functions import part_d as unit_828088ed5a09
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_f94b648376 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = _Cell("___npm_cache_packages_e149b34141797f1bdf7181e56e30667a353ec3e85b0e7585c78692f24071ee73c11dc3b64aa3dba401bcb276dd83e5ec7b8a5179f47df2182316020c088fd484_package_v4_classic_schemas_js:22435")
                _stmt_stack[-1].append(value_1)
                value_2 = _Cell("int32")
                _stmt_stack[-1].append(value_2)
                value_3 = _Cell(1.0)
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell("function int32(params) {\n    return core._int32(ZodNumberFormat, params);\n}")
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(True)
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(True)
                _stmt_stack[-1].append(value_6)
                def value_7():
                    def invoke(argument0, argument1, argument2, argument3):
                        return unit_828088ed5a09.fn____npm_cache_packages_e149b34141797f1bdf_83f99405ba(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                    def clone():
                        return value_7()
                    return _Function(unit_828088ed5a09.fn____npm_cache_packages_e149b34141797f1bdf_83f99405ba, invoke, clone, state._function_code(unit_828088ed5a09.fn____npm_cache_packages_e149b34141797f1bdf_83f99405ba), (state, ))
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_ac677369d0 = False
def fn____npm_cache_packages_e149b34141797f1bdf_ac677369d0(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_ac677369d0"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_ac677369d0, unit_1b50368bf055, unit_8bbb157562b1
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_ac677369d0:
        from pcc_npm_zod.units.v4.classic.schemas_9c70400467.functions import part_0 as unit_1b50368bf055
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_ac677369d0 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = _Cell("___npm_cache_packages_e149b34141797f1bdf7181e56e30667a353ec3e85b0e7585c78692f24071ee73c11dc3b64aa3dba401bcb276dd83e5ec7b8a5179f47df2182316020c088fd484_package_v4_classic_schemas_js:24449")
                _stmt_stack[-1].append(value_1)
                value_2 = _Cell("bigint")
                _stmt_stack[-1].append(value_2)
                value_3 = _Cell(1.0)
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell("function bigint(params) {\n    return core._bigint(ZodBigInt, params);\n}")
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(True)
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(True)
                _stmt_stack[-1].append(value_6)
                def value_7():
                    def invoke(argument0, argument1, argument2, argument3):
                        return unit_1b50368bf055.fn____npm_cache_packages_e149b34141797f1bdf_c75e7dcc33(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                    def clone():
                        return value_7()
                    return _Function(unit_1b50368bf055.fn____npm_cache_packages_e149b34141797f1bdf_c75e7dcc33, invoke, clone, state._function_code(unit_1b50368bf055.fn____npm_cache_packages_e149b34141797f1bdf_c75e7dcc33), (state, ))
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_6f8f383f99 = False
def fn____npm_cache_packages_e149b34141797f1bdf_6f8f383f99(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_6f8f383f99"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_6f8f383f99, unit_00eb3e0eb282
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_6f8f383f99:
        from pcc_npm_zod.units.v4.classic import schemas_9c70400467 as unit_00eb3e0eb282
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_6f8f383f99 = True
    with state._heap.lock:
        _leaf_result = None
        try:
            value_1 = state.global____npm_cache_packages_e149b34141797f1bdf_7a13ff54be.get()
            _leaf_result = value_1
            return _leaf_result
        finally:
            state._heap.poll((state, _leaf_result))

_linked_fn____npm_cache_packages_e149b34141797f1bdf_5d59e989b7 = False
def fn____npm_cache_packages_e149b34141797f1bdf_5d59e989b7(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_5d59e989b7"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_5d59e989b7, unit_8bbb157562b1, unit_c2860a9a99e2
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_5d59e989b7:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_npm_zod.units.v4.classic.schemas_9c70400467.functions import part_1 as unit_c2860a9a99e2
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_5d59e989b7 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = _Cell("___npm_cache_packages_e149b34141797f1bdf7181e56e30667a353ec3e85b0e7585c78692f24071ee73c11dc3b64aa3dba401bcb276dd83e5ec7b8a5179f47df2182316020c088fd484_package_v4_classic_schemas_js:32745")
                _stmt_stack[-1].append(value_1)
                value_2 = _Cell("discriminatedUnion")
                _stmt_stack[-1].append(value_2)
                value_3 = _Cell(3.0)
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell("function discriminatedUnion(discriminator, options, params) {\n    // const [options, params] = args;\n    return new ZodDiscriminatedUnion({\n        type: \"union\",\n        options: options,\n        discriminator,\n        ...util.normalizeParams(params),\n    });\n}")
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(True)
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(True)
                _stmt_stack[-1].append(value_6)
                def value_7():
                    def invoke(argument0, argument1, argument2, argument3):
                        return unit_c2860a9a99e2.fn____npm_cache_packages_e149b34141797f1bdf_a9e80f81cb(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                    def clone():
                        return value_7()
                    return _Function(unit_c2860a9a99e2.fn____npm_cache_packages_e149b34141797f1bdf_a9e80f81cb, invoke, clone, state._function_code(unit_c2860a9a99e2.fn____npm_cache_packages_e149b34141797f1bdf_a9e80f81cb), (state, ))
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_7108fc7bac = False
def fn____npm_cache_packages_e149b34141797f1bdf_7108fc7bac(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_7108fc7bac"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_7108fc7bac, unit_00eb3e0eb282
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_7108fc7bac:
        from pcc_npm_zod.units.v4.classic import schemas_9c70400467 as unit_00eb3e0eb282
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_7108fc7bac = True
    with state._heap.lock:
        _leaf_result = None
        try:
            value_1 = state.global____npm_cache_packages_e149b34141797f1bdf_65186caaaa.get()
            _leaf_result = value_1
            return _leaf_result
        finally:
            state._heap.poll((state, _leaf_result))

_linked_fn____npm_cache_packages_e149b34141797f1bdf_23f2411dab = False
def fn____npm_cache_packages_e149b34141797f1bdf_23f2411dab(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_23f2411dab"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_23f2411dab, unit_00eb3e0eb282
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_23f2411dab:
        from pcc_npm_zod.units.v4.classic import schemas_9c70400467 as unit_00eb3e0eb282
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_23f2411dab = True
    with state._heap.lock:
        _leaf_result = None
        try:
            value_1 = state.global____npm_cache_packages_e149b34141797f1bdf_1615b1dd05.get()
            _leaf_result = value_1
            return _leaf_result
        finally:
            state._heap.poll((state, _leaf_result))

_linked_fn____npm_cache_packages_e149b34141797f1bdf_115694fad3 = False
def fn____npm_cache_packages_e149b34141797f1bdf_115694fad3(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_115694fad3"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_115694fad3, unit_00eb3e0eb282
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_115694fad3:
        from pcc_npm_zod.units.v4.classic import schemas_9c70400467 as unit_00eb3e0eb282
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_115694fad3 = True
    with state._heap.lock:
        _leaf_result = None
        try:
            value_1 = state.global____npm_cache_packages_e149b34141797f1bdf_78e869dc66.get()
            _leaf_result = value_1
            return _leaf_result
        finally:
            state._heap.poll((state, _leaf_result))

_linked_fn____npm_cache_packages_e149b34141797f1bdf_c567bf2902 = False
def fn____npm_cache_packages_e149b34141797f1bdf_c567bf2902(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_c567bf2902"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_c567bf2902, unit_8919bab78af2, unit_8bbb157562b1
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_c567bf2902:
        from pcc_npm_zod.units.v4.classic.schemas_9c70400467.functions import part_7 as unit_8919bab78af2
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_c567bf2902 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = _Cell("___npm_cache_packages_e149b34141797f1bdf7181e56e30667a353ec3e85b0e7585c78692f24071ee73c11dc3b64aa3dba401bcb276dd83e5ec7b8a5179f47df2182316020c088fd484_package_v4_classic_schemas_js:47899")
                _stmt_stack[-1].append(value_1)
                value_2 = _Cell("codec")
                _stmt_stack[-1].append(value_2)
                value_3 = _Cell(3.0)
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell("function codec(in_, out, params) {\n    return new ZodCodec({\n        type: \"pipe\",\n        in: in_,\n        out: out,\n        transform: params.decode,\n        reverseTransform: params.encode,\n    });\n}")
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(True)
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(True)
                _stmt_stack[-1].append(value_6)
                def value_7():
                    def invoke(argument0, argument1, argument2, argument3):
                        return unit_8919bab78af2.fn____npm_cache_packages_e149b34141797f1bdf_a3ac496654(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                    def clone():
                        return value_7()
                    return _Function(unit_8919bab78af2.fn____npm_cache_packages_e149b34141797f1bdf_a3ac496654, invoke, clone, state._function_code(unit_8919bab78af2.fn____npm_cache_packages_e149b34141797f1bdf_a3ac496654), (state, ))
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_77f9d751d6 = False
def fn____npm_cache_packages_e149b34141797f1bdf_77f9d751d6(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_77f9d751d6"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_77f9d751d6, unit_8370d0d48394, unit_8bbb157562b1
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_77f9d751d6:
        from pcc_npm_zod.units.v4.classic.schemas_9c70400467.functions import part_5 as unit_8370d0d48394
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_77f9d751d6 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = _Cell("___npm_cache_packages_e149b34141797f1bdf7181e56e30667a353ec3e85b0e7585c78692f24071ee73c11dc3b64aa3dba401bcb276dd83e5ec7b8a5179f47df2182316020c088fd484_package_v4_classic_schemas_js:50213")
                _stmt_stack[-1].append(value_1)
                value_2 = _Cell("promise")
                _stmt_stack[-1].append(value_2)
                value_3 = _Cell(1.0)
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell("function promise(innerType) {\n    return new ZodPromise({\n        type: \"promise\",\n        innerType: innerType,\n    });\n}")
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(True)
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(True)
                _stmt_stack[-1].append(value_6)
                def value_7():
                    def invoke(argument0, argument1, argument2, argument3):
                        return unit_8370d0d48394.fn____npm_cache_packages_e149b34141797f1bdf_e2d4920e4e(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                    def clone():
                        return value_7()
                    return _Function(unit_8370d0d48394.fn____npm_cache_packages_e149b34141797f1bdf_e2d4920e4e, invoke, clone, state._function_code(unit_8370d0d48394.fn____npm_cache_packages_e149b34141797f1bdf_e2d4920e4e), (state, ))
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_3620647c9f = False
def fn____npm_cache_packages_e149b34141797f1bdf_3620647c9f(state, local_t2p_l6840_d19d45e9ab_0, local_t2p_l6841_6fb87f4140_1, local_t2p_l6842_6a1ce12894_2, local_t2p_l6843_050d438111_3):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_3620647c9f"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_3620647c9f, unit_c2860a9a99e2, unit_c5fed1039dd5
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_3620647c9f:
        from pcc_npm_zod.units.v4.classic.schemas_9c70400467.functions import part_1 as unit_c2860a9a99e2
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_3620647c9f = True
    with state._heap.frame(state, (local_t2p_l6840_d19d45e9ab_0, local_t2p_l6841_6fb87f4140_1, local_t2p_l6842_6a1ce12894_2, local_t2p_l6843_050d438111_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l6841_6fb87f4140_1.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l6843_050d438111_3.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l6840_d19d45e9ab_0.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l6843_050d438111_3.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(0.0)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_12, value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = unit_c2860a9a99e2.fn____npm_cache_packages_e149b34141797f1bdf_929d66ac76(state, value_6, value_8, value_10, value_15)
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_bbc55a5a34 = False
def fn____npm_cache_packages_e149b34141797f1bdf_bbc55a5a34(state, local_t2p_l6856_5c000134b8_0, local_t2p_l6857_6be4b83921_1, local_t2p_l6858_75ef1eec5f_2, local_t2p_l6859_30f5a11ef5_3):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_bbc55a5a34"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_bbc55a5a34, unit_a35211fef9ef, unit_c5fed1039dd5
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_bbc55a5a34:
        from pcc_npm_zod.units.v4.classic.schemas_9c70400467.functions import part_9 as unit_a35211fef9ef
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_bbc55a5a34 = True
    with state._heap.frame(state, (local_t2p_l6856_5c000134b8_0, local_t2p_l6857_6be4b83921_1, local_t2p_l6858_75ef1eec5f_2, local_t2p_l6859_30f5a11ef5_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l6857_6be4b83921_1.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l6859_30f5a11ef5_3.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l6856_5c000134b8_0.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l6859_30f5a11ef5_3.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(0.0)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_12, value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = local_t2p_l6859_30f5a11ef5_3.get()
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(1.0)
                _stmt_stack[-1].append(value_18)
                value_19 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_17, value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = unit_a35211fef9ef.fn____npm_cache_packages_e149b34141797f1bdf_b0aa566f45(state, value_6, value_8, value_10, value_15, value_20)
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_cd254c882a = False
def fn____npm_cache_packages_e149b34141797f1bdf_cd254c882a(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_cd254c882a"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_cd254c882a, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_cd254c882a:
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_cd254c882a = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = _Cell("ZodCUID")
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_14c1d55147 = False
def fn____npm_cache_packages_e149b34141797f1bdf_14c1d55147(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_14c1d55147"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_14c1d55147, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_14c1d55147:
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_14c1d55147 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = _Cell("ZodMAC")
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_05fcaed3f5 = False
def fn____npm_cache_packages_e149b34141797f1bdf_05fcaed3f5(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_05fcaed3f5"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_05fcaed3f5, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_05fcaed3f5:
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_05fcaed3f5 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = _Cell("ZodBase64")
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_2e79e1bc1f = False
def fn____npm_cache_packages_e149b34141797f1bdf_2e79e1bc1f(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_2e79e1bc1f"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_2e79e1bc1f, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_2e79e1bc1f:
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_2e79e1bc1f = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = _Cell("ZodBase64URL")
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_be629a24f1 = False
def fn____npm_cache_packages_e149b34141797f1bdf_be629a24f1(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_be629a24f1"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_be629a24f1, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_be629a24f1:
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_be629a24f1 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = _Cell("ZodCustomStringFormat")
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_f2bae6f9f6 = False
def fn____npm_cache_packages_e149b34141797f1bdf_f2bae6f9f6(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_f2bae6f9f6"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_f2bae6f9f6, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_f2bae6f9f6:
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_f2bae6f9f6 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = _Cell("ZodAny")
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_725f5131f3 = False
def fn____npm_cache_packages_e149b34141797f1bdf_725f5131f3(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_725f5131f3"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_725f5131f3, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_725f5131f3:
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_725f5131f3 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = _Cell("ZodUnknown")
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_c9caf96428 = False
def fn____npm_cache_packages_e149b34141797f1bdf_c9caf96428(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_c9caf96428"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_c9caf96428, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_c9caf96428:
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_c9caf96428 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = _Cell("ZodArray")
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_36775bdadb = False
def fn____npm_cache_packages_e149b34141797f1bdf_36775bdadb(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_36775bdadb"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_36775bdadb, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_36775bdadb:
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_36775bdadb = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = _Cell("ZodTemplateLiteral")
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
