# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_npm_immer._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_npm_immer import _values as _storage
_linked_fn____npm_cache_packages_77ff974cddf37ce0f2_397a4a4734 = False
def fn____npm_cache_packages_77ff974cddf37ce0f2_397a4a4734(state, local_t2p_l164_eedf7b2887_0, local_t2p_l165_e9f40e69ab_1, local_t2p_l166_17780fbaaa_2, local_t2p_l167_539316a31d_3):
    "Generated function: fn____npm_cache_packages_77ff974cddf37ce0f2_397a4a4734"
    global _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_397a4a4734, unit_978244ecfe9e, unit_ac73ed8aef22, unit_d79bc5f7d0bd
    if not _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_397a4a4734:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_397a4a4734 = True
    with state._heap.frame(state, (local_t2p_l164_eedf7b2887_0, local_t2p_l165_e9f40e69ab_1, local_t2p_l166_17780fbaaa_2, local_t2p_l167_539316a31d_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_5 = local_t2p_l167_539316a31d_3.get()
                        _stmt_stack[-1].append(value_5)
                        value_6 = _Cell(value_5)
                        _stmt_stack[-1].append(value_6)
                        value_7 = _Cell("copy_")
                        _stmt_stack[-1].append(value_7)
                        value_8 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_6, value_7)
                        _stmt_stack[-1].append(value_8)
                        local_t2p_l168_b0cb593167_8 = value_8
                        _roots.scopes[-1].append(local_t2p_l168_b0cb593167_8)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_10 = local_t2p_l168_b0cb593167_8
                    value_11 = _Cell(value_10)
                    _stmt_stack[-1].append(value_11)
                    value_12 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_11)
                    if value_12:
                        value_14 = local_t2p_l168_b0cb593167_8
                        value_13 = value_14
                    else:
                        value_15 = local_t2p_l167_539316a31d_3.get()
                        _stmt_stack[-1].append(value_15)
                        value_16 = _Cell(value_15)
                        _stmt_stack[-1].append(value_16)
                        value_17 = _Cell("base_")
                        _stmt_stack[-1].append(value_17)
                        value_18 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_16, value_17)
                        _stmt_stack[-1].append(value_18)
                        value_13 = value_18
                    value_19 = _roots.keep(value_13)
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
            try:
                value_20 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _roots.operands[0].append(value_20)
                return value_20
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn____npm_cache_packages_77ff974cddf37ce0f2_32d93cf971 = False
def fn____npm_cache_packages_77ff974cddf37ce0f2_32d93cf971(state, local_t2p_l943_4bfd2f2df0_0, local_t2p_l944_216d3a158f_1, local_t2p_l945_8ae1cd3c16_2, local_t2p_l946_98d75d0a2a_3):
    "Generated function: fn____npm_cache_packages_77ff974cddf37ce0f2_32d93cf971"
    global _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_32d93cf971, unit_2bc0b27e3f94, unit_c5fed1039dd5
    if not _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_32d93cf971:
        from pcc_npm_immer.units.dist.immer_de4d652390.functions import part_f as unit_2bc0b27e3f94
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_32d93cf971 = True
    with state._heap.frame(state, (local_t2p_l943_4bfd2f2df0_0, local_t2p_l944_216d3a158f_1, local_t2p_l945_8ae1cd3c16_2, local_t2p_l946_98d75d0a2a_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l944_216d3a158f_1.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l946_98d75d0a2a_3.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l943_4bfd2f2df0_0.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l946_98d75d0a2a_3.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(0.0)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_12, value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = local_t2p_l946_98d75d0a2a_3.get()
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(1.0)
                _stmt_stack[-1].append(value_18)
                value_19 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_17, value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = local_t2p_l946_98d75d0a2a_3.get()
                _stmt_stack[-1].append(value_21)
                value_22 = _Cell(value_21)
                _stmt_stack[-1].append(value_22)
                value_23 = _Cell(2.0)
                _stmt_stack[-1].append(value_23)
                value_24 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_22, value_23)
                _stmt_stack[-1].append(value_24)
                value_25 = _Cell(value_24)
                _stmt_stack[-1].append(value_25)
                value_26 = unit_2bc0b27e3f94.fn____npm_cache_packages_77ff974cddf37ce0f2_0f9a03197b(state, value_6, value_8, value_10, value_15, value_20, value_25)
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

_linked_fn____npm_cache_packages_77ff974cddf37ce0f2_d3a6255d57 = False
def fn____npm_cache_packages_77ff974cddf37ce0f2_d3a6255d57(state, local_t2p_l955_ed4038ec66_0, local_t2p_l956_b36f784e82_1, local_t2p_l957_c869e195b8_2, local_t2p_l958_98f1915cd5_3):
    "Generated function: fn____npm_cache_packages_77ff974cddf37ce0f2_d3a6255d57"
    global _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_d3a6255d57, unit_c5fed1039dd5, unit_e2be5241c219
    if not _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_d3a6255d57:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_npm_immer.units.dist.immer_de4d652390.functions import part_e as unit_e2be5241c219
        _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_d3a6255d57 = True
    with state._heap.frame(state, (local_t2p_l955_ed4038ec66_0, local_t2p_l956_b36f784e82_1, local_t2p_l957_c869e195b8_2, local_t2p_l958_98f1915cd5_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l956_b36f784e82_1.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l958_98f1915cd5_3.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l955_ed4038ec66_0.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l958_98f1915cd5_3.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(0.0)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_12, value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = local_t2p_l958_98f1915cd5_3.get()
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(1.0)
                _stmt_stack[-1].append(value_18)
                value_19 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_17, value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = unit_e2be5241c219.fn____npm_cache_packages_77ff974cddf37ce0f2_77948202ae(state, value_6, value_8, value_10, value_15, value_20)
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

_linked_fn____npm_cache_packages_77ff974cddf37ce0f2_4acca3f6f1 = False
def fn____npm_cache_packages_77ff974cddf37ce0f2_4acca3f6f1(state, local_t2p_l982_9f3ce3e41f_0, local_t2p_l983_a39571ced0_1, local_t2p_l984_4cbc439eff_2, local_t2p_l985_b7ab385b8e_3, local_t2p_l986_7abf4359b2_4, local_t2p_l987_128bf4d0e4_5):
    "Generated function: fn____npm_cache_packages_77ff974cddf37ce0f2_4acca3f6f1"
    global _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_4acca3f6f1, unit_232313f05355, unit_51fda80c043a, unit_76991e6ba1af, unit_8bbb157562b1, unit_d79bc5f7d0bd
    if not _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_4acca3f6f1:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_npm_immer.units.dist.immer_de4d652390.functions import part_4 as unit_76991e6ba1af
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_4acca3f6f1 = True
    with state._heap.frame(state, (local_t2p_l982_9f3ce3e41f_0, local_t2p_l983_a39571ced0_1, local_t2p_l984_4cbc439eff_2, local_t2p_l985_b7ab385b8e_3, local_t2p_l986_7abf4359b2_4, local_t2p_l987_128bf4d0e4_5,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_7 = _Cell("___npm_cache_packages_77ff974cddf37ce0f28ebf3d80cde63ead56357d81f2962cbbb78e462b5dc32036b01b9b9d397795a625064e2c5d8e4551ae6a4d91810cf2480956efab38e56f_package_dist_immer_mjs:4647")
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell("latest")
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(1.0)
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell("")
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(True)
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(True)
                _stmt_stack[-1].append(value_12)
                def value_13():
                    def invoke(argument0, argument1, argument2, argument3):
                        return unit_76991e6ba1af.fn____npm_cache_packages_77ff974cddf37ce0f2_188bc59231(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                    def clone():
                        return value_13()
                    return _Function(unit_76991e6ba1af.fn____npm_cache_packages_77ff974cddf37ce0f2_188bc59231, invoke, clone, state._function_code(unit_76991e6ba1af.fn____npm_cache_packages_77ff974cddf37ce0f2_188bc59231), (state, ))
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
                    try:
                        value_20 = local_t2p_l986_7abf4359b2_4.get()
                        value_21 = _Cell(value_20)
                        value_22 = _Vector([value_21], 1)
                        local_t2p_l988_22dce53925_22 = _roots.bind(_Cell(value_22))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_24 = _roots.keep(local_t2p_l988_22dce53925_22)
                    value_25 = value_24
                value_26 = _Cell(value_25)
                _stmt_stack[-1].append(value_26)
                value_27 = _Cell("latest")
                _stmt_stack[-1].append(value_27)
                value_28 = _Cell(True)
                _stmt_stack[-1].append(value_28)
                value_29 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_17, value_19, value_26, value_27, value_28)
                _stmt_stack[-1].append(value_29)
                value_30 = _Cell(value_29)
                _stmt_stack[-1].append(value_30)
                value_31 = local_t2p_l987_128bf4d0e4_5.get()
                _stmt_stack[-1].append(value_31)
                value_32 = _Cell(value_31)
                _stmt_stack[-1].append(value_32)
                value_33 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsIn_395481____1ba714026b(state, value_30, value_32)
                value_34 = value_33
                value_35 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_34,))
                _stmt_stack[-1].append(value_35)
                _roots.operands[0].append(value_35)
                return value_35
            except (_Return, _Thrown) as _stmt_error:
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
                value_36 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _roots.operands[0].append(value_36)
                return value_36
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn____npm_cache_packages_77ff974cddf37ce0f2_3f085fc423 = False
def fn____npm_cache_packages_77ff974cddf37ce0f2_3f085fc423(state, local_t2p_l1165_8bd52573a1_0, local_t2p_l1166_b1b476dc6f_1, local_t2p_l1167_fd2efa5cf4_2, local_t2p_l1168_3f78e27409_3):
    "Generated function: fn____npm_cache_packages_77ff974cddf37ce0f2_3f085fc423"
    global _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_3f085fc423, unit_2bc0b27e3f94, unit_c5fed1039dd5
    if not _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_3f085fc423:
        from pcc_npm_immer.units.dist.immer_de4d652390.functions import part_f as unit_2bc0b27e3f94
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_3f085fc423 = True
    with state._heap.frame(state, (local_t2p_l1165_8bd52573a1_0, local_t2p_l1166_b1b476dc6f_1, local_t2p_l1167_fd2efa5cf4_2, local_t2p_l1168_3f78e27409_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l1168_3f78e27409_3.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l1165_8bd52573a1_0.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l1166_b1b476dc6f_1.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l1168_3f78e27409_3.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(0.0)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_12, value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = local_t2p_l1168_3f78e27409_3.get()
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(1.0)
                _stmt_stack[-1].append(value_18)
                value_19 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_17, value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = unit_2bc0b27e3f94.fn____npm_cache_packages_77ff974cddf37ce0f2_874818a40c(state, value_6, value_8, value_10, value_15, value_20)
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

_linked_fn____npm_cache_packages_77ff974cddf37ce0f2_0968872292 = False
def fn____npm_cache_packages_77ff974cddf37ce0f2_0968872292(state, local_t2p_l1218_4fbac1cb27_0, local_t2p_l1219_c8cb06d6da_1, local_t2p_l1220_2a7be5cfb2_2):
    "Generated function: fn____npm_cache_packages_77ff974cddf37ce0f2_0968872292"
    global _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_0968872292, unit_014911dcc996, unit_232313f05355, unit_29c5323b51b8, unit_76991e6ba1af, unit_7b3fe7ddb961, unit_8bbb157562b1, unit_92e2750ee2ae, unit_978244ecfe9e, unit_9efdf695ef3d, unit_a28d0c353178, unit_ac73ed8aef22, unit_c3722fe670d9, unit_d3902b21be09, unit_d79bc5f7d0bd, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_0968872292:
        from pcc_npm_immer.units.dist import immer_de4d652390 as unit_014911dcc996
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_npm_immer.units.dist.immer_de4d652390.functions import part_6 as unit_29c5323b51b8
        from pcc_npm_immer.units.dist.immer_de4d652390.functions import part_4 as unit_76991e6ba1af
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_npm_immer.units.dist.immer_de4d652390.functions import part_b as unit_92e2750ee2ae
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_npm_immer.units.dist.immer_de4d652390.functions import part_3 as unit_9efdf695ef3d
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_npm_immer.units.dist.immer_de4d652390.functions import part_7 as unit_c3722fe670d9
        from pcc_npm_immer.units.dist.immer_de4d652390.functions import part_0 as unit_d3902b21be09
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_0968872292 = True
    with state._heap.frame(state, (local_t2p_l1218_4fbac1cb27_0, local_t2p_l1219_c8cb06d6da_1, local_t2p_l1220_2a7be5cfb2_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_4 = _Cell("scope")
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(False)
                _stmt_stack[-1].append(value_5)
                value_6 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_4, value_5)
                _stmt_stack[-1].append(value_6)
                local_t2p_l1221_e72ebc42ad_6 = value_6
                _roots.scopes[-1].append(local_t2p_l1221_e72ebc42ad_6)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_8 = _Cell("proxy")
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(False)
                _stmt_stack[-1].append(value_9)
                value_10 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_8, value_9)
                _stmt_stack[-1].append(value_10)
                local_t2p_l1222_94c6521933_10 = value_10
                _roots.scopes[-1].append(local_t2p_l1222_94c6521933_10)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_12 = _Cell("___npm_cache_packages_77ff974cddf37ce0f28ebf3d80cde63ead56357d81f2962cbbb78e462b5dc32036b01b9b9d397795a625064e2c5d8e4551ae6a4d91810cf2480956efab38e56f_package_dist_immer_mjs:2362")
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell("isDraftable")
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(1.0)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell("")
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(True)
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(True)
                _stmt_stack[-1].append(value_17)
                def value_18():
                    def invoke(argument0, argument1, argument2, argument3):
                        return unit_76991e6ba1af.fn____npm_cache_packages_77ff974cddf37ce0f2_2067e6d6cd(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                    def clone():
                        return value_18()
                    return _Function(unit_76991e6ba1af.fn____npm_cache_packages_77ff974cddf37ce0f2_2067e6d6cd, invoke, clone, state._function_code(unit_76991e6ba1af.fn____npm_cache_packages_77ff974cddf37ce0f2_2067e6d6cd), (state, ))
                value_19 = _roots.keep(value_18())
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_a11e3bfdc4(state, value_12, value_13, value_14, value_15, value_16, value_17, value_20)
                _stmt_stack[-1].append(value_21)
                value_22 = _Cell(value_21)
                _stmt_stack[-1].append(value_22)
                value_23 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_23)
                value_24 = _Cell(value_23)
                _stmt_stack[-1].append(value_24)
                with _roots.heap.scope_context:
                    try:
                        value_25 = local_t2p_l1220_2a7be5cfb2_2.get()
                        value_26 = _Cell(value_25)
                        value_27 = _Vector([value_26], 1)
                        local_t2p_l1223_4ef665522d_27 = _roots.bind(_Cell(value_27))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_29 = _roots.keep(local_t2p_l1223_4ef665522d_27)
                    value_30 = value_29
                value_31 = _Cell(value_30)
                _stmt_stack[-1].append(value_31)
                value_32 = _Cell("isDraftable")
                _stmt_stack[-1].append(value_32)
                value_33 = _Cell(True)
                _stmt_stack[-1].append(value_33)
                value_34 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_22, value_24, value_31, value_32, value_33)
                _stmt_stack[-1].append(value_34)
                value_35 = _Cell(value_34)
                _stmt_stack[-1].append(value_35)
                value_36 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_35)
                value_37 = not (value_36)
                value_38 = value_37
                value_39 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_38,))
                _stmt_stack[-1].append(value_39)
                value_40 = _Cell(value_39)
                _stmt_stack[-1].append(value_40)
                value_41 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_40)
                if value_41:
                    _stmt_stack.append([])
                    try:
                        value_42 = _Cell("___npm_cache_packages_77ff974cddf37ce0f28ebf3d80cde63ead56357d81f2962cbbb78e462b5dc32036b01b9b9d397795a625064e2c5d8e4551ae6a4d91810cf2480956efab38e56f_package_dist_immer_mjs:1900")
                        _stmt_stack[-1].append(value_42)
                        value_43 = _Cell("die")
                        _stmt_stack[-1].append(value_43)
                        value_44 = _Cell(1.0)
                        _stmt_stack[-1].append(value_44)
                        value_45 = _Cell("")
                        _stmt_stack[-1].append(value_45)
                        value_46 = _Cell(True)
                        _stmt_stack[-1].append(value_46)
                        value_47 = _Cell(True)
                        _stmt_stack[-1].append(value_47)
                        def value_48():
                            def invoke(argument0, argument1, argument2, argument3):
                                return unit_c3722fe670d9.fn____npm_cache_packages_77ff974cddf37ce0f2_59eb871365(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                            def clone():
                                return value_48()
                            return _Function(unit_c3722fe670d9.fn____npm_cache_packages_77ff974cddf37ce0f2_59eb871365, invoke, clone, state._function_code(unit_c3722fe670d9.fn____npm_cache_packages_77ff974cddf37ce0f2_59eb871365), (state, ))
                        value_49 = _roots.keep(value_48())
                        value_50 = _Cell(value_49)
                        _stmt_stack[-1].append(value_50)
                        value_51 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_a11e3bfdc4(state, value_42, value_43, value_44, value_45, value_46, value_47, value_50)
                        _stmt_stack[-1].append(value_51)
                        value_52 = _Cell(value_51)
                        _stmt_stack[-1].append(value_52)
                        value_53 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                        _stmt_stack[-1].append(value_53)
                        value_54 = _Cell(value_53)
                        _stmt_stack[-1].append(value_54)
                        with _roots.heap.scope_context:
                            try:
                                value_55 = 8.0
                                value_56 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_55,))
                                value_57 = _Cell(value_56)
                                value_58 = _Vector([value_57], 1)
                                local_t2p_l1224_64b0c2da61_58 = _roots.bind(_Cell(value_58))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_60 = _roots.keep(local_t2p_l1224_64b0c2da61_58)
                            value_61 = value_60
                        value_62 = _Cell(value_61)
                        _stmt_stack[-1].append(value_62)
                        value_63 = _Cell("die")
                        _stmt_stack[-1].append(value_63)
                        value_64 = _Cell(True)
                        _stmt_stack[-1].append(value_64)
                        value_65 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_52, value_54, value_62, value_63, value_64)
                        _stmt_stack[-1].append(value_65)
                    except (_Return, _Thrown) as _stmt_error:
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
                value_66 = _Cell("___npm_cache_packages_77ff974cddf37ce0f28ebf3d80cde63ead56357d81f2962cbbb78e462b5dc32036b01b9b9d397795a625064e2c5d8e4551ae6a4d91810cf2480956efab38e56f_package_dist_immer_mjs:2292")
                _stmt_stack[-1].append(value_66)
                value_67 = _Cell("isDraft")
                _stmt_stack[-1].append(value_67)
                value_68 = _Cell(1.0)
                _stmt_stack[-1].append(value_68)
                value_69 = _Cell("")
                _stmt_stack[-1].append(value_69)
                value_70 = _Cell(True)
                _stmt_stack[-1].append(value_70)
                value_71 = _Cell(True)
                _stmt_stack[-1].append(value_71)
                def value_72():
                    def invoke(argument0, argument1, argument2, argument3):
                        return unit_9efdf695ef3d.fn____npm_cache_packages_77ff974cddf37ce0f2_1b4c740200(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                    def clone():
                        return value_72()
                    return _Function(unit_9efdf695ef3d.fn____npm_cache_packages_77ff974cddf37ce0f2_1b4c740200, invoke, clone, state._function_code(unit_9efdf695ef3d.fn____npm_cache_packages_77ff974cddf37ce0f2_1b4c740200), (state, ))
                value_73 = _roots.keep(value_72())
                value_74 = _Cell(value_73)
                _stmt_stack[-1].append(value_74)
                value_75 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_a11e3bfdc4(state, value_66, value_67, value_68, value_69, value_70, value_71, value_74)
                _stmt_stack[-1].append(value_75)
                value_76 = _Cell(value_75)
                _stmt_stack[-1].append(value_76)
                value_77 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_77)
                value_78 = _Cell(value_77)
                _stmt_stack[-1].append(value_78)
                with _roots.heap.scope_context:
                    try:
                        value_79 = local_t2p_l1220_2a7be5cfb2_2.get()
                        value_80 = _Cell(value_79)
                        value_81 = _Vector([value_80], 1)
                        local_t2p_l1225_5f46dc2204_81 = _roots.bind(_Cell(value_81))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_83 = _roots.keep(local_t2p_l1225_5f46dc2204_81)
                    value_84 = value_83
                value_85 = _Cell(value_84)
                _stmt_stack[-1].append(value_85)
                value_86 = _Cell("isDraft")
                _stmt_stack[-1].append(value_86)
                value_87 = _Cell(True)
                _stmt_stack[-1].append(value_87)
                value_88 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_76, value_78, value_85, value_86, value_87)
                _stmt_stack[-1].append(value_88)
                value_89 = _Cell(value_88)
                _stmt_stack[-1].append(value_89)
                value_90 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_89)
                if value_90:
                    _stmt_stack.append([])
                    try:
                        with _roots.heap.scope_context:
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    value_91 = _Cell("___npm_cache_packages_77ff974cddf37ce0f28ebf3d80cde63ead56357d81f2962cbbb78e462b5dc32036b01b9b9d397795a625064e2c5d8e4551ae6a4d91810cf2480956efab38e56f_package_dist_immer_mjs:22791")
                                    _stmt_stack[-1].append(value_91)
                                    value_92 = _Cell("current")
                                    _stmt_stack[-1].append(value_92)
                                    value_93 = _Cell(1.0)
                                    _stmt_stack[-1].append(value_93)
                                    value_94 = _Cell("")
                                    _stmt_stack[-1].append(value_94)
                                    value_95 = _Cell(True)
                                    _stmt_stack[-1].append(value_95)
                                    value_96 = _Cell(True)
                                    _stmt_stack[-1].append(value_96)
                                    def value_97():
                                        def invoke(argument0, argument1, argument2, argument3):
                                            return unit_29c5323b51b8.fn____npm_cache_packages_77ff974cddf37ce0f2_8ceb2dc75e(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                                        def clone():
                                            return value_97()
                                        return _Function(unit_29c5323b51b8.fn____npm_cache_packages_77ff974cddf37ce0f2_8ceb2dc75e, invoke, clone, state._function_code(unit_29c5323b51b8.fn____npm_cache_packages_77ff974cddf37ce0f2_8ceb2dc75e), (state, ))
                                    value_98 = _roots.keep(value_97())
                                    value_99 = _Cell(value_98)
                                    _stmt_stack[-1].append(value_99)
                                    value_100 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_a11e3bfdc4(state, value_91, value_92, value_93, value_94, value_95, value_96, value_99)
                                    _stmt_stack[-1].append(value_100)
                                    value_101 = _Cell(value_100)
                                    _stmt_stack[-1].append(value_101)
                                    value_102 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                    _stmt_stack[-1].append(value_102)
                                    value_103 = _Cell(value_102)
                                    _stmt_stack[-1].append(value_103)
                                    with _roots.heap.scope_context:
                                        try:
                                            value_104 = local_t2p_l1220_2a7be5cfb2_2.get()
                                            value_105 = _Cell(value_104)
                                            value_106 = _Vector([value_105], 1)
                                            local_t2p_l1226_e7e65226d2_106 = _roots.bind(_Cell(value_106))
                                        finally:
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        value_108 = _roots.keep(local_t2p_l1226_e7e65226d2_106)
                                        value_109 = value_108
                                    value_110 = _Cell(value_109)
                                    _stmt_stack[-1].append(value_110)
                                    value_111 = _Cell("current")
                                    _stmt_stack[-1].append(value_111)
                                    value_112 = _Cell(True)
                                    _stmt_stack[-1].append(value_112)
                                    value_113 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_101, value_103, value_110, value_111, value_112)
                                    _stmt_stack[-1].append(value_113)
                                    local_t2p_l1227_ef2c531b43_113 = value_113
                                    _roots.scopes[-1].append(local_t2p_l1227_ef2c531b43_113)
                                except (_Return, _Thrown) as _stmt_error:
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
                                    value_115 = local_t2p_l1227_ef2c531b43_113
                                    local_t2p_l1220_2a7be5cfb2_2.value = value_115
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_116 = local_t2p_l1227_ef2c531b43_113
                                value_117 = value_116
                            value_118 = _roots.keep(value_117)
                    except (_Return, _Thrown) as _stmt_error:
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
                value_119 = local_t2p_l1221_e72ebc42ad_6
                value_120 = _Cell(value_119)
                _stmt_stack[-1].append(value_120)
                value_121 = _Cell("___npm_cache_packages_77ff974cddf37ce0f28ebf3d80cde63ead56357d81f2962cbbb78e462b5dc32036b01b9b9d397795a625064e2c5d8e4551ae6a4d91810cf2480956efab38e56f_package_dist_immer_mjs:7720")
                _stmt_stack[-1].append(value_121)
                value_122 = _Cell("enterScope")
                _stmt_stack[-1].append(value_122)
                value_123 = _Cell(1.0)
                _stmt_stack[-1].append(value_123)
                value_124 = _Cell("")
                _stmt_stack[-1].append(value_124)
                value_125 = _Cell(True)
                _stmt_stack[-1].append(value_125)
                value_126 = _Cell(True)
                _stmt_stack[-1].append(value_126)
                def value_127():
                    def invoke(argument0, argument1, argument2, argument3):
                        return unit_d3902b21be09.fn____npm_cache_packages_77ff974cddf37ce0f2_284244ce7c(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                    def clone():
                        return value_127()
                    return _Function(unit_d3902b21be09.fn____npm_cache_packages_77ff974cddf37ce0f2_284244ce7c, invoke, clone, state._function_code(unit_d3902b21be09.fn____npm_cache_packages_77ff974cddf37ce0f2_284244ce7c), (state, ))
                value_128 = _roots.keep(value_127())
                value_129 = _Cell(value_128)
                _stmt_stack[-1].append(value_129)
                value_130 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_a11e3bfdc4(state, value_121, value_122, value_123, value_124, value_125, value_126, value_129)
                _stmt_stack[-1].append(value_130)
                value_131 = _Cell(value_130)
                _stmt_stack[-1].append(value_131)
                value_132 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_132)
                value_133 = _Cell(value_132)
                _stmt_stack[-1].append(value_133)
                with _roots.heap.scope_context:
                    try:
                        value_134 = local_t2p_l1219_c8cb06d6da_1.get()
                        value_135 = _Cell(value_134)
                        value_136 = _Vector([value_135], 1)
                        local_t2p_l1228_8a8582b8d4_136 = _roots.bind(_Cell(value_136))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_138 = _roots.keep(local_t2p_l1228_8a8582b8d4_136)
                    value_139 = value_138
                value_140 = _Cell(value_139)
                _stmt_stack[-1].append(value_140)
                value_141 = _Cell("enterScope")
                _stmt_stack[-1].append(value_141)
                value_142 = _Cell(True)
                _stmt_stack[-1].append(value_142)
                value_143 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_131, value_133, value_140, value_141, value_142)
                _stmt_stack[-1].append(value_143)
                value_144 = _Cell(value_143)
                _stmt_stack[-1].append(value_144)
                value_145 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_120, value_144)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_146 = local_t2p_l1222_94c6521933_10
                value_147 = _Cell(value_146)
                _stmt_stack[-1].append(value_147)
                value_148 = _Cell("___npm_cache_packages_77ff974cddf37ce0f28ebf3d80cde63ead56357d81f2962cbbb78e462b5dc32036b01b9b9d397795a625064e2c5d8e4551ae6a4d91810cf2480956efab38e56f_package_dist_immer_mjs:22449")
                _stmt_stack[-1].append(value_148)
                value_149 = _Cell("createProxy")
                _stmt_stack[-1].append(value_149)
                value_150 = _Cell(2.0)
                _stmt_stack[-1].append(value_150)
                value_151 = _Cell("")
                _stmt_stack[-1].append(value_151)
                value_152 = _Cell(True)
                _stmt_stack[-1].append(value_152)
                value_153 = _Cell(True)
                _stmt_stack[-1].append(value_153)
                def value_154():
                    def invoke(argument0, argument1, argument2, argument3):
                        return fn____npm_cache_packages_77ff974cddf37ce0f2_d3a6255d57(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                    def clone():
                        return value_154()
                    return _Function(fn____npm_cache_packages_77ff974cddf37ce0f2_d3a6255d57, invoke, clone, state._function_code(fn____npm_cache_packages_77ff974cddf37ce0f2_d3a6255d57), (state, ))
                value_155 = _roots.keep(value_154())
                value_156 = _Cell(value_155)
                _stmt_stack[-1].append(value_156)
                value_157 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_a11e3bfdc4(state, value_148, value_149, value_150, value_151, value_152, value_153, value_156)
                _stmt_stack[-1].append(value_157)
                value_158 = _Cell(value_157)
                _stmt_stack[-1].append(value_158)
                value_159 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_159)
                value_160 = _Cell(value_159)
                _stmt_stack[-1].append(value_160)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_161 = local_t2p_l1220_2a7be5cfb2_2.get()
                        _stmt_stack[-1].append(value_161)
                        value_162 = _Cell(value_161)
                        _stmt_stack[-1].append(value_162)
                        with _roots.heap.scope_context:
                            try:
                                value_163 = 0.0
                                value_164 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_163,))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_165 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                            _stmt_stack[-1].append(value_165)
                            value_166 = value_165
                        value_167 = _Cell(value_166)
                        _stmt_stack[-1].append(value_167)
                        value_168 = _roots.keep(_Vector([value_162, value_167], 2))
                        local_t2p_l1229_d26f282504_168 = _roots.bind(_Cell(value_168))
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_170 = _roots.keep(local_t2p_l1229_d26f282504_168)
                    value_171 = value_170
                value_172 = _Cell(value_171)
                _stmt_stack[-1].append(value_172)
                value_173 = _Cell("createProxy")
                _stmt_stack[-1].append(value_173)
                value_174 = _Cell(True)
                _stmt_stack[-1].append(value_174)
                value_175 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_158, value_160, value_172, value_173, value_174)
                _stmt_stack[-1].append(value_175)
                value_176 = _Cell(value_175)
                _stmt_stack[-1].append(value_176)
                value_177 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_147, value_176)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                        value_178 = local_t2p_l1222_94c6521933_10
                        value_179 = _Cell(value_178)
                        _stmt_stack[-1].append(value_179)
                        value_180 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_179)
                        _stmt_stack[-1].append(value_180)
                        value_181 = _Cell(value_180)
                        _stmt_stack[-1].append(value_181)
                        value_182 = state.global____npm_cache_packages_77ff974cddf37ce0f2_978b8cd868.get()
                        _stmt_stack[-1].append(value_182)
                        value_183 = _Cell(value_182)
                        _stmt_stack[-1].append(value_183)
                        value_184 = _Cell("DRAFT_STATE")
                        _stmt_stack[-1].append(value_184)
                        value_185 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_183, value_184)
                        _stmt_stack[-1].append(value_185)
                        value_186 = _Cell(value_185)
                        _stmt_stack[-1].append(value_186)
                        value_187 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGetKey_355090____bdef24c7ca(state, value_181, value_186)
                        _stmt_stack[-1].append(value_187)
                        local_t2p_l1230_61b738fa33_187 = value_187
                        _roots.scopes[-1].append(local_t2p_l1230_61b738fa33_187)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_189 = "isManual_"
                        value_190 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_189,))
                        local_t2p_l1231_ab187d4a51_190 = value_190
                        _roots.scopes[-1].append(local_t2p_l1231_ab187d4a51_190)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    with _roots.heap.scope_context:
                        try:
                            value_192 = True
                            value_193 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_192,))
                            local_t2p_l1232_a20fc405fc_193 = value_193
                            _roots.scopes[-1].append(local_t2p_l1232_a20fc405fc_193)
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_195 = local_t2p_l1230_61b738fa33_187
                            value_196 = _Cell(value_195)
                            _stmt_stack[-1].append(value_196)
                            value_197 = local_t2p_l1231_ab187d4a51_190
                            value_198 = _Cell(value_197)
                            _stmt_stack[-1].append(value_198)
                            value_199 = local_t2p_l1232_a20fc405fc_193
                            value_200 = _Cell(value_199)
                            _stmt_stack[-1].append(value_200)
                            value_201 = _Cell(True)
                            _stmt_stack[-1].append(value_201)
                            value_202 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsSetKeyMode_350822____ffe83925bb(state, value_196, value_198, value_200, value_201)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_203 = local_t2p_l1232_a20fc405fc_193
                        value_204 = value_203
                    value_205 = _roots.keep(value_204)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_206 = _Cell("___npm_cache_packages_77ff974cddf37ce0f28ebf3d80cde63ead56357d81f2962cbbb78e462b5dc32036b01b9b9d397795a625064e2c5d8e4551ae6a4d91810cf2480956efab38e56f_package_dist_immer_mjs:7619")
                _stmt_stack[-1].append(value_206)
                value_207 = _Cell("leaveScope")
                _stmt_stack[-1].append(value_207)
                value_208 = _Cell(1.0)
                _stmt_stack[-1].append(value_208)
                value_209 = _Cell("")
                _stmt_stack[-1].append(value_209)
                value_210 = _Cell(True)
                _stmt_stack[-1].append(value_210)
                value_211 = _Cell(True)
                _stmt_stack[-1].append(value_211)
                def value_212():
                    def invoke(argument0, argument1, argument2, argument3):
                        return unit_92e2750ee2ae.fn____npm_cache_packages_77ff974cddf37ce0f2_280def20b7(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                    def clone():
                        return value_212()
                    return _Function(unit_92e2750ee2ae.fn____npm_cache_packages_77ff974cddf37ce0f2_280def20b7, invoke, clone, state._function_code(unit_92e2750ee2ae.fn____npm_cache_packages_77ff974cddf37ce0f2_280def20b7), (state, ))
                value_213 = _roots.keep(value_212())
                value_214 = _Cell(value_213)
                _stmt_stack[-1].append(value_214)
                value_215 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_a11e3bfdc4(state, value_206, value_207, value_208, value_209, value_210, value_211, value_214)
                _stmt_stack[-1].append(value_215)
                value_216 = _Cell(value_215)
                _stmt_stack[-1].append(value_216)
                value_217 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_217)
                value_218 = _Cell(value_217)
                _stmt_stack[-1].append(value_218)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_219 = local_t2p_l1221_e72ebc42ad_6
                        value_220 = _Cell(value_219)
                        _stmt_stack[-1].append(value_220)
                        value_221 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_220)
                        _stmt_stack[-1].append(value_221)
                        value_222 = _Cell(value_221)
                        _stmt_stack[-1].append(value_222)
                        value_223 = _roots.keep(_Vector([value_222], 1))
                        local_t2p_l1233_02930c609c_223 = _roots.bind(_Cell(value_223))
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_225 = _roots.keep(local_t2p_l1233_02930c609c_223)
                    value_226 = value_225
                value_227 = _Cell(value_226)
                _stmt_stack[-1].append(value_227)
                value_228 = _Cell("leaveScope")
                _stmt_stack[-1].append(value_228)
                value_229 = _Cell(True)
                _stmt_stack[-1].append(value_229)
                value_230 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_216, value_218, value_227, value_228, value_229)
                _stmt_stack[-1].append(value_230)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_231 = local_t2p_l1222_94c6521933_10
                value_232 = _Cell(value_231)
                _stmt_stack[-1].append(value_232)
                value_233 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_232)
                _stmt_stack[-1].append(value_233)
                _roots.operands[0].append(value_233)
                return value_233
            except (_Return, _Thrown) as _stmt_error:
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
                value_234 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _roots.operands[0].append(value_234)
                return value_234
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn____npm_cache_packages_77ff974cddf37ce0f2_f56ef5a5bf = False
def fn____npm_cache_packages_77ff974cddf37ce0f2_f56ef5a5bf(state, local_t2p_l1482_aa6db7a8dd_0, local_t2p_l1483_6c868bb847_1, local_t2p_l1484_3f2dd37de8_2, local_t2p_l1485_573a8904c7_3, local_t2p_l1486_be99b795f5_4, local_t2p_l1487_b1015d86fd_5, local_t2p_l1488_22110936e9_6):
    "Generated function: fn____npm_cache_packages_77ff974cddf37ce0f2_f56ef5a5bf"
    global _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_f56ef5a5bf, unit_232313f05355, unit_2bc0b27e3f94, unit_4d89f1d7a209, unit_73e301235121, unit_978244ecfe9e, unit_a28d0c353178, unit_a3f5c78ce292, unit_c3722fe670d9, unit_c5fed1039dd5, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f3e69b8f1871, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_f56ef5a5bf:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_npm_immer.units.dist.immer_de4d652390.functions import part_f as unit_2bc0b27e3f94
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_npm_immer.units.dist.immer_de4d652390.functions import part_7 as unit_c3722fe670d9
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_f56ef5a5bf = True
    with state._heap.frame(state, (local_t2p_l1482_aa6db7a8dd_0, local_t2p_l1483_6c868bb847_1, local_t2p_l1484_3f2dd37de8_2, local_t2p_l1485_573a8904c7_3, local_t2p_l1486_be99b795f5_4, local_t2p_l1487_b1015d86fd_5, local_t2p_l1488_22110936e9_6,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_8 = _Cell("patches")
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(True)
                _stmt_stack[-1].append(value_9)
                value_10 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_8, value_9)
                _stmt_stack[-1].append(value_10)
                local_t2p_l1489_0387b22330_10 = value_10
                _roots.scopes[-1].append(local_t2p_l1489_0387b22330_10)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_12 = _Cell("inversePatches")
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(True)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_12, value_13)
                _stmt_stack[-1].append(value_14)
                local_t2p_l1490_39ba8a5477_14 = value_14
                _roots.scopes[-1].append(local_t2p_l1490_39ba8a5477_14)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_16 = _Cell("result")
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(False)
                _stmt_stack[-1].append(value_17)
                value_18 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_16, value_17)
                _stmt_stack[-1].append(value_18)
                local_t2p_l1491_dd7adf9f24_18 = value_18
                _roots.scopes[-1].append(local_t2p_l1491_dd7adf9f24_18)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_20 = local_t2p_l1487_b1015d86fd_5.get()
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell(value_20)
                _stmt_stack[-1].append(value_21)
                value_22 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsTypeof_132606____0bac68399c(state, value_21)
                value_23 = value_22
                value_24 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_23,))
                _stmt_stack[-1].append(value_24)
                value_25 = _Cell(value_24)
                _stmt_stack[-1].append(value_25)
                value_26 = "function"
                value_27 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_26,))
                _stmt_stack[-1].append(value_27)
                value_28 = _Cell(value_27)
                _stmt_stack[-1].append(value_28)
                value_29 = unit_232313f05355.fn_t2p_rt_core_ts_jsStrictEqual_117061____1e7d8e9286(state, value_25, value_28)
                value_30 = value_29
                value_31 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_30,))
                _stmt_stack[-1].append(value_31)
                value_32 = _Cell(value_31)
                _stmt_stack[-1].append(value_32)
                value_33 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_32)
                if value_33:
                    _stmt_stack.append([])
                    try:
                        value_34 = _Cell("")
                        _stmt_stack[-1].append(value_34)
                        value_35 = _Cell(1.0)
                        _stmt_stack[-1].append(value_35)
                        value_36 = _Cell("")
                        _stmt_stack[-1].append(value_36)
                        value_37 = _Cell(False)
                        _stmt_stack[-1].append(value_37)
                        value_38 = _Cell(True)
                        _stmt_stack[-1].append(value_38)
                        value_39 = local_t2p_l1482_aa6db7a8dd_0.get()
                        _stmt_stack[-1].append(value_39)
                        value_40 = _Cell(value_39)
                        _stmt_stack[-1].append(value_40)
                        value_41 = local_t2p_l1483_6c868bb847_1.get()
                        _stmt_stack[-1].append(value_41)
                        value_42 = _Cell(value_41)
                        _stmt_stack[-1].append(value_42)
                        value_43 = local_t2p_l1487_b1015d86fd_5.get()
                        _stmt_stack[-1].append(value_43)
                        value_44 = _Cell(value_43)
                        _stmt_stack[-1].append(value_44)
                        def value_45(capture0, capture1, capture2):
                            def invoke(argument3, argument4, argument5, argument6):
                                return unit_2bc0b27e3f94.fn____npm_cache_packages_77ff974cddf37ce0f2_6342ee54c5(state, capture0, capture1, capture2, _Cell(argument3), _Cell(argument4), _Cell(argument5), _Cell(argument6))
                            def clone():
                                value_46 = capture0.get()
                                value_47 = _Cell(value_46)
                                value_48 = capture1.get()
                                value_49 = _storage._copy_e18b50ad06c684(value_48, True)
                                value_50 = _Cell(value_49)
                                value_51 = capture2.get()
                                value_52 = _storage._copy_e18b50ad06c684(value_51, True)
                                value_53 = _Cell(value_52)
                                return value_45(value_47, value_50, value_53)
                            return _Function(unit_2bc0b27e3f94.fn____npm_cache_packages_77ff974cddf37ce0f2_6342ee54c5, invoke, clone, state._function_code(unit_2bc0b27e3f94.fn____npm_cache_packages_77ff974cddf37ce0f2_6342ee54c5), (state, capture0, capture1, capture2,))
                        value_54 = _roots.keep(value_45(value_40, value_42, value_44))
                        value_55 = _Cell(value_54)
                        _stmt_stack[-1].append(value_55)
                        value_56 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSourceCallable_69742____9385e20999(state, value_34, value_35, value_36, value_37, value_38, value_55)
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
                value_57 = local_t2p_l1489_0387b22330_10
                value_58 = _Cell(value_57)
                _stmt_stack[-1].append(value_58)
                value_59 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_59)
                value_60 = _Cell(value_59)
                _stmt_stack[-1].append(value_60)
                value_61 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_58, value_60)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_62 = local_t2p_l1490_39ba8a5477_14
                value_63 = _Cell(value_62)
                _stmt_stack[-1].append(value_63)
                value_64 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_64)
                value_65 = _Cell(value_64)
                _stmt_stack[-1].append(value_65)
                value_66 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_63, value_65)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_67 = local_t2p_l1491_dd7adf9f24_18
                value_68 = _Cell(value_67)
                _stmt_stack[-1].append(value_68)
                with _roots.heap.scope_context:
                    try:
                        value_69 = local_t2p_l1483_6c868bb847_1.get()
                        local_t2p_l1492_348720cefc_69 = value_69
                        _roots.scopes[-1].append(local_t2p_l1492_348720cefc_69)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_71 = local_t2p_l1492_348720cefc_69
                        value_72 = _Cell(value_71)
                        _stmt_stack[-1].append(value_72)
                        value_73 = "produce"
                        value_74 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_73,))
                        _stmt_stack[-1].append(value_74)
                        value_75 = _Cell(value_74)
                        _stmt_stack[-1].append(value_75)
                        value_76 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_72, value_75)
                        _stmt_stack[-1].append(value_76)
                        local_t2p_l1493_3e03d262cd_76 = value_76
                        _roots.scopes[-1].append(local_t2p_l1493_3e03d262cd_76)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_78 = local_t2p_l1492_348720cefc_69
                        value_79 = _Cell(value_78)
                        _stmt_stack[-1].append(value_79)
                        value_80 = local_t2p_l1493_3e03d262cd_76
                        value_81 = _Cell(value_80)
                        _stmt_stack[-1].append(value_81)
                        value_82 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_79, value_81)
                        _stmt_stack[-1].append(value_82)
                        local_t2p_l1494_94e871ed7a_82 = value_82
                        _roots.scopes[-1].append(local_t2p_l1494_94e871ed7a_82)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_84 = local_t2p_l1494_94e871ed7a_82
                    value_85 = _Cell(value_84)
                    _stmt_stack[-1].append(value_85)
                    value_86 = local_t2p_l1492_348720cefc_69
                    value_87 = _Cell(value_86)
                    _stmt_stack[-1].append(value_87)
                    value_88 = local_t2p_l1493_3e03d262cd_76
                    value_89 = _Cell(value_88)
                    _stmt_stack[-1].append(value_89)
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_90 = local_t2p_l1487_b1015d86fd_5.get()
                            _stmt_stack[-1].append(value_90)
                            value_91 = _Cell(value_90)
                            _stmt_stack[-1].append(value_91)
                            value_92 = local_t2p_l1488_22110936e9_6.get()
                            _stmt_stack[-1].append(value_92)
                            value_93 = _Cell(value_92)
                            _stmt_stack[-1].append(value_93)
                            value_94 = _Cell("")
                            _stmt_stack[-1].append(value_94)
                            value_95 = _Cell(2.0)
                            _stmt_stack[-1].append(value_95)
                            value_96 = _Cell("")
                            _stmt_stack[-1].append(value_96)
                            value_97 = _Cell(False)
                            _stmt_stack[-1].append(value_97)
                            value_98 = _Cell(True)
                            _stmt_stack[-1].append(value_98)
                            value_99 = local_t2p_l1482_aa6db7a8dd_0.get()
                            _stmt_stack[-1].append(value_99)
                            value_100 = _Cell(value_99)
                            _stmt_stack[-1].append(value_100)
                            value_101 = local_t2p_l1489_0387b22330_10
                            value_102 = _Cell(value_101)
                            _stmt_stack[-1].append(value_102)
                            value_103 = local_t2p_l1490_39ba8a5477_14
                            value_104 = _Cell(value_103)
                            _stmt_stack[-1].append(value_104)
                            def value_105(capture0, capture1, capture2):
                                def invoke(argument3, argument4, argument5, argument6):
                                    return unit_c3722fe670d9.fn____npm_cache_packages_77ff974cddf37ce0f2_a29d5636a9(state, capture0, capture1, capture2, _Cell(argument3), _Cell(argument4), _Cell(argument5), _Cell(argument6))
                                def clone():
                                    value_106 = capture0.get()
                                    value_107 = _Cell(value_106)
                                    value_108 = capture1.get()
                                    value_109 = _Cell(value_108)
                                    value_110 = capture2.get()
                                    value_111 = _Cell(value_110)
                                    return value_105(value_107, value_109, value_111)
                                return _Function(unit_c3722fe670d9.fn____npm_cache_packages_77ff974cddf37ce0f2_a29d5636a9, invoke, clone, state._function_code(unit_c3722fe670d9.fn____npm_cache_packages_77ff974cddf37ce0f2_a29d5636a9), (state, capture0, capture1, capture2,))
                            value_112 = _roots.keep(value_105(value_100, value_102, value_104))
                            value_113 = _Cell(value_112)
                            _stmt_stack[-1].append(value_113)
                            value_114 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSourceCallable_69742____9385e20999(state, value_94, value_95, value_96, value_97, value_98, value_113)
                            _stmt_stack[-1].append(value_114)
                            value_115 = _Cell(value_114)
                            _stmt_stack[-1].append(value_115)
                            value_116 = _roots.keep(_Vector([value_91, value_93, value_115], 3))
                            local_t2p_l1495_4f1b626b35_116 = _roots.bind(_Cell(value_116))
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_118 = _roots.keep(local_t2p_l1495_4f1b626b35_116)
                        value_119 = value_118
                    value_120 = _Cell(value_119)
                    _stmt_stack[-1].append(value_120)
                    value_121 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_85, value_87, value_89, value_120)
                    _stmt_stack[-1].append(value_121)
                    value_122 = value_121
                value_123 = _Cell(value_122)
                _stmt_stack[-1].append(value_123)
                value_124 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_68, value_123)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                        value_125 = local_t2p_l1491_dd7adf9f24_18
                        value_126 = _Cell(value_125)
                        _stmt_stack[-1].append(value_126)
                        value_127 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_126)
                        _stmt_stack[-1].append(value_127)
                        value_128 = _Cell(value_127)
                        _stmt_stack[-1].append(value_128)
                        value_129 = local_t2p_l1489_0387b22330_10
                        value_130 = _Cell(value_129)
                        _stmt_stack[-1].append(value_130)
                        value_131 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_130)
                        _stmt_stack[-1].append(value_131)
                        value_132 = _Cell(value_131)
                        _stmt_stack[-1].append(value_132)
                        value_133 = local_t2p_l1490_39ba8a5477_14
                        value_134 = _Cell(value_133)
                        _stmt_stack[-1].append(value_134)
                        value_135 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_134)
                        _stmt_stack[-1].append(value_135)
                        value_136 = _Cell(value_135)
                        _stmt_stack[-1].append(value_136)
                        value_137 = _roots.keep(_Vector([value_128, value_132, value_136], 3))
                        local_t2p_l1496_8947c97303_137 = _roots.bind(_Cell(value_137))
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_139 = _roots.keep(local_t2p_l1496_8947c97303_137)
                    value_140 = value_139
                value_141 = _Cell(value_140)
                _stmt_stack[-1].append(value_141)
                value_142 = unit_73e301235121.fn_t2p_rt_core_ts_jsArrayNew_64458____3abe00c775(state, value_141)
                _stmt_stack[-1].append(value_142)
                _roots.operands[0].append(value_142)
                return value_142
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn____npm_cache_packages_77ff974cddf37ce0f2_31b07529b0 = False
def fn____npm_cache_packages_77ff974cddf37ce0f2_31b07529b0(state, local_t2p_l1566_95039040d1_0, local_t2p_l1567_78e24b75a8_1, local_t2p_l1568_1f96886123_2, local_t2p_l1569_796877d639_3, local_t2p_l1570_7c3e50e5c3_4, local_t2p_l1571_b53a56d587_5, local_t2p_l1572_4daf635c62_6, local_t2p_l1573_d074ebd4a5_7, local_t2p_l1574_538c9becae_8, local_t2p_l1575_20a0f2bf0e_9, local_t2p_l1576_0335a5efcf_10):
    "Generated function: fn____npm_cache_packages_77ff974cddf37ce0f2_31b07529b0"
    global _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_31b07529b0, unit_232313f05355, unit_a28d0c353178, unit_ac73ed8aef22, unit_d79bc5f7d0bd
    if not _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_31b07529b0:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_31b07529b0 = True
    with state._heap.frame(state, (local_t2p_l1566_95039040d1_0, local_t2p_l1567_78e24b75a8_1, local_t2p_l1568_1f96886123_2, local_t2p_l1569_796877d639_3, local_t2p_l1570_7c3e50e5c3_4, local_t2p_l1571_b53a56d587_5, local_t2p_l1572_4daf635c62_6, local_t2p_l1573_d074ebd4a5_7, local_t2p_l1574_538c9becae_8, local_t2p_l1575_20a0f2bf0e_9, local_t2p_l1576_0335a5efcf_10,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            with _roots.heap.statement_context:
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_12 = local_t2p_l1573_d074ebd4a5_7.get()
                        _stmt_stack[-1].append(value_12)
                        value_13 = _Cell(value_12)
                        _stmt_stack[-1].append(value_13)
                        value_14 = _Cell("type_")
                        _stmt_stack[-1].append(value_14)
                        value_15 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_13, value_14)
                        _stmt_stack[-1].append(value_15)
                        local_t2p_l1577_59efa7a20f_15 = value_15
                        _roots.scopes[-1].append(local_t2p_l1577_59efa7a20f_15)
                    except (_Return, _Thrown) as _stmt_error:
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
                        local_t2p_l1578_7ac6d9586f_16 = 4
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    with _roots.heap.statement_context:
                        value_18 = None
                        try:
                            try:
                                _stmt_stack.append([])
                                try:
                                    value_20 = local_t2p_l1578_7ac6d9586f_16
                                    value_21 = value_20 == 4
                                    value_22 = value_21
                                    if value_21:
                                        value_23 = local_t2p_l1577_59efa7a20f_15
                                        value_24 = 0.0
                                        value_25 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_24,))
                                        _stmt_stack[-1].append(value_25)
                                        value_26 = _storage._equal_e18b50ad06c684(value_23, value_25)
                                        value_22 = value_26
                                    if value_22:
                                        def value_27():
                                            nonlocal local_t2p_l1578_7ac6d9586f_16
                                            try:
                                                local_t2p_l1578_7ac6d9586f_16 = 0
                                            finally:
                                                if _stmt_heap.tables:
                                                    _stmt_heap.work += 1
                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                        _stmt_heap.collect()
                                        value_27()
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
                                    value_28 = local_t2p_l1578_7ac6d9586f_16
                                    value_29 = value_28 == 4
                                    value_30 = value_29
                                    if value_29:
                                        value_31 = local_t2p_l1577_59efa7a20f_15
                                        value_32 = 2.0
                                        value_33 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_32,))
                                        _stmt_stack[-1].append(value_33)
                                        value_34 = _storage._equal_e18b50ad06c684(value_31, value_33)
                                        value_30 = value_34
                                    if value_30:
                                        def value_35():
                                            nonlocal local_t2p_l1578_7ac6d9586f_16
                                            try:
                                                local_t2p_l1578_7ac6d9586f_16 = 1
                                            finally:
                                                if _stmt_heap.tables:
                                                    _stmt_heap.work += 1
                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                        _stmt_heap.collect()
                                        value_35()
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
                                    value_36 = local_t2p_l1578_7ac6d9586f_16
                                    value_37 = value_36 == 4
                                    value_38 = value_37
                                    if value_37:
                                        value_39 = local_t2p_l1577_59efa7a20f_15
                                        value_40 = 1.0
                                        value_41 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_40,))
                                        _stmt_stack[-1].append(value_41)
                                        value_42 = _storage._equal_e18b50ad06c684(value_39, value_41)
                                        value_38 = value_42
                                    if value_38:
                                        def value_43():
                                            nonlocal local_t2p_l1578_7ac6d9586f_16
                                            try:
                                                local_t2p_l1578_7ac6d9586f_16 = 2
                                            finally:
                                                if _stmt_heap.tables:
                                                    _stmt_heap.work += 1
                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                        _stmt_heap.collect()
                                        value_43()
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
                                    value_44 = local_t2p_l1578_7ac6d9586f_16
                                    value_45 = value_44 == 4
                                    value_46 = value_45
                                    if value_45:
                                        value_47 = local_t2p_l1577_59efa7a20f_15
                                        value_48 = 3.0
                                        value_49 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_48,))
                                        _stmt_stack[-1].append(value_49)
                                        value_50 = _storage._equal_e18b50ad06c684(value_47, value_49)
                                        value_46 = value_50
                                    if value_46:
                                        def value_51():
                                            nonlocal local_t2p_l1578_7ac6d9586f_16
                                            try:
                                                local_t2p_l1578_7ac6d9586f_16 = 3
                                            finally:
                                                if _stmt_heap.tables:
                                                    _stmt_heap.work += 1
                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                        _stmt_heap.collect()
                                        value_51()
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
                                    value_52 = local_t2p_l1578_7ac6d9586f_16
                                    value_53 = value_52 <= 0
                                    if value_53:
                                        pass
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
                                with _roots.heap.statement_context:
                                    value_54 = local_t2p_l1578_7ac6d9586f_16
                                    value_55 = value_54 <= 1
                                    if value_55:
                                        def value_56():
                                            nonlocal local_t2p_l1578_7ac6d9586f_16
                                            with _roots.heap.statement_context:
                                                value_57 = local_t2p_l1567_78e24b75a8_1.get()
                                                _stmt_stack[-1].append(value_57)
                                                value_58 = _Cell(value_57)
                                                _stmt_stack[-1].append(value_58)
                                                value_59 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_58)
                                                _stmt_stack[-1].append(value_59)
                                                value_60 = _Cell(value_59)
                                                _stmt_stack[-1].append(value_60)
                                                value_61 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                                _stmt_stack[-1].append(value_61)
                                                value_62 = _Cell(value_61)
                                                _stmt_stack[-1].append(value_62)
                                                with _roots.heap.scope_context:
                                                    try:
                                                        value_63 = local_t2p_l1573_d074ebd4a5_7.get()
                                                        value_64 = _Cell(value_63)
                                                        value_65 = local_t2p_l1574_538c9becae_8.get()
                                                        value_66 = _Cell(value_65)
                                                        value_67 = local_t2p_l1575_20a0f2bf0e_9.get()
                                                        value_68 = _Cell(value_67)
                                                        value_69 = local_t2p_l1576_0335a5efcf_10.get()
                                                        value_70 = _Cell(value_69)
                                                        value_71 = _Vector([value_64, value_66, value_68, value_70], 4)
                                                        local_t2p_l1579_8206e46504_71 = _roots.bind(_Cell(value_71))
                                                    finally:
                                                        if _stmt_heap.tables:
                                                            _stmt_heap.work += 1
                                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                _stmt_heap.collect()
                                                    value_73 = _roots.keep(local_t2p_l1579_8206e46504_71)
                                                    value_74 = value_73
                                                value_75 = _Cell(value_74)
                                                _stmt_stack[-1].append(value_75)
                                                value_76 = _Cell("generatePatchesFromAssigned")
                                                _stmt_stack[-1].append(value_76)
                                                value_77 = _Cell(True)
                                                _stmt_stack[-1].append(value_77)
                                                value_78 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_60, value_62, value_75, value_76, value_77)
                                                _stmt_stack[-1].append(value_78)
                                                raise _Return(value_78)
                                        value_56()
                                    else:
                                        pass
                                with _roots.heap.statement_context:
                                    value_79 = local_t2p_l1578_7ac6d9586f_16
                                    value_80 = value_79 <= 2
                                    if value_80:
                                        def value_81():
                                            nonlocal local_t2p_l1578_7ac6d9586f_16
                                            with _roots.heap.statement_context:
                                                value_82 = local_t2p_l1566_95039040d1_0.get()
                                                _stmt_stack[-1].append(value_82)
                                                value_83 = _Cell(value_82)
                                                _stmt_stack[-1].append(value_83)
                                                value_84 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_83)
                                                _stmt_stack[-1].append(value_84)
                                                value_85 = _Cell(value_84)
                                                _stmt_stack[-1].append(value_85)
                                                value_86 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                                _stmt_stack[-1].append(value_86)
                                                value_87 = _Cell(value_86)
                                                _stmt_stack[-1].append(value_87)
                                                with _roots.heap.scope_context:
                                                    try:
                                                        value_88 = local_t2p_l1573_d074ebd4a5_7.get()
                                                        value_89 = _Cell(value_88)
                                                        value_90 = local_t2p_l1574_538c9becae_8.get()
                                                        value_91 = _Cell(value_90)
                                                        value_92 = local_t2p_l1575_20a0f2bf0e_9.get()
                                                        value_93 = _Cell(value_92)
                                                        value_94 = local_t2p_l1576_0335a5efcf_10.get()
                                                        value_95 = _Cell(value_94)
                                                        value_96 = _Vector([value_89, value_91, value_93, value_95], 4)
                                                        local_t2p_l1580_1909955480_96 = _roots.bind(_Cell(value_96))
                                                    finally:
                                                        if _stmt_heap.tables:
                                                            _stmt_heap.work += 1
                                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                _stmt_heap.collect()
                                                    value_98 = _roots.keep(local_t2p_l1580_1909955480_96)
                                                    value_99 = value_98
                                                value_100 = _Cell(value_99)
                                                _stmt_stack[-1].append(value_100)
                                                value_101 = _Cell("generateArrayPatches")
                                                _stmt_stack[-1].append(value_101)
                                                value_102 = _Cell(True)
                                                _stmt_stack[-1].append(value_102)
                                                value_103 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_85, value_87, value_100, value_101, value_102)
                                                _stmt_stack[-1].append(value_103)
                                                raise _Return(value_103)
                                        value_81()
                                    else:
                                        pass
                                with _roots.heap.statement_context:
                                    value_104 = local_t2p_l1578_7ac6d9586f_16
                                    value_105 = value_104 <= 3
                                    if value_105:
                                        def value_106():
                                            nonlocal local_t2p_l1578_7ac6d9586f_16
                                            with _roots.heap.statement_context:
                                                value_107 = local_t2p_l1568_1f96886123_2.get()
                                                _stmt_stack[-1].append(value_107)
                                                value_108 = _Cell(value_107)
                                                _stmt_stack[-1].append(value_108)
                                                value_109 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_108)
                                                _stmt_stack[-1].append(value_109)
                                                value_110 = _Cell(value_109)
                                                _stmt_stack[-1].append(value_110)
                                                value_111 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                                _stmt_stack[-1].append(value_111)
                                                value_112 = _Cell(value_111)
                                                _stmt_stack[-1].append(value_112)
                                                with _roots.heap.scope_context:
                                                    try:
                                                        value_113 = local_t2p_l1573_d074ebd4a5_7.get()
                                                        value_114 = _Cell(value_113)
                                                        value_115 = local_t2p_l1574_538c9becae_8.get()
                                                        value_116 = _Cell(value_115)
                                                        value_117 = local_t2p_l1575_20a0f2bf0e_9.get()
                                                        value_118 = _Cell(value_117)
                                                        value_119 = local_t2p_l1576_0335a5efcf_10.get()
                                                        value_120 = _Cell(value_119)
                                                        value_121 = _Vector([value_114, value_116, value_118, value_120], 4)
                                                        local_t2p_l1581_2d87df055c_121 = _roots.bind(_Cell(value_121))
                                                    finally:
                                                        if _stmt_heap.tables:
                                                            _stmt_heap.work += 1
                                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                _stmt_heap.collect()
                                                    value_123 = _roots.keep(local_t2p_l1581_2d87df055c_121)
                                                    value_124 = value_123
                                                value_125 = _Cell(value_124)
                                                _stmt_stack[-1].append(value_125)
                                                value_126 = _Cell("generateSetPatches")
                                                _stmt_stack[-1].append(value_126)
                                                value_127 = _Cell(True)
                                                _stmt_stack[-1].append(value_127)
                                                value_128 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_110, value_112, value_125, value_126, value_127)
                                                _stmt_stack[-1].append(value_128)
                                                raise _Return(value_128)
                                        value_106()
                                    else:
                                        pass
                            except _Thrown as value_19:
                                if value_19.type_key == "_exception_c1d32f4f198340":
                                    with _roots.heap.scope_context:
                                        local_t2p_l1582_c8f5bd2fef_128 = _roots.bind(_Cell(value_19.value))
                                else:
                                    raise
                        except BaseException as value_19:
                            value_18 = value_19
                        if not isinstance(value_18, (_Exit, _Abort)):
                            try:
                                with _Unwinding(state, value_18):
                                    pass
                            except BaseException as value_19:
                                value_18 = value_19
                        if value_18 is not None:
                            raise value_18
            _stmt_stack.append([])
            try:
                value_130 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_130)
                raise _Return(value_130)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn____npm_cache_packages_77ff974cddf37ce0f2_119359ed1e = False
def fn____npm_cache_packages_77ff974cddf37ce0f2_119359ed1e(state, local_t2p_l1996_356c446084_0, local_t2p_l1997_acde40acd6_1, local_t2p_l1998_b44d98d499_2, local_t2p_l1999_8519d420e3_3, local_t2p_l2000_20f210833c_4, local_t2p_l2001_7ef093e21e_5, local_t2p_l2002_46b133a14b_6, local_t2p_l2003_7af383778a_7, local_t2p_l2004_c38ca3cb0f_8, local_t2p_l2005_5e6587bdf0_9):
    "Generated function: fn____npm_cache_packages_77ff974cddf37ce0f2_119359ed1e"
    global _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_119359ed1e, unit_9efdf695ef3d, unit_c5fed1039dd5
    if not _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_119359ed1e:
        from pcc_npm_immer.units.dist.immer_de4d652390.functions import part_3 as unit_9efdf695ef3d
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_119359ed1e = True
    with state._heap.frame(state, (local_t2p_l1996_356c446084_0, local_t2p_l1997_acde40acd6_1, local_t2p_l1998_b44d98d499_2, local_t2p_l1999_8519d420e3_3, local_t2p_l2000_20f210833c_4, local_t2p_l2001_7ef093e21e_5, local_t2p_l2002_46b133a14b_6, local_t2p_l2003_7af383778a_7, local_t2p_l2004_c38ca3cb0f_8, local_t2p_l2005_5e6587bdf0_9,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_11 = local_t2p_l1996_356c446084_0.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = local_t2p_l1997_acde40acd6_1.get()
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = local_t2p_l1998_b44d98d499_2.get()
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = local_t2p_l1999_8519d420e3_3.get()
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = local_t2p_l2000_20f210833c_4.get()
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = local_t2p_l2001_7ef093e21e_5.get()
                _stmt_stack[-1].append(value_21)
                value_22 = _Cell(value_21)
                _stmt_stack[-1].append(value_22)
                value_23 = local_t2p_l2005_5e6587bdf0_9.get()
                _stmt_stack[-1].append(value_23)
                value_24 = _Cell(value_23)
                _stmt_stack[-1].append(value_24)
                value_25 = local_t2p_l2002_46b133a14b_6.get()
                _stmt_stack[-1].append(value_25)
                value_26 = _Cell(value_25)
                _stmt_stack[-1].append(value_26)
                value_27 = local_t2p_l2003_7af383778a_7.get()
                _stmt_stack[-1].append(value_27)
                value_28 = _Cell(value_27)
                _stmt_stack[-1].append(value_28)
                value_29 = local_t2p_l2005_5e6587bdf0_9.get()
                _stmt_stack[-1].append(value_29)
                value_30 = _Cell(value_29)
                _stmt_stack[-1].append(value_30)
                value_31 = _Cell(0.0)
                _stmt_stack[-1].append(value_31)
                value_32 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_30, value_31)
                _stmt_stack[-1].append(value_32)
                value_33 = _Cell(value_32)
                _stmt_stack[-1].append(value_33)
                value_34 = unit_9efdf695ef3d.fn____npm_cache_packages_77ff974cddf37ce0f2_fba595dc4d(state, value_12, value_14, value_16, value_18, value_20, value_22, value_24, value_26, value_28, value_33)
                _stmt_stack[-1].append(value_34)
                _roots.operands[0].append(value_34)
                return value_34
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn____npm_cache_packages_77ff974cddf37ce0f2_a0364d7ebe = False
def fn____npm_cache_packages_77ff974cddf37ce0f2_a0364d7ebe(state, local_t2p_l2030_58e210c312_0, local_t2p_l2031_33834f0902_1, local_t2p_l2032_92ed1c5f80_2, local_t2p_l2033_b77441ff6e_3, local_t2p_l2034_c298b8b38f_4):
    "Generated function: fn____npm_cache_packages_77ff974cddf37ce0f2_a0364d7ebe"
    global _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_a0364d7ebe, unit_232313f05355, unit_3d0c4d3b503e, unit_73e301235121, unit_a28d0c353178, unit_a3f5c78ce292, unit_c5fed1039dd5, unit_d79bc5f7d0bd, unit_f3e69b8f1871
    if not _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_a0364d7ebe:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_a0364d7ebe = True
    with state._heap.frame(state, (local_t2p_l2030_58e210c312_0, local_t2p_l2031_33834f0902_1, local_t2p_l2032_92ed1c5f80_2, local_t2p_l2033_b77441ff6e_3, local_t2p_l2034_c298b8b38f_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_6 = local_t2p_l2034_c298b8b38f_4.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArrayOf_397482____28538d40eb(state, value_7)
                _stmt_stack[-1].append(value_8)
                local_t2p_l2035_adac0e9c46_8 = _roots.bind(_Cell(value_8))
            except (_Return, _Thrown) as _stmt_error:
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
                        local_t2p_l2036_27cc9f395a_9 = _roots.bind(_Cell(None, False))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    with _roots.heap.statement_context:
                        value_11 = None
                        try:
                            try:
                                _stmt_stack.append([])
                                try:
                                    value_13 = local_t2p_l2035_adac0e9c46_8.get()
                                    _stmt_stack[-1].append(value_13)
                                    value_14 = _Cell(value_13)
                                    _stmt_stack[-1].append(value_14)
                                    value_15 = _Cell(0.0)
                                    _stmt_stack[-1].append(value_15)
                                    value_16 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsDestructureGet_398312___519dd5382c(state, value_14, value_15)
                                    _stmt_stack[-1].append(value_16)
                                    local_t2p_l2036_27cc9f395a_9.value = value_16
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                            except _Thrown as value_12:
                                if value_12.type_key == "_exception_e18b50ad06c684":
                                    with _roots.heap.scope_context:
                                        local_t2p_l2037_9cbfb3c1ef_16 = _roots.bind(_Cell(value_12.value))
                                        with _roots.heap.statement_context:
                                            value_18 = None
                                            try:
                                                try:
                                                    def value_20():
                                                        with _roots.heap.statement_context:
                                                            value_21 = None
                                                            try:
                                                                try:
                                                                    with _roots.heap.statement_context:
                                                                        value_23 = local_t2p_l2035_adac0e9c46_8.get()
                                                                        _stmt_stack[-1].append(value_23)
                                                                        value_24 = _Cell(value_23)
                                                                        _stmt_stack[-1].append(value_24)
                                                                        value_25 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsDestructureClose_399571_2cfc2a0c8b(state, value_24)
                                                                except _Thrown as value_22:
                                                                    if value_22.type_key == "_exception_e18b50ad06c684":
                                                                        with _roots.heap.scope_context:
                                                                            local_t2p_l2038_28969877e9_25 = _roots.bind(_Cell(value_22.value))
                                                                    else:
                                                                        raise
                                                            except BaseException as value_22:
                                                                value_21 = value_22
                                                            if not isinstance(value_21, (_Exit, _Abort)):
                                                                try:
                                                                    with _Unwinding(state, value_21):
                                                                        pass
                                                                except BaseException as value_22:
                                                                    value_21 = value_22
                                                            if value_21 is not None:
                                                                raise value_21
                                                    value_20()
                                                except _Thrown as value_19:
                                                    if value_19.type_key == "_exception_e18b50ad06c684":
                                                        with _roots.heap.scope_context:
                                                            local_t2p_l2039_f8881fe749_26 = _roots.bind(_Cell(value_19.value))
                                                    else:
                                                        raise
                                            except BaseException as value_19:
                                                value_18 = value_19
                                            if not isinstance(value_18, (_Exit, _Abort)):
                                                try:
                                                    with _Unwinding(state, value_18):
                                                        pass
                                                except BaseException as value_19:
                                                    value_18 = value_19
                                            if value_18 is not None:
                                                raise value_18
                                        _stmt_stack.append([])
                                        try:
                                            value_28 = local_t2p_l2037_9cbfb3c1ef_16.get()
                                            _stmt_stack[-1].append(value_28)
                                            raise _Thrown("_exception_e18b50ad06c684", value_28, True)
                                        except (_Return, _Thrown) as _stmt_error:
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
                        except BaseException as value_12:
                            value_11 = value_12
                        if not isinstance(value_11, (_Exit, _Abort)):
                            try:
                                with _Unwinding(state, value_11):
                                    pass
                            except BaseException as value_12:
                                value_11 = value_12
                        if value_11 is not None:
                            raise value_11
                    value_29 = local_t2p_l2036_27cc9f395a_9.get()
                    _stmt_stack[-1].append(value_29)
                    value_30 = value_29
                local_t2p_l2040_d7a048bb7f_30 = value_30
                _roots.scopes[-1].append(local_t2p_l2040_d7a048bb7f_30)
            with _roots.heap.statement_context:
                with _roots.heap.scope_context:
                    try:
                        local_t2p_l2041_07167ea18e_31 = _roots.bind(_Cell(None, False))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    with _roots.heap.statement_context:
                        value_33 = None
                        try:
                            try:
                                _stmt_stack.append([])
                                try:
                                    value_35 = local_t2p_l2035_adac0e9c46_8.get()
                                    _stmt_stack[-1].append(value_35)
                                    value_36 = _Cell(value_35)
                                    _stmt_stack[-1].append(value_36)
                                    value_37 = _Cell(1.0)
                                    _stmt_stack[-1].append(value_37)
                                    value_38 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsDestructureGet_398312___519dd5382c(state, value_36, value_37)
                                    _stmt_stack[-1].append(value_38)
                                    local_t2p_l2041_07167ea18e_31.value = value_38
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                            except _Thrown as value_34:
                                if value_34.type_key == "_exception_e18b50ad06c684":
                                    with _roots.heap.scope_context:
                                        local_t2p_l2042_9a17d679af_38 = _roots.bind(_Cell(value_34.value))
                                        with _roots.heap.statement_context:
                                            value_40 = None
                                            try:
                                                try:
                                                    def value_42():
                                                        with _roots.heap.statement_context:
                                                            value_43 = None
                                                            try:
                                                                try:
                                                                    with _roots.heap.statement_context:
                                                                        value_45 = local_t2p_l2035_adac0e9c46_8.get()
                                                                        _stmt_stack[-1].append(value_45)
                                                                        value_46 = _Cell(value_45)
                                                                        _stmt_stack[-1].append(value_46)
                                                                        value_47 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsDestructureClose_399571_2cfc2a0c8b(state, value_46)
                                                                except _Thrown as value_44:
                                                                    if value_44.type_key == "_exception_e18b50ad06c684":
                                                                        with _roots.heap.scope_context:
                                                                            local_t2p_l2043_6d6c4dfcc7_47 = _roots.bind(_Cell(value_44.value))
                                                                    else:
                                                                        raise
                                                            except BaseException as value_44:
                                                                value_43 = value_44
                                                            if not isinstance(value_43, (_Exit, _Abort)):
                                                                try:
                                                                    with _Unwinding(state, value_43):
                                                                        pass
                                                                except BaseException as value_44:
                                                                    value_43 = value_44
                                                            if value_43 is not None:
                                                                raise value_43
                                                    value_42()
                                                except _Thrown as value_41:
                                                    if value_41.type_key == "_exception_e18b50ad06c684":
                                                        with _roots.heap.scope_context:
                                                            local_t2p_l2044_452e0118f2_48 = _roots.bind(_Cell(value_41.value))
                                                    else:
                                                        raise
                                            except BaseException as value_41:
                                                value_40 = value_41
                                            if not isinstance(value_40, (_Exit, _Abort)):
                                                try:
                                                    with _Unwinding(state, value_40):
                                                        pass
                                                except BaseException as value_41:
                                                    value_40 = value_41
                                            if value_40 is not None:
                                                raise value_40
                                        _stmt_stack.append([])
                                        try:
                                            value_50 = local_t2p_l2042_9a17d679af_38.get()
                                            _stmt_stack[-1].append(value_50)
                                            raise _Thrown("_exception_e18b50ad06c684", value_50, True)
                                        except (_Return, _Thrown) as _stmt_error:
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
                        except BaseException as value_34:
                            value_33 = value_34
                        if not isinstance(value_33, (_Exit, _Abort)):
                            try:
                                with _Unwinding(state, value_33):
                                    pass
                            except BaseException as value_34:
                                value_33 = value_34
                        if value_33 is not None:
                            raise value_33
                    value_51 = local_t2p_l2041_07167ea18e_31.get()
                    _stmt_stack[-1].append(value_51)
                    value_52 = value_51
                local_t2p_l2045_ad1b40c91f_52 = value_52
                _roots.scopes[-1].append(local_t2p_l2045_ad1b40c91f_52)
            _stmt_stack.append([])
            try:
                value_54 = local_t2p_l2035_adac0e9c46_8.get()
                _stmt_stack[-1].append(value_54)
                value_55 = _Cell(value_54)
                _stmt_stack[-1].append(value_55)
                value_56 = _Cell(2.0)
                _stmt_stack[-1].append(value_56)
                value_57 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDestructureFinish_39923_6ae9ec326d(state, value_55, value_56)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                        value_58 = local_t2p_l2040_d7a048bb7f_30
                        value_59 = _Cell(value_58)
                        _stmt_stack[-1].append(value_59)
                        value_60 = local_t2p_l2030_58e210c312_0.get()
                        _stmt_stack[-1].append(value_60)
                        value_61 = _Cell(value_60)
                        _stmt_stack[-1].append(value_61)
                        value_62 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_61)
                        _stmt_stack[-1].append(value_62)
                        value_63 = _Cell(value_62)
                        _stmt_stack[-1].append(value_63)
                        value_64 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                        _stmt_stack[-1].append(value_64)
                        value_65 = _Cell(value_64)
                        _stmt_stack[-1].append(value_65)
                        with _roots.heap.scope_context:
                            try:
                                value_66 = local_t2p_l2045_ad1b40c91f_52
                                value_67 = _Cell(value_66)
                                value_68 = _Vector([value_67], 1)
                                local_t2p_l2046_ee3d8f2565_68 = _roots.bind(_Cell(value_68))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_70 = _roots.keep(local_t2p_l2046_ee3d8f2565_68)
                            value_71 = value_70
                        value_72 = _Cell(value_71)
                        _stmt_stack[-1].append(value_72)
                        value_73 = _Cell("deepClonePatchValue")
                        _stmt_stack[-1].append(value_73)
                        value_74 = _Cell(True)
                        _stmt_stack[-1].append(value_74)
                        value_75 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_63, value_65, value_72, value_73, value_74)
                        _stmt_stack[-1].append(value_75)
                        value_76 = _Cell(value_75)
                        _stmt_stack[-1].append(value_76)
                        value_77 = _roots.keep(_Vector([value_59, value_76], 2))
                        local_t2p_l2047_e24c85f04c_77 = _roots.bind(_Cell(value_77))
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_79 = _roots.keep(local_t2p_l2047_e24c85f04c_77)
                    value_80 = value_79
                value_81 = _Cell(value_80)
                _stmt_stack[-1].append(value_81)
                value_82 = unit_73e301235121.fn_t2p_rt_core_ts_jsArrayNew_64458____3abe00c775(state, value_81)
                _stmt_stack[-1].append(value_82)
                raise _Return(value_82)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn____npm_cache_packages_77ff974cddf37ce0f2_0611367cec = False
def fn____npm_cache_packages_77ff974cddf37ce0f2_0611367cec(state, local_t2p_l2136_a5b7911545_0, local_t2p_l2137_bb41b57ae8_1, local_t2p_l2138_70ba8f31e4_2, local_t2p_l2139_af7692fc3a_3, local_t2p_l2140_a332380b36_4):
    "Generated function: fn____npm_cache_packages_77ff974cddf37ce0f2_0611367cec"
    global _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_0611367cec, unit_978244ecfe9e, unit_d79bc5f7d0bd
    if not _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_0611367cec:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_0611367cec = True
    with state._heap.frame(state, (local_t2p_l2136_a5b7911545_0, local_t2p_l2137_bb41b57ae8_1, local_t2p_l2138_70ba8f31e4_2, local_t2p_l2139_af7692fc3a_3, local_t2p_l2140_a332380b36_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_6 = "Cannot apply patch, path doesn't resolve: "
                value_7 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_6,))
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l2140_a332380b36_4.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_8, value_10)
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
            try:
                value_12 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _roots.operands[0].append(value_12)
                return value_12
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn____npm_cache_packages_77ff974cddf37ce0f2_50b10a57af = False
def fn____npm_cache_packages_77ff974cddf37ce0f2_50b10a57af(state, local_t2p_l2149_7e8e6a5ec7_0, local_t2p_l2150_67249b4711_1, local_t2p_l2151_c22b369a8e_2, local_t2p_l2152_c7ee8a98fe_3, local_t2p_l2153_4c8d611b52_4, local_t2p_l2154_e34bf3a406_5, local_t2p_l2155_4d58ccb075_6):
    "Generated function: fn____npm_cache_packages_77ff974cddf37ce0f2_50b10a57af"
    global _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_50b10a57af, unit_a28d0c353178, unit_d79bc5f7d0bd, unit_f3e69b8f1871
    if not _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_50b10a57af:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_50b10a57af = True
    with state._heap.frame(state, (local_t2p_l2149_7e8e6a5ec7_0, local_t2p_l2150_67249b4711_1, local_t2p_l2151_c22b369a8e_2, local_t2p_l2152_c7ee8a98fe_3, local_t2p_l2153_4c8d611b52_4, local_t2p_l2154_e34bf3a406_5, local_t2p_l2155_4d58ccb075_6,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_8 = local_t2p_l2149_7e8e6a5ec7_0.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                with _roots.heap.scope_context:
                    try:
                        value_12 = local_t2p_l2154_e34bf3a406_5.get()
                        value_13 = _Cell(value_12)
                        value_14 = local_t2p_l2155_4d58ccb075_6.get()
                        value_15 = _Cell(value_14)
                        value_16 = _Vector([value_13, value_15], 2)
                        local_t2p_l2156_3417de69d5_16 = _roots.bind(_Cell(value_16))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_18 = _roots.keep(local_t2p_l2156_3417de69d5_16)
                    value_19 = value_18
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsConstruct_93031____6c343b9dd2(state, value_11, value_20)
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
            try:
                value_22 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _roots.operands[0].append(value_22)
                return value_22
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn____npm_cache_packages_77ff974cddf37ce0f2_c6b511198d = False
def fn____npm_cache_packages_77ff974cddf37ce0f2_c6b511198d(state, local_t2p_l2179_f924bfa8a1_0, local_t2p_l2180_de97ee5f90_1, local_t2p_l2181_74553be107_2, local_t2p_l2182_0f3b409b9e_3, local_t2p_l2183_8bc93859a1_4, local_t2p_l2184_9f42a4bd69_5, local_t2p_l2185_58c475bb7c_6):
    "Generated function: fn____npm_cache_packages_77ff974cddf37ce0f2_c6b511198d"
    global _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_c6b511198d, unit_a28d0c353178, unit_d79bc5f7d0bd, unit_f3e69b8f1871
    if not _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_c6b511198d:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_c6b511198d = True
    with state._heap.frame(state, (local_t2p_l2179_f924bfa8a1_0, local_t2p_l2180_de97ee5f90_1, local_t2p_l2181_74553be107_2, local_t2p_l2182_0f3b409b9e_3, local_t2p_l2183_8bc93859a1_4, local_t2p_l2184_9f42a4bd69_5, local_t2p_l2185_58c475bb7c_6,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_8 = local_t2p_l2179_f924bfa8a1_0.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                with _roots.heap.scope_context:
                    try:
                        value_12 = local_t2p_l2184_9f42a4bd69_5.get()
                        value_13 = _Cell(value_12)
                        value_14 = local_t2p_l2185_58c475bb7c_6.get()
                        value_15 = _Cell(value_14)
                        value_16 = _Vector([value_13, value_15], 2)
                        local_t2p_l2186_5ac137252b_16 = _roots.bind(_Cell(value_16))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_18 = _roots.keep(local_t2p_l2186_5ac137252b_16)
                    value_19 = value_18
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsConstruct_93031____6c343b9dd2(state, value_11, value_20)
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
            try:
                value_22 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _roots.operands[0].append(value_22)
                return value_22
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn____npm_cache_packages_77ff974cddf37ce0f2_59da753872 = False
def fn____npm_cache_packages_77ff974cddf37ce0f2_59da753872(state, local_t2p_l2413_9752f6d49a_0, local_t2p_l2414_3b0b36a685_1, local_t2p_l2415_94af04defd_2, local_t2p_l2416_b193d931da_3, local_t2p_l2417_81cac4db57_4, local_t2p_l2418_b1236133c1_5, local_t2p_l2419_b020fd77bd_6, local_t2p_l2420_5f8d40f5de_7):
    "Generated function: fn____npm_cache_packages_77ff974cddf37ce0f2_59da753872"
    global _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_59da753872, unit_29c5323b51b8, unit_c5fed1039dd5
    if not _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_59da753872:
        from pcc_npm_immer.units.dist.immer_de4d652390.functions import part_6 as unit_29c5323b51b8
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_59da753872 = True
    with state._heap.frame(state, (local_t2p_l2413_9752f6d49a_0, local_t2p_l2414_3b0b36a685_1, local_t2p_l2415_94af04defd_2, local_t2p_l2416_b193d931da_3, local_t2p_l2417_81cac4db57_4, local_t2p_l2418_b1236133c1_5, local_t2p_l2419_b020fd77bd_6, local_t2p_l2420_5f8d40f5de_7,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_9 = local_t2p_l2413_9752f6d49a_0.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l2414_3b0b36a685_1.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = local_t2p_l2415_94af04defd_2.get()
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = local_t2p_l2416_b193d931da_3.get()
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = local_t2p_l2420_5f8d40f5de_7.get()
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = local_t2p_l2417_81cac4db57_4.get()
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = local_t2p_l2418_b1236133c1_5.get()
                _stmt_stack[-1].append(value_21)
                value_22 = _Cell(value_21)
                _stmt_stack[-1].append(value_22)
                value_23 = local_t2p_l2420_5f8d40f5de_7.get()
                _stmt_stack[-1].append(value_23)
                value_24 = _Cell(value_23)
                _stmt_stack[-1].append(value_24)
                value_25 = _Cell(0.0)
                _stmt_stack[-1].append(value_25)
                value_26 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_24, value_25)
                _stmt_stack[-1].append(value_26)
                value_27 = _Cell(value_26)
                _stmt_stack[-1].append(value_27)
                value_28 = local_t2p_l2420_5f8d40f5de_7.get()
                _stmt_stack[-1].append(value_28)
                value_29 = _Cell(value_28)
                _stmt_stack[-1].append(value_29)
                value_30 = _Cell(1.0)
                _stmt_stack[-1].append(value_30)
                value_31 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_29, value_30)
                _stmt_stack[-1].append(value_31)
                value_32 = _Cell(value_31)
                _stmt_stack[-1].append(value_32)
                value_33 = local_t2p_l2420_5f8d40f5de_7.get()
                _stmt_stack[-1].append(value_33)
                value_34 = _Cell(value_33)
                _stmt_stack[-1].append(value_34)
                value_35 = _Cell(2.0)
                _stmt_stack[-1].append(value_35)
                value_36 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_34, value_35)
                _stmt_stack[-1].append(value_36)
                value_37 = _Cell(value_36)
                _stmt_stack[-1].append(value_37)
                value_38 = unit_29c5323b51b8.fn____npm_cache_packages_77ff974cddf37ce0f2_7bc19e4679(state, value_10, value_12, value_14, value_16, value_18, value_20, value_22, value_27, value_32, value_37)
                _stmt_stack[-1].append(value_38)
                _roots.operands[0].append(value_38)
                return value_38
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn____npm_cache_packages_77ff974cddf37ce0f2_d7e91d33fd = False
def fn____npm_cache_packages_77ff974cddf37ce0f2_d7e91d33fd(state, local_t2p_l2602_68ee85f8b3_0, local_t2p_l2603_084089738a_1, local_t2p_l2604_3f0dd93e69_2, local_t2p_l2605_62ffa0b13a_3, local_t2p_l2606_482246a2f6_4):
    "Generated function: fn____npm_cache_packages_77ff974cddf37ce0f2_d7e91d33fd"
    global _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_d7e91d33fd, unit_a3f5c78ce292, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f3e69b8f1871
    if not _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_d7e91d33fd:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_d7e91d33fd = True
    with state._heap.frame(state, (local_t2p_l2602_68ee85f8b3_0, local_t2p_l2603_084089738a_1, local_t2p_l2604_3f0dd93e69_2, local_t2p_l2605_62ffa0b13a_3, local_t2p_l2606_482246a2f6_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    try:
                        value_6 = local_t2p_l2605_62ffa0b13a_3.get()
                        local_t2p_l2607_9cdcf8c05f_6 = value_6
                        _roots.scopes[-1].append(local_t2p_l2607_9cdcf8c05f_6)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_8 = local_t2p_l2607_9cdcf8c05f_6
                        value_9 = _Cell(value_8)
                        _stmt_stack[-1].append(value_9)
                        value_10 = "entries"
                        value_11 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_10,))
                        _stmt_stack[-1].append(value_11)
                        value_12 = _Cell(value_11)
                        _stmt_stack[-1].append(value_12)
                        value_13 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_9, value_12)
                        _stmt_stack[-1].append(value_13)
                        local_t2p_l2608_4d9e846211_13 = value_13
                        _roots.scopes[-1].append(local_t2p_l2608_4d9e846211_13)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_15 = local_t2p_l2607_9cdcf8c05f_6
                        value_16 = _Cell(value_15)
                        _stmt_stack[-1].append(value_16)
                        value_17 = local_t2p_l2608_4d9e846211_13
                        value_18 = _Cell(value_17)
                        _stmt_stack[-1].append(value_18)
                        value_19 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_16, value_18)
                        _stmt_stack[-1].append(value_19)
                        local_t2p_l2609_de61bbf02c_19 = value_19
                        _roots.scopes[-1].append(local_t2p_l2609_de61bbf02c_19)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_21 = local_t2p_l2609_de61bbf02c_19
                    value_22 = _Cell(value_21)
                    _stmt_stack[-1].append(value_22)
                    value_23 = local_t2p_l2607_9cdcf8c05f_6
                    value_24 = _Cell(value_23)
                    _stmt_stack[-1].append(value_24)
                    value_25 = local_t2p_l2608_4d9e846211_13
                    value_26 = _Cell(value_25)
                    _stmt_stack[-1].append(value_26)
                    with _roots.heap.scope_context:
                        try:
                            value_27 = _Vector([], 0)
                            local_t2p_l2610_fca7191765_27 = _roots.bind(_Cell(value_27))
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_29 = _roots.keep(local_t2p_l2610_fca7191765_27)
                        value_30 = value_29
                    value_31 = _Cell(value_30)
                    _stmt_stack[-1].append(value_31)
                    value_32 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_22, value_24, value_26, value_31)
                    _stmt_stack[-1].append(value_32)
                    value_33 = value_32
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

def fn____npm_cache_packages_77ff974cddf37ce0f2_f3ed0471ca(state, local_t2p_l2611_006dd8deff_0, local_t2p_l2612_d68874409b_1, local_t2p_l2613_c60f8bb757_2, local_t2p_l2614_64b6db43fa_3, local_t2p_l2615_2f658c6c21_4, local_t2p_l2616_97124c5666_5):
    "Generated function: fn____npm_cache_packages_77ff974cddf37ce0f2_f3ed0471ca"
    with state._heap.frame(state, (local_t2p_l2611_006dd8deff_0, local_t2p_l2612_d68874409b_1, local_t2p_l2613_c60f8bb757_2, local_t2p_l2614_64b6db43fa_3, local_t2p_l2615_2f658c6c21_4, local_t2p_l2616_97124c5666_5,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_7 = local_t2p_l2611_006dd8deff_0.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l2612_d68874409b_1.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l2613_c60f8bb757_2.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = local_t2p_l2615_2f658c6c21_4.get()
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = local_t2p_l2614_64b6db43fa_3.get()
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = fn____npm_cache_packages_77ff974cddf37ce0f2_d7e91d33fd(state, value_8, value_10, value_12, value_14, value_16)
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

_linked_fn____npm_cache_packages_77ff974cddf37ce0f2_91124cebca = False
def fn____npm_cache_packages_77ff974cddf37ce0f2_91124cebca(state, local_t2p_l2772_2f3dbbb2c9_0, local_t2p_l2773_6a20345c5f_1, local_t2p_l2774_9c6f0d3278_2, local_t2p_l2775_f58ca8aef3_3, local_t2p_l2776_5b73c7619d_4):
    "Generated function: fn____npm_cache_packages_77ff974cddf37ce0f2_91124cebca"
    global _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_91124cebca, unit_014911dcc996, unit_232313f05355, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac73ed8aef22, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f3e69b8f1871, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_91124cebca:
        from pcc_npm_immer.units.dist import immer_de4d652390 as unit_014911dcc996
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_91124cebca = True
    with state._heap.frame(state, (local_t2p_l2772_2f3dbbb2c9_0, local_t2p_l2773_6a20345c5f_1, local_t2p_l2774_9c6f0d3278_2, local_t2p_l2775_f58ca8aef3_3, local_t2p_l2776_5b73c7619d_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_6 = _Cell("state")
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(False)
                _stmt_stack[-1].append(value_7)
                value_8 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_6, value_7)
                _stmt_stack[-1].append(value_8)
                local_t2p_l2777_fe9804094c_8 = value_8
                _roots.scopes[-1].append(local_t2p_l2777_fe9804094c_8)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_10 = local_t2p_l2777_fe9804094c_8
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = local_t2p_l2775_f58ca8aef3_3.get()
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = state.global____npm_cache_packages_77ff974cddf37ce0f2_978b8cd868.get()
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell("DRAFT_STATE")
                _stmt_stack[-1].append(value_16)
                value_17 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_15, value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGetKey_355090____bdef24c7ca(state, value_13, value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_11, value_20)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_22 = local_t2p_l2774_9c6f0d3278_2.get()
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
                    _stmt_stack.append([])
                    try:
                        value_28 = local_t2p_l2777_fe9804094c_8
                        value_29 = _Cell(value_28)
                        _stmt_stack[-1].append(value_29)
                        value_30 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_29)
                        _stmt_stack[-1].append(value_30)
                        value_31 = _Cell(value_30)
                        _stmt_stack[-1].append(value_31)
                        value_32 = _roots.keep(_Vector([value_31], 1))
                        local_t2p_l2778_f72c3ae2ed_32 = _roots.bind(_Cell(value_32))
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_34 = _roots.keep(local_t2p_l2778_f72c3ae2ed_32)
                    value_35 = value_34
                value_36 = _Cell(value_35)
                _stmt_stack[-1].append(value_36)
                value_37 = _Cell("assertUnrevoked")
                _stmt_stack[-1].append(value_37)
                value_38 = _Cell(True)
                _stmt_stack[-1].append(value_38)
                value_39 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_25, value_27, value_36, value_37, value_38)
                _stmt_stack[-1].append(value_39)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_40 = local_t2p_l2773_6a20345c5f_1.get()
                _stmt_stack[-1].append(value_40)
                value_41 = _Cell(value_40)
                _stmt_stack[-1].append(value_41)
                value_42 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_41)
                _stmt_stack[-1].append(value_42)
                value_43 = _Cell(value_42)
                _stmt_stack[-1].append(value_43)
                value_44 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_44)
                value_45 = _Cell(value_44)
                _stmt_stack[-1].append(value_45)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_46 = local_t2p_l2777_fe9804094c_8
                        value_47 = _Cell(value_46)
                        _stmt_stack[-1].append(value_47)
                        value_48 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_47)
                        _stmt_stack[-1].append(value_48)
                        value_49 = _Cell(value_48)
                        _stmt_stack[-1].append(value_49)
                        value_50 = _roots.keep(_Vector([value_49], 1))
                        local_t2p_l2779_f1688a00a4_50 = _roots.bind(_Cell(value_50))
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_52 = _roots.keep(local_t2p_l2779_f1688a00a4_50)
                    value_53 = value_52
                value_54 = _Cell(value_53)
                _stmt_stack[-1].append(value_54)
                value_55 = _Cell("prepareSetCopy")
                _stmt_stack[-1].append(value_55)
                value_56 = _Cell(True)
                _stmt_stack[-1].append(value_56)
                value_57 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_43, value_45, value_54, value_55, value_56)
                _stmt_stack[-1].append(value_57)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                        value_58 = local_t2p_l2777_fe9804094c_8
                        value_59 = _Cell(value_58)
                        _stmt_stack[-1].append(value_59)
                        value_60 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_59)
                        _stmt_stack[-1].append(value_60)
                        value_61 = _Cell(value_60)
                        _stmt_stack[-1].append(value_61)
                        value_62 = _Cell("copy_")
                        _stmt_stack[-1].append(value_62)
                        value_63 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_61, value_62)
                        _stmt_stack[-1].append(value_63)
                        local_t2p_l2780_f94fce7664_63 = value_63
                        _roots.scopes[-1].append(local_t2p_l2780_f94fce7664_63)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_65 = local_t2p_l2780_f94fce7664_63
                        value_66 = _Cell(value_65)
                        _stmt_stack[-1].append(value_66)
                        value_67 = "values"
                        value_68 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_67,))
                        _stmt_stack[-1].append(value_68)
                        value_69 = _Cell(value_68)
                        _stmt_stack[-1].append(value_69)
                        value_70 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_66, value_69)
                        _stmt_stack[-1].append(value_70)
                        local_t2p_l2781_9e59dacc4d_70 = value_70
                        _roots.scopes[-1].append(local_t2p_l2781_9e59dacc4d_70)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_72 = local_t2p_l2780_f94fce7664_63
                        value_73 = _Cell(value_72)
                        _stmt_stack[-1].append(value_73)
                        value_74 = local_t2p_l2781_9e59dacc4d_70
                        value_75 = _Cell(value_74)
                        _stmt_stack[-1].append(value_75)
                        value_76 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_73, value_75)
                        _stmt_stack[-1].append(value_76)
                        local_t2p_l2782_f8b153b9a7_76 = value_76
                        _roots.scopes[-1].append(local_t2p_l2782_f8b153b9a7_76)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_78 = local_t2p_l2782_f8b153b9a7_76
                    value_79 = _Cell(value_78)
                    _stmt_stack[-1].append(value_79)
                    value_80 = local_t2p_l2780_f94fce7664_63
                    value_81 = _Cell(value_80)
                    _stmt_stack[-1].append(value_81)
                    value_82 = local_t2p_l2781_9e59dacc4d_70
                    value_83 = _Cell(value_82)
                    _stmt_stack[-1].append(value_83)
                    with _roots.heap.scope_context:
                        try:
                            value_84 = _Vector([], 0)
                            local_t2p_l2783_ca3cacd1eb_84 = _roots.bind(_Cell(value_84))
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_86 = _roots.keep(local_t2p_l2783_ca3cacd1eb_84)
                        value_87 = value_86
                    value_88 = _Cell(value_87)
                    _stmt_stack[-1].append(value_88)
                    value_89 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_79, value_81, value_83, value_88)
                    _stmt_stack[-1].append(value_89)
                    value_90 = value_89
                _roots.operands[0].append(value_90)
                return value_90
            except (_Return, _Thrown) as _stmt_error:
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
                value_91 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _roots.operands[0].append(value_91)
                return value_91
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn____npm_cache_packages_77ff974cddf37ce0f2_2e84d5ddae = False
def fn____npm_cache_packages_77ff974cddf37ce0f2_2e84d5ddae(state, local_t2p_l2802_7dd8cf4d89_0, local_t2p_l2803_0569d49b4d_1, local_t2p_l2804_adede86484_2, local_t2p_l2805_e6992b8e8d_3, local_t2p_l2806_5ddb714e46_4, local_t2p_l2807_c88bc5687f_5):
    "Generated function: fn____npm_cache_packages_77ff974cddf37ce0f2_2e84d5ddae"
    global _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_2e84d5ddae, unit_e3b8b841a18a
    if not _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_2e84d5ddae:
        from pcc_npm_immer.units.dist.immer_de4d652390.functions import part_8 as unit_e3b8b841a18a
        _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_2e84d5ddae = True
    with state._heap.frame(state, (local_t2p_l2802_7dd8cf4d89_0, local_t2p_l2803_0569d49b4d_1, local_t2p_l2804_adede86484_2, local_t2p_l2805_e6992b8e8d_3, local_t2p_l2806_5ddb714e46_4, local_t2p_l2807_c88bc5687f_5,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_7 = local_t2p_l2802_7dd8cf4d89_0.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l2803_0569d49b4d_1.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l2804_adede86484_2.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = local_t2p_l2806_5ddb714e46_4.get()
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = local_t2p_l2805_e6992b8e8d_3.get()
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = unit_e3b8b841a18a.fn____npm_cache_packages_77ff974cddf37ce0f2_63a579aa28(state, value_8, value_10, value_12, value_14, value_16)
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

_linked_fn____npm_cache_packages_77ff974cddf37ce0f2_8fe4f65a65 = False
def fn____npm_cache_packages_77ff974cddf37ce0f2_8fe4f65a65(state):
    "Generated function: fn____npm_cache_packages_77ff974cddf37ce0f2_8fe4f65a65"
    global _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_8fe4f65a65, unit_8bbb157562b1, unit_c3722fe670d9
    if not _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_8fe4f65a65:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_npm_immer.units.dist.immer_de4d652390.functions import part_7 as unit_c3722fe670d9
        _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_8fe4f65a65 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = _Cell("___npm_cache_packages_77ff974cddf37ce0f28ebf3d80cde63ead56357d81f2962cbbb78e462b5dc32036b01b9b9d397795a625064e2c5d8e4551ae6a4d91810cf2480956efab38e56f_package_dist_immer_mjs:37722")
                _stmt_stack[-1].append(value_1)
                value_2 = _Cell("castDraft")
                _stmt_stack[-1].append(value_2)
                value_3 = _Cell(1.0)
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell("")
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(True)
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(True)
                _stmt_stack[-1].append(value_6)
                def value_7():
                    def invoke(argument0, argument1, argument2, argument3):
                        return unit_c3722fe670d9.fn____npm_cache_packages_77ff974cddf37ce0f2_500a398755(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                    def clone():
                        return value_7()
                    return _Function(unit_c3722fe670d9.fn____npm_cache_packages_77ff974cddf37ce0f2_500a398755, invoke, clone, state._function_code(unit_c3722fe670d9.fn____npm_cache_packages_77ff974cddf37ce0f2_500a398755), (state, ))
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

_linked_fn____npm_cache_packages_77ff974cddf37ce0f2_8306637ea7 = False
def fn____npm_cache_packages_77ff974cddf37ce0f2_8306637ea7(state):
    "Generated function: fn____npm_cache_packages_77ff974cddf37ce0f2_8306637ea7"
    global _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_8306637ea7, unit_014911dcc996
    if not _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_8306637ea7:
        from pcc_npm_immer.units.dist import immer_de4d652390 as unit_014911dcc996
        _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_8306637ea7 = True
    with state._heap.lock:
        _leaf_result = None
        try:
            value_1 = state.global____npm_cache_packages_77ff974cddf37ce0f2_afd67f157c.get()
            _leaf_result = value_1
            return _leaf_result
        finally:
            state._heap.poll((state, _leaf_result))

_linked_fn____npm_cache_packages_77ff974cddf37ce0f2_77f75fa214 = False
def fn____npm_cache_packages_77ff974cddf37ce0f2_77f75fa214(state):
    "Generated function: fn____npm_cache_packages_77ff974cddf37ce0f2_77f75fa214"
    global _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_77f75fa214, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_77f75fa214:
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_77f75fa214 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = _Cell("setAutoFreeze")
                _stmt_stack[-1].append(value_1)
                value_2 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleVarCell_5723____00f4678e59(state, value_1)
                _stmt_stack[-1].append(value_2)
                _roots.operands[0].append(value_2)
                return value_2
            except (_Return, _Thrown) as _stmt_error:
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
