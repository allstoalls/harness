# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_npm_zod._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_npm_zod import _values as _storage
_linked_fn____npm_cache_packages_e149b34141797f1bdf_11cc3945f0 = False
def fn____npm_cache_packages_e149b34141797f1bdf_11cc3945f0(state, local_t2p_l170_ee05324780_0, local_t2p_l171_a234491217_1, local_t2p_l172_329f1406cf_2, local_t2p_l173_06567c6827_3):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_11cc3945f0"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_11cc3945f0, unit_00eb3e0eb282, unit_5f1acd6a945c, unit_6b5c5ea96b87, unit_a3f5c78ce292, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f3e69b8f1871, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_11cc3945f0:
        from pcc_npm_zod.units.v4.classic import schemas_9c70400467 as unit_00eb3e0eb282
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from pcc_npm_zod.units.v4.core import index_0c60495e46 as unit_6b5c5ea96b87
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_11cc3945f0 = True
    with state._heap.frame(state, (local_t2p_l170_ee05324780_0, local_t2p_l171_a234491217_1, local_t2p_l172_329f1406cf_2, local_t2p_l173_06567c6827_3,)) as _roots:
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
                        local_t2p_l174_40543aba3e_7 = value_7
                        _roots.scopes[-1].append(local_t2p_l174_40543aba3e_7)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_9 = local_t2p_l174_40543aba3e_7
                        value_10 = _Cell(value_9)
                        _stmt_stack[-1].append(value_10)
                        value_11 = "_ipv6"
                        value_12 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_11,))
                        _stmt_stack[-1].append(value_12)
                        value_13 = _Cell(value_12)
                        _stmt_stack[-1].append(value_13)
                        value_14 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_10, value_13)
                        _stmt_stack[-1].append(value_14)
                        local_t2p_l175_9a4619eb6b_14 = value_14
                        _roots.scopes[-1].append(local_t2p_l175_9a4619eb6b_14)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_16 = local_t2p_l174_40543aba3e_7
                        value_17 = _Cell(value_16)
                        _stmt_stack[-1].append(value_17)
                        value_18 = local_t2p_l175_9a4619eb6b_14
                        value_19 = _Cell(value_18)
                        _stmt_stack[-1].append(value_19)
                        value_20 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_17, value_19)
                        _stmt_stack[-1].append(value_20)
                        local_t2p_l176_e12fe5541c_20 = value_20
                        _roots.scopes[-1].append(local_t2p_l176_e12fe5541c_20)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_22 = local_t2p_l176_e12fe5541c_20
                    value_23 = _Cell(value_22)
                    _stmt_stack[-1].append(value_23)
                    value_24 = local_t2p_l174_40543aba3e_7
                    value_25 = _Cell(value_24)
                    _stmt_stack[-1].append(value_25)
                    value_26 = local_t2p_l175_9a4619eb6b_14
                    value_27 = _Cell(value_26)
                    _stmt_stack[-1].append(value_27)
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_28 = state.global____npm_cache_packages_e149b34141797f1bdf_f200de76c0.get()
                            _stmt_stack[-1].append(value_28)
                            value_29 = _Cell(value_28)
                            _stmt_stack[-1].append(value_29)
                            value_30 = _Cell("ZodIPv6")
                            _stmt_stack[-1].append(value_30)
                            value_31 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_29, value_30)
                            _stmt_stack[-1].append(value_31)
                            value_32 = _Cell(value_31)
                            _stmt_stack[-1].append(value_32)
                            value_33 = local_t2p_l173_06567c6827_3.get()
                            _stmt_stack[-1].append(value_33)
                            value_34 = _Cell(value_33)
                            _stmt_stack[-1].append(value_34)
                            value_35 = _roots.keep(_Vector([value_32, value_34], 2))
                            local_t2p_l177_6943ff4e80_35 = _roots.bind(_Cell(value_35))
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_37 = _roots.keep(local_t2p_l177_6943ff4e80_35)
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_6defba09af = False
def fn____npm_cache_packages_e149b34141797f1bdf_6defba09af(state, local_t2p_l210_0f00f135c2_0, local_t2p_l211_804722c2e7_1, local_t2p_l212_c44a312e45_2, local_t2p_l213_82c75efeee_3):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_6defba09af"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_6defba09af, unit_00eb3e0eb282, unit_5f1acd6a945c, unit_6b5c5ea96b87, unit_a3f5c78ce292, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f3e69b8f1871, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_6defba09af:
        from pcc_npm_zod.units.v4.classic import schemas_9c70400467 as unit_00eb3e0eb282
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from pcc_npm_zod.units.v4.core import index_0c60495e46 as unit_6b5c5ea96b87
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_6defba09af = True
    with state._heap.frame(state, (local_t2p_l210_0f00f135c2_0, local_t2p_l211_804722c2e7_1, local_t2p_l212_c44a312e45_2, local_t2p_l213_82c75efeee_3,)) as _roots:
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
                        local_t2p_l214_0cab2ba1c0_7 = value_7
                        _roots.scopes[-1].append(local_t2p_l214_0cab2ba1c0_7)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_9 = local_t2p_l214_0cab2ba1c0_7
                        value_10 = _Cell(value_9)
                        _stmt_stack[-1].append(value_10)
                        value_11 = "_e164"
                        value_12 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_11,))
                        _stmt_stack[-1].append(value_12)
                        value_13 = _Cell(value_12)
                        _stmt_stack[-1].append(value_13)
                        value_14 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_10, value_13)
                        _stmt_stack[-1].append(value_14)
                        local_t2p_l215_d22d0faa12_14 = value_14
                        _roots.scopes[-1].append(local_t2p_l215_d22d0faa12_14)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_16 = local_t2p_l214_0cab2ba1c0_7
                        value_17 = _Cell(value_16)
                        _stmt_stack[-1].append(value_17)
                        value_18 = local_t2p_l215_d22d0faa12_14
                        value_19 = _Cell(value_18)
                        _stmt_stack[-1].append(value_19)
                        value_20 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_17, value_19)
                        _stmt_stack[-1].append(value_20)
                        local_t2p_l216_8c17a7d239_20 = value_20
                        _roots.scopes[-1].append(local_t2p_l216_8c17a7d239_20)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_22 = local_t2p_l216_8c17a7d239_20
                    value_23 = _Cell(value_22)
                    _stmt_stack[-1].append(value_23)
                    value_24 = local_t2p_l214_0cab2ba1c0_7
                    value_25 = _Cell(value_24)
                    _stmt_stack[-1].append(value_25)
                    value_26 = local_t2p_l215_d22d0faa12_14
                    value_27 = _Cell(value_26)
                    _stmt_stack[-1].append(value_27)
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_28 = state.global____npm_cache_packages_e149b34141797f1bdf_8e2e5a676b.get()
                            _stmt_stack[-1].append(value_28)
                            value_29 = _Cell(value_28)
                            _stmt_stack[-1].append(value_29)
                            value_30 = _Cell("ZodE164")
                            _stmt_stack[-1].append(value_30)
                            value_31 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_29, value_30)
                            _stmt_stack[-1].append(value_31)
                            value_32 = _Cell(value_31)
                            _stmt_stack[-1].append(value_32)
                            value_33 = local_t2p_l213_82c75efeee_3.get()
                            _stmt_stack[-1].append(value_33)
                            value_34 = _Cell(value_33)
                            _stmt_stack[-1].append(value_34)
                            value_35 = _roots.keep(_Vector([value_32, value_34], 2))
                            local_t2p_l217_b4ca42f6f8_35 = _roots.bind(_Cell(value_35))
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_37 = _roots.keep(local_t2p_l217_b4ca42f6f8_35)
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_1751e62069 = False
def fn____npm_cache_packages_e149b34141797f1bdf_1751e62069(state, local_t2p_l279_6d31a1df08_0, local_t2p_l280_ccb2842d97_1, local_t2p_l281_864fd093f5_2, local_t2p_l282_eccd916f33_3, local_t2p_l283_a60f7df81f_4):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_1751e62069"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_1751e62069, unit_00eb3e0eb282, unit_5f1acd6a945c, unit_6b5c5ea96b87, unit_978244ecfe9e, unit_9cf40e83cb9a, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac73ed8aef22, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f3e69b8f1871, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_1751e62069:
        from pcc_npm_zod.units.v4.classic import schemas_9c70400467 as unit_00eb3e0eb282
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from pcc_npm_zod.units.v4.core import index_0c60495e46 as unit_6b5c5ea96b87
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_1751e62069 = True
    with state._heap.frame(state, (local_t2p_l279_6d31a1df08_0, local_t2p_l280_ccb2842d97_1, local_t2p_l281_864fd093f5_2, local_t2p_l282_eccd916f33_3, local_t2p_l283_a60f7df81f_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_6 = _Cell("enc")
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(False)
                _stmt_stack[-1].append(value_7)
                value_8 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_6, value_7)
                _stmt_stack[-1].append(value_8)
                local_t2p_l284_dfa7d30a39_8 = value_8
                _roots.scopes[-1].append(local_t2p_l284_dfa7d30a39_8)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_10 = _Cell("format")
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(False)
                _stmt_stack[-1].append(value_11)
                value_12 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_10, value_11)
                _stmt_stack[-1].append(value_12)
                local_t2p_l285_2425caa580_12 = value_12
                _roots.scopes[-1].append(local_t2p_l285_2425caa580_12)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_14 = _Cell("regex")
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(False)
                _stmt_stack[-1].append(value_15)
                value_16 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_14, value_15)
                _stmt_stack[-1].append(value_16)
                local_t2p_l286_8dc26dbca8_16 = value_16
                _roots.scopes[-1].append(local_t2p_l286_8dc26dbca8_16)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_18 = local_t2p_l284_dfa7d30a39_8
                value_19 = _Cell(value_18)
                _stmt_stack[-1].append(value_19)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        with _roots.heap.scope_context:
                            try:
                                value_20 = local_t2p_l283_a60f7df81f_4.get()
                                local_t2p_l287_01dde00aec_20 = value_20
                                _roots.scopes[-1].append(local_t2p_l287_01dde00aec_20)
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_22 = local_t2p_l287_01dde00aec_20
                            value_23 = value_22.tag
                            value_24 = value_23 == 0
                            value_25 = value_24
                            if not value_24:
                                value_26 = local_t2p_l287_01dde00aec_20
                                value_27 = value_26.tag
                                value_28 = value_27 == 1
                                value_25 = value_28
                            if value_25:
                                value_30 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                _stmt_stack[-1].append(value_30)
                                value_29 = value_30
                            else:
                                value_31 = local_t2p_l287_01dde00aec_20
                                value_32 = _Cell(value_31)
                                _stmt_stack[-1].append(value_32)
                                value_33 = _Cell("enc")
                                _stmt_stack[-1].append(value_33)
                                value_34 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_32, value_33)
                                _stmt_stack[-1].append(value_34)
                                value_29 = value_34
                            value_35 = _roots.keep(value_29)
                        local_t2p_l288_8122bdc4d3_35 = value_35
                        _roots.scopes[-1].append(local_t2p_l288_8122bdc4d3_35)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_37 = local_t2p_l288_8122bdc4d3_35
                    value_38 = value_37.tag
                    value_39 = value_38 == 0
                    value_40 = value_39
                    if not value_39:
                        value_41 = local_t2p_l288_8122bdc4d3_35
                        value_42 = value_41.tag
                        value_43 = value_42 == 1
                        value_40 = value_43
                    if value_40:
                        value_45 = "hex"
                        value_46 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_45,))
                        _stmt_stack[-1].append(value_46)
                        value_44 = value_46
                    else:
                        value_47 = local_t2p_l288_8122bdc4d3_35
                        value_44 = value_47
                    value_48 = _roots.keep(value_44)
                value_49 = _Cell(value_48)
                _stmt_stack[-1].append(value_49)
                value_50 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_19, value_49)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_51 = local_t2p_l285_2425caa580_12
                value_52 = _Cell(value_51)
                _stmt_stack[-1].append(value_52)
                value_53 = ""
                value_54 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_53,))
                _stmt_stack[-1].append(value_54)
                value_55 = _Cell(value_54)
                _stmt_stack[-1].append(value_55)
                value_56 = local_t2p_l282_eccd916f33_3.get()
                _stmt_stack[-1].append(value_56)
                value_57 = _Cell(value_56)
                _stmt_stack[-1].append(value_57)
                value_58 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsTemplateText_160023____15d7ae7c61(state, value_57)
                _stmt_stack[-1].append(value_58)
                value_59 = _Cell(value_58)
                _stmt_stack[-1].append(value_59)
                value_60 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_55, value_59)
                _stmt_stack[-1].append(value_60)
                value_61 = _Cell(value_60)
                _stmt_stack[-1].append(value_61)
                value_62 = "_"
                value_63 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_62,))
                _stmt_stack[-1].append(value_63)
                value_64 = _Cell(value_63)
                _stmt_stack[-1].append(value_64)
                value_65 = local_t2p_l284_dfa7d30a39_8
                value_66 = _Cell(value_65)
                _stmt_stack[-1].append(value_66)
                value_67 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_66)
                _stmt_stack[-1].append(value_67)
                value_68 = _Cell(value_67)
                _stmt_stack[-1].append(value_68)
                value_69 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsTemplateText_160023____15d7ae7c61(state, value_68)
                _stmt_stack[-1].append(value_69)
                value_70 = _Cell(value_69)
                _stmt_stack[-1].append(value_70)
                value_71 = ""
                value_72 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_71,))
                _stmt_stack[-1].append(value_72)
                value_73 = _Cell(value_72)
                _stmt_stack[-1].append(value_73)
                value_74 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_70, value_73)
                _stmt_stack[-1].append(value_74)
                value_75 = _Cell(value_74)
                _stmt_stack[-1].append(value_75)
                value_76 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_64, value_75)
                _stmt_stack[-1].append(value_76)
                value_77 = _Cell(value_76)
                _stmt_stack[-1].append(value_77)
                value_78 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_61, value_77)
                _stmt_stack[-1].append(value_78)
                value_79 = _Cell(value_78)
                _stmt_stack[-1].append(value_79)
                value_80 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_52, value_79)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_81 = local_t2p_l286_8dc26dbca8_16
                value_82 = _Cell(value_81)
                _stmt_stack[-1].append(value_82)
                value_83 = state.global____npm_cache_packages_e149b34141797f1bdf_add16e8266.get()
                _stmt_stack[-1].append(value_83)
                value_84 = _Cell(value_83)
                _stmt_stack[-1].append(value_84)
                value_85 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleGetName_7e1a8f3bbb(state, value_84)
                _stmt_stack[-1].append(value_85)
                value_86 = _Cell(value_85)
                _stmt_stack[-1].append(value_86)
                value_87 = _Cell("regexes")
                _stmt_stack[-1].append(value_87)
                value_88 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_86, value_87)
                _stmt_stack[-1].append(value_88)
                value_89 = _Cell(value_88)
                _stmt_stack[-1].append(value_89)
                value_90 = local_t2p_l285_2425caa580_12
                value_91 = _Cell(value_90)
                _stmt_stack[-1].append(value_91)
                value_92 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_91)
                _stmt_stack[-1].append(value_92)
                value_93 = _Cell(value_92)
                _stmt_stack[-1].append(value_93)
                value_94 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGetKey_355090____bdef24c7ca(state, value_89, value_93)
                _stmt_stack[-1].append(value_94)
                value_95 = _Cell(value_94)
                _stmt_stack[-1].append(value_95)
                value_96 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_82, value_95)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_97 = local_t2p_l286_8dc26dbca8_16
                value_98 = _Cell(value_97)
                _stmt_stack[-1].append(value_98)
                value_99 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_98)
                _stmt_stack[-1].append(value_99)
                value_100 = _Cell(value_99)
                _stmt_stack[-1].append(value_100)
                value_101 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_100)
                value_102 = not (value_101)
                value_103 = value_102
                value_104 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_103,))
                _stmt_stack[-1].append(value_104)
                value_105 = _Cell(value_104)
                _stmt_stack[-1].append(value_105)
                value_106 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_105)
                if value_106:
                    _stmt_stack.append([])
                    try:
                        value_107 = _Cell("Error")
                        _stmt_stack[-1].append(value_107)
                        value_108 = _Cell(True)
                        _stmt_stack[-1].append(value_108)
                        value_109 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_107, value_108)
                        _stmt_stack[-1].append(value_109)
                        value_110 = _Cell(value_109)
                        _stmt_stack[-1].append(value_110)
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                value_111 = "Unrecognized hash format: "
                                value_112 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_111,))
                                _stmt_stack[-1].append(value_112)
                                value_113 = _Cell(value_112)
                                _stmt_stack[-1].append(value_113)
                                value_114 = local_t2p_l285_2425caa580_12
                                value_115 = _Cell(value_114)
                                _stmt_stack[-1].append(value_115)
                                value_116 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_115)
                                _stmt_stack[-1].append(value_116)
                                value_117 = _Cell(value_116)
                                _stmt_stack[-1].append(value_117)
                                value_118 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsTemplateText_160023____15d7ae7c61(state, value_117)
                                _stmt_stack[-1].append(value_118)
                                value_119 = _Cell(value_118)
                                _stmt_stack[-1].append(value_119)
                                value_120 = ""
                                value_121 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_120,))
                                _stmt_stack[-1].append(value_121)
                                value_122 = _Cell(value_121)
                                _stmt_stack[-1].append(value_122)
                                value_123 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_119, value_122)
                                _stmt_stack[-1].append(value_123)
                                value_124 = _Cell(value_123)
                                _stmt_stack[-1].append(value_124)
                                value_125 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_113, value_124)
                                _stmt_stack[-1].append(value_125)
                                value_126 = _Cell(value_125)
                                _stmt_stack[-1].append(value_126)
                                value_127 = _roots.keep(_Vector([value_126], 1))
                                local_t2p_l289_4cb4af9464_127 = _roots.bind(_Cell(value_127))
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_129 = _roots.keep(local_t2p_l289_4cb4af9464_127)
                            value_130 = value_129
                        value_131 = _Cell(value_130)
                        _stmt_stack[-1].append(value_131)
                        value_132 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsConstruct_93031____6c343b9dd2(state, value_110, value_131)
                        _stmt_stack[-1].append(value_132)
                        raise _Thrown("_exception_e18b50ad06c684", value_132, True)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_133 = state.global____npm_cache_packages_e149b34141797f1bdf_add16e8266.get()
                        _stmt_stack[-1].append(value_133)
                        value_134 = _Cell(value_133)
                        _stmt_stack[-1].append(value_134)
                        value_135 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleGetName_7e1a8f3bbb(state, value_134)
                        _stmt_stack[-1].append(value_135)
                        local_t2p_l290_3751000242_135 = value_135
                        _roots.scopes[-1].append(local_t2p_l290_3751000242_135)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_137 = local_t2p_l290_3751000242_135
                        value_138 = _Cell(value_137)
                        _stmt_stack[-1].append(value_138)
                        value_139 = "_stringFormat"
                        value_140 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_139,))
                        _stmt_stack[-1].append(value_140)
                        value_141 = _Cell(value_140)
                        _stmt_stack[-1].append(value_141)
                        value_142 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_138, value_141)
                        _stmt_stack[-1].append(value_142)
                        local_t2p_l291_5809a249c8_142 = value_142
                        _roots.scopes[-1].append(local_t2p_l291_5809a249c8_142)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_144 = local_t2p_l290_3751000242_135
                        value_145 = _Cell(value_144)
                        _stmt_stack[-1].append(value_145)
                        value_146 = local_t2p_l291_5809a249c8_142
                        value_147 = _Cell(value_146)
                        _stmt_stack[-1].append(value_147)
                        value_148 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_145, value_147)
                        _stmt_stack[-1].append(value_148)
                        local_t2p_l292_88a9b18506_148 = value_148
                        _roots.scopes[-1].append(local_t2p_l292_88a9b18506_148)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_150 = local_t2p_l292_88a9b18506_148
                    value_151 = _Cell(value_150)
                    _stmt_stack[-1].append(value_151)
                    value_152 = local_t2p_l290_3751000242_135
                    value_153 = _Cell(value_152)
                    _stmt_stack[-1].append(value_153)
                    value_154 = local_t2p_l291_5809a249c8_142
                    value_155 = _Cell(value_154)
                    _stmt_stack[-1].append(value_155)
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_156 = state.global____npm_cache_packages_e149b34141797f1bdf_67dc1cbc30.get()
                            _stmt_stack[-1].append(value_156)
                            value_157 = _Cell(value_156)
                            _stmt_stack[-1].append(value_157)
                            value_158 = _Cell("ZodCustomStringFormat")
                            _stmt_stack[-1].append(value_158)
                            value_159 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_157, value_158)
                            _stmt_stack[-1].append(value_159)
                            value_160 = _Cell(value_159)
                            _stmt_stack[-1].append(value_160)
                            value_161 = local_t2p_l285_2425caa580_12
                            value_162 = _Cell(value_161)
                            _stmt_stack[-1].append(value_162)
                            value_163 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_162)
                            _stmt_stack[-1].append(value_163)
                            value_164 = _Cell(value_163)
                            _stmt_stack[-1].append(value_164)
                            value_165 = local_t2p_l286_8dc26dbca8_16
                            value_166 = _Cell(value_165)
                            _stmt_stack[-1].append(value_166)
                            value_167 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_166)
                            _stmt_stack[-1].append(value_167)
                            value_168 = _Cell(value_167)
                            _stmt_stack[-1].append(value_168)
                            value_169 = local_t2p_l283_a60f7df81f_4.get()
                            _stmt_stack[-1].append(value_169)
                            value_170 = _Cell(value_169)
                            _stmt_stack[-1].append(value_170)
                            value_171 = _roots.keep(_Vector([value_160, value_164, value_168, value_170], 4))
                            local_t2p_l293_f687b2b006_171 = _roots.bind(_Cell(value_171))
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_173 = _roots.keep(local_t2p_l293_f687b2b006_171)
                        value_174 = value_173
                    value_175 = _Cell(value_174)
                    _stmt_stack[-1].append(value_175)
                    value_176 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_151, value_153, value_155, value_175)
                    _stmt_stack[-1].append(value_176)
                    value_177 = value_176
                raise _Return(value_177)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_178 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_178)
                raise _Return(value_178)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_df7606150f = False
def fn____npm_cache_packages_e149b34141797f1bdf_df7606150f(state, local_t2p_l342_b343c6b969_0, local_t2p_l343_a5205c3b57_1, local_t2p_l344_14dfc5db96_2, local_t2p_l345_3f7dd99a61_3):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_df7606150f"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_df7606150f, unit_00eb3e0eb282, unit_5f1acd6a945c, unit_6b5c5ea96b87, unit_a3f5c78ce292, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f3e69b8f1871, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_df7606150f:
        from pcc_npm_zod.units.v4.classic import schemas_9c70400467 as unit_00eb3e0eb282
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from pcc_npm_zod.units.v4.core import index_0c60495e46 as unit_6b5c5ea96b87
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_df7606150f = True
    with state._heap.frame(state, (local_t2p_l342_b343c6b969_0, local_t2p_l343_a5205c3b57_1, local_t2p_l344_14dfc5db96_2, local_t2p_l345_3f7dd99a61_3,)) as _roots:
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
                        local_t2p_l346_6915abd1f2_7 = value_7
                        _roots.scopes[-1].append(local_t2p_l346_6915abd1f2_7)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_9 = local_t2p_l346_6915abd1f2_7
                        value_10 = _Cell(value_9)
                        _stmt_stack[-1].append(value_10)
                        value_11 = "_boolean"
                        value_12 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_11,))
                        _stmt_stack[-1].append(value_12)
                        value_13 = _Cell(value_12)
                        _stmt_stack[-1].append(value_13)
                        value_14 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_10, value_13)
                        _stmt_stack[-1].append(value_14)
                        local_t2p_l347_8684e3be51_14 = value_14
                        _roots.scopes[-1].append(local_t2p_l347_8684e3be51_14)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_16 = local_t2p_l346_6915abd1f2_7
                        value_17 = _Cell(value_16)
                        _stmt_stack[-1].append(value_17)
                        value_18 = local_t2p_l347_8684e3be51_14
                        value_19 = _Cell(value_18)
                        _stmt_stack[-1].append(value_19)
                        value_20 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_17, value_19)
                        _stmt_stack[-1].append(value_20)
                        local_t2p_l348_5ae7dcd2e8_20 = value_20
                        _roots.scopes[-1].append(local_t2p_l348_5ae7dcd2e8_20)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_22 = local_t2p_l348_5ae7dcd2e8_20
                    value_23 = _Cell(value_22)
                    _stmt_stack[-1].append(value_23)
                    value_24 = local_t2p_l346_6915abd1f2_7
                    value_25 = _Cell(value_24)
                    _stmt_stack[-1].append(value_25)
                    value_26 = local_t2p_l347_8684e3be51_14
                    value_27 = _Cell(value_26)
                    _stmt_stack[-1].append(value_27)
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_28 = state.global____npm_cache_packages_e149b34141797f1bdf_24d6eec2a1.get()
                            _stmt_stack[-1].append(value_28)
                            value_29 = _Cell(value_28)
                            _stmt_stack[-1].append(value_29)
                            value_30 = _Cell("ZodBoolean")
                            _stmt_stack[-1].append(value_30)
                            value_31 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_29, value_30)
                            _stmt_stack[-1].append(value_31)
                            value_32 = _Cell(value_31)
                            _stmt_stack[-1].append(value_32)
                            value_33 = local_t2p_l345_3f7dd99a61_3.get()
                            _stmt_stack[-1].append(value_33)
                            value_34 = _Cell(value_33)
                            _stmt_stack[-1].append(value_34)
                            value_35 = _roots.keep(_Vector([value_32, value_34], 2))
                            local_t2p_l349_5e2d6d5316_35 = _roots.bind(_Cell(value_35))
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_37 = _roots.keep(local_t2p_l349_5e2d6d5316_35)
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_31a0632bdc = False
def fn____npm_cache_packages_e149b34141797f1bdf_31a0632bdc(state, local_t2p_l405_1e5446f27f_0, local_t2p_l406_d8306e591d_1, local_t2p_l407_abe4c55afc_2):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_31a0632bdc"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_31a0632bdc, unit_00eb3e0eb282, unit_5f1acd6a945c, unit_6b5c5ea96b87, unit_a3f5c78ce292, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f3e69b8f1871, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_31a0632bdc:
        from pcc_npm_zod.units.v4.classic import schemas_9c70400467 as unit_00eb3e0eb282
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from pcc_npm_zod.units.v4.core import index_0c60495e46 as unit_6b5c5ea96b87
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_31a0632bdc = True
    with state._heap.frame(state, (local_t2p_l405_1e5446f27f_0, local_t2p_l406_d8306e591d_1, local_t2p_l407_abe4c55afc_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_4 = state.global____npm_cache_packages_e149b34141797f1bdf_add16e8266.get()
                        _stmt_stack[-1].append(value_4)
                        value_5 = _Cell(value_4)
                        _stmt_stack[-1].append(value_5)
                        value_6 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleGetName_7e1a8f3bbb(state, value_5)
                        _stmt_stack[-1].append(value_6)
                        local_t2p_l408_0278637f05_6 = value_6
                        _roots.scopes[-1].append(local_t2p_l408_0278637f05_6)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_8 = local_t2p_l408_0278637f05_6
                        value_9 = _Cell(value_8)
                        _stmt_stack[-1].append(value_9)
                        value_10 = "_unknown"
                        value_11 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_10,))
                        _stmt_stack[-1].append(value_11)
                        value_12 = _Cell(value_11)
                        _stmt_stack[-1].append(value_12)
                        value_13 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_9, value_12)
                        _stmt_stack[-1].append(value_13)
                        local_t2p_l409_9f61996219_13 = value_13
                        _roots.scopes[-1].append(local_t2p_l409_9f61996219_13)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_15 = local_t2p_l408_0278637f05_6
                        value_16 = _Cell(value_15)
                        _stmt_stack[-1].append(value_16)
                        value_17 = local_t2p_l409_9f61996219_13
                        value_18 = _Cell(value_17)
                        _stmt_stack[-1].append(value_18)
                        value_19 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_16, value_18)
                        _stmt_stack[-1].append(value_19)
                        local_t2p_l410_988862de5b_19 = value_19
                        _roots.scopes[-1].append(local_t2p_l410_988862de5b_19)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_21 = local_t2p_l410_988862de5b_19
                    value_22 = _Cell(value_21)
                    _stmt_stack[-1].append(value_22)
                    value_23 = local_t2p_l408_0278637f05_6
                    value_24 = _Cell(value_23)
                    _stmt_stack[-1].append(value_24)
                    value_25 = local_t2p_l409_9f61996219_13
                    value_26 = _Cell(value_25)
                    _stmt_stack[-1].append(value_26)
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_27 = state.global____npm_cache_packages_e149b34141797f1bdf_2b339fc0a9.get()
                            _stmt_stack[-1].append(value_27)
                            value_28 = _Cell(value_27)
                            _stmt_stack[-1].append(value_28)
                            value_29 = _Cell("ZodUnknown")
                            _stmt_stack[-1].append(value_29)
                            value_30 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_28, value_29)
                            _stmt_stack[-1].append(value_30)
                            value_31 = _Cell(value_30)
                            _stmt_stack[-1].append(value_31)
                            value_32 = _roots.keep(_Vector([value_31], 1))
                            local_t2p_l411_d1da75cbbd_32 = _roots.bind(_Cell(value_32))
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_34 = _roots.keep(local_t2p_l411_d1da75cbbd_32)
                        value_35 = value_34
                    value_36 = _Cell(value_35)
                    _stmt_stack[-1].append(value_36)
                    value_37 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_22, value_24, value_26, value_36)
                    _stmt_stack[-1].append(value_37)
                    value_38 = value_37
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
            try:
                value_39 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _roots.operands[0].append(value_39)
                return value_39
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_cd76531690 = False
def fn____npm_cache_packages_e149b34141797f1bdf_cd76531690(state, local_t2p_l667_78a377b956_0, local_t2p_l668_105b601752_1, local_t2p_l669_b5eb9cb06d_2, local_t2p_l670_82db0306ec_3):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_cd76531690"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_cd76531690, unit_00eb3e0eb282, unit_5f1acd6a945c, unit_6b5c5ea96b87, unit_a3f5c78ce292, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f3e69b8f1871, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_cd76531690:
        from pcc_npm_zod.units.v4.classic import schemas_9c70400467 as unit_00eb3e0eb282
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from pcc_npm_zod.units.v4.core import index_0c60495e46 as unit_6b5c5ea96b87
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_cd76531690 = True
    with state._heap.frame(state, (local_t2p_l667_78a377b956_0, local_t2p_l668_105b601752_1, local_t2p_l669_b5eb9cb06d_2, local_t2p_l670_82db0306ec_3,)) as _roots:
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
                        local_t2p_l671_de96e09137_7 = value_7
                        _roots.scopes[-1].append(local_t2p_l671_de96e09137_7)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_9 = local_t2p_l671_de96e09137_7
                        value_10 = _Cell(value_9)
                        _stmt_stack[-1].append(value_10)
                        value_11 = "_file"
                        value_12 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_11,))
                        _stmt_stack[-1].append(value_12)
                        value_13 = _Cell(value_12)
                        _stmt_stack[-1].append(value_13)
                        value_14 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_10, value_13)
                        _stmt_stack[-1].append(value_14)
                        local_t2p_l672_cebd02ed0f_14 = value_14
                        _roots.scopes[-1].append(local_t2p_l672_cebd02ed0f_14)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_16 = local_t2p_l671_de96e09137_7
                        value_17 = _Cell(value_16)
                        _stmt_stack[-1].append(value_17)
                        value_18 = local_t2p_l672_cebd02ed0f_14
                        value_19 = _Cell(value_18)
                        _stmt_stack[-1].append(value_19)
                        value_20 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_17, value_19)
                        _stmt_stack[-1].append(value_20)
                        local_t2p_l673_c96414d41c_20 = value_20
                        _roots.scopes[-1].append(local_t2p_l673_c96414d41c_20)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_22 = local_t2p_l673_c96414d41c_20
                    value_23 = _Cell(value_22)
                    _stmt_stack[-1].append(value_23)
                    value_24 = local_t2p_l671_de96e09137_7
                    value_25 = _Cell(value_24)
                    _stmt_stack[-1].append(value_25)
                    value_26 = local_t2p_l672_cebd02ed0f_14
                    value_27 = _Cell(value_26)
                    _stmt_stack[-1].append(value_27)
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_28 = state.global____npm_cache_packages_e149b34141797f1bdf_a7f7312ba2.get()
                            _stmt_stack[-1].append(value_28)
                            value_29 = _Cell(value_28)
                            _stmt_stack[-1].append(value_29)
                            value_30 = _Cell("ZodFile")
                            _stmt_stack[-1].append(value_30)
                            value_31 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_29, value_30)
                            _stmt_stack[-1].append(value_31)
                            value_32 = _Cell(value_31)
                            _stmt_stack[-1].append(value_32)
                            value_33 = local_t2p_l670_82db0306ec_3.get()
                            _stmt_stack[-1].append(value_33)
                            value_34 = _Cell(value_33)
                            _stmt_stack[-1].append(value_34)
                            value_35 = _roots.keep(_Vector([value_32, value_34], 2))
                            local_t2p_l674_d1ce2788bf_35 = _roots.bind(_Cell(value_35))
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_37 = _roots.keep(local_t2p_l674_d1ce2788bf_35)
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_6055ca331a = False
def fn____npm_cache_packages_e149b34141797f1bdf_6055ca331a(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_6055ca331a"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_6055ca331a, unit_0fd696333616
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_6055ca331a:
        from pcc_npm_zod.units.v4.core import regexes_101d5256ec as unit_0fd696333616
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_6055ca331a = True
    with state._heap.lock:
        _leaf_result = None
        try:
            value_1 = state.global____npm_cache_packages_e149b34141797f1bdf_9c2d3e7814.get()
            _leaf_result = value_1
            return _leaf_result
        finally:
            state._heap.poll((state, _leaf_result))

_linked_fn____npm_cache_packages_e149b34141797f1bdf_a9e0a883ff = False
def fn____npm_cache_packages_e149b34141797f1bdf_a9e0a883ff(state, local_t2p_l1412_ae748a23bd_0, local_t2p_l1413_db7f8324f5_1, local_t2p_l1414_bb53569d08_2, local_t2p_l1415_7f79b0c548_3):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_a9e0a883ff"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_a9e0a883ff, unit_1b50368bf055, unit_c5fed1039dd5
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_a9e0a883ff:
        from pcc_npm_zod.units.v4.classic.schemas_9c70400467.functions import part_0 as unit_1b50368bf055
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_a9e0a883ff = True
    with state._heap.frame(state, (local_t2p_l1412_ae748a23bd_0, local_t2p_l1413_db7f8324f5_1, local_t2p_l1414_bb53569d08_2, local_t2p_l1415_7f79b0c548_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l1415_7f79b0c548_3.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l1412_ae748a23bd_0.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l1413_db7f8324f5_1.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l1414_bb53569d08_2.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = local_t2p_l1415_7f79b0c548_3.get()
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(0.0)
                _stmt_stack[-1].append(value_15)
                value_16 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_14, value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = unit_1b50368bf055.fn____npm_cache_packages_e149b34141797f1bdf_7e2bfc00e5(state, value_6, value_8, value_10, value_12, value_17)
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_366eb85fb1 = False
def fn____npm_cache_packages_e149b34141797f1bdf_366eb85fb1(state, local_t2p_l1438_abc0c0ef06_0, local_t2p_l1439_1cd52adf1f_1, local_t2p_l1440_c582685831_2, local_t2p_l1441_1104785d51_3):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_366eb85fb1"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_366eb85fb1, unit_2e7fff15e28b
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_366eb85fb1:
        from pcc_npm_zod.units.v4.classic.schemas_9c70400467.functions import part_8 as unit_2e7fff15e28b
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_366eb85fb1 = True
    with state._heap.frame(state, (local_t2p_l1438_abc0c0ef06_0, local_t2p_l1439_1cd52adf1f_1, local_t2p_l1440_c582685831_2, local_t2p_l1441_1104785d51_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l1441_1104785d51_3.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l1438_abc0c0ef06_0.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l1439_1cd52adf1f_1.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l1440_c582685831_2.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = unit_2e7fff15e28b.fn____npm_cache_packages_e149b34141797f1bdf_298201e74c(state, value_6, value_8, value_10, value_12)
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_032a09bf3a = False
def fn____npm_cache_packages_e149b34141797f1bdf_032a09bf3a(state, local_t2p_l1529_2cdfe32e2a_0, local_t2p_l1530_bff00b1b89_1, local_t2p_l1531_b5bcb4915c_2, local_t2p_l1532_3de3f6f628_3, local_t2p_l1533_4e7cc570f9_4):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_032a09bf3a"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_032a09bf3a, unit_232313f05355, unit_8bbb157562b1, unit_a0a484c5344e, unit_d79bc5f7d0bd, unit_ee88391c8945
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_032a09bf3a:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_npm_zod.units.v4.classic.schemas_9c70400467.functions import part_c as unit_a0a484c5344e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_npm_zod.units.v4.classic.schemas_9c70400467.functions import part_3 as unit_ee88391c8945
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_032a09bf3a = True
    with state._heap.frame(state, (local_t2p_l1529_2cdfe32e2a_0, local_t2p_l1530_bff00b1b89_1, local_t2p_l1531_b5bcb4915c_2, local_t2p_l1532_3de3f6f628_3, local_t2p_l1533_4e7cc570f9_4,)) as _roots:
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
                        return unit_a0a484c5344e.fn____npm_cache_packages_e149b34141797f1bdf_254966681c(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                    def clone():
                        return value_12()
                    return _Function(unit_a0a484c5344e.fn____npm_cache_packages_e149b34141797f1bdf_254966681c, invoke, clone, state._function_code(unit_a0a484c5344e.fn____npm_cache_packages_e149b34141797f1bdf_254966681c), (state, ))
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
                    _stmt_stack.append([])
                    try:
                        value_19 = local_t2p_l1532_3de3f6f628_3.get()
                        _stmt_stack[-1].append(value_19)
                        value_20 = _Cell(value_19)
                        _stmt_stack[-1].append(value_20)
                        value_21 = _Cell("___npm_cache_packages_e149b34141797f1bdf7181e56e30667a353ec3e85b0e7585c78692f24071ee73c11dc3b64aa3dba401bcb276dd83e5ec7b8a5179f47df2182316020c088fd484_package_v4_classic_schemas_js:42480")
                        _stmt_stack[-1].append(value_21)
                        value_22 = _Cell("transform")
                        _stmt_stack[-1].append(value_22)
                        value_23 = _Cell(1.0)
                        _stmt_stack[-1].append(value_23)
                        value_24 = _Cell("function transform(fn) {\n    return new ZodTransform({\n        type: \"transform\",\n        transform: fn,\n    });\n}")
                        _stmt_stack[-1].append(value_24)
                        value_25 = _Cell(True)
                        _stmt_stack[-1].append(value_25)
                        value_26 = _Cell(True)
                        _stmt_stack[-1].append(value_26)
                        def value_27():
                            def invoke(argument0, argument1, argument2, argument3):
                                return unit_ee88391c8945.fn____npm_cache_packages_e149b34141797f1bdf_2ffcd81b36(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                            def clone():
                                return value_27()
                            return _Function(unit_ee88391c8945.fn____npm_cache_packages_e149b34141797f1bdf_2ffcd81b36, invoke, clone, state._function_code(unit_ee88391c8945.fn____npm_cache_packages_e149b34141797f1bdf_2ffcd81b36), (state, ))
                        value_28 = _roots.keep(value_27())
                        value_29 = _Cell(value_28)
                        _stmt_stack[-1].append(value_29)
                        value_30 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_a11e3bfdc4(state, value_21, value_22, value_23, value_24, value_25, value_26, value_29)
                        _stmt_stack[-1].append(value_30)
                        value_31 = _Cell(value_30)
                        _stmt_stack[-1].append(value_31)
                        value_32 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                        _stmt_stack[-1].append(value_32)
                        value_33 = _Cell(value_32)
                        _stmt_stack[-1].append(value_33)
                        with _roots.heap.scope_context:
                            try:
                                value_34 = local_t2p_l1533_4e7cc570f9_4.get()
                                value_35 = _Cell(value_34)
                                value_36 = _Vector([value_35], 1)
                                local_t2p_l1534_2f0126af09_36 = _roots.bind(_Cell(value_36))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_38 = _roots.keep(local_t2p_l1534_2f0126af09_36)
                            value_39 = value_38
                        value_40 = _Cell(value_39)
                        _stmt_stack[-1].append(value_40)
                        value_41 = _Cell("transform")
                        _stmt_stack[-1].append(value_41)
                        value_42 = _Cell(True)
                        _stmt_stack[-1].append(value_42)
                        value_43 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_31, value_33, value_40, value_41, value_42)
                        _stmt_stack[-1].append(value_43)
                        value_44 = _Cell(value_43)
                        _stmt_stack[-1].append(value_44)
                        value_45 = _roots.keep(_Vector([value_20, value_44], 2))
                        local_t2p_l1535_5856fc5108_45 = _roots.bind(_Cell(value_45))
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_47 = _roots.keep(local_t2p_l1535_5856fc5108_45)
                    value_48 = value_47
                value_49 = _Cell(value_48)
                _stmt_stack[-1].append(value_49)
                value_50 = _Cell("pipe")
                _stmt_stack[-1].append(value_50)
                value_51 = _Cell(True)
                _stmt_stack[-1].append(value_51)
                value_52 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_16, value_18, value_49, value_50, value_51)
                _stmt_stack[-1].append(value_52)
                _roots.operands[0].append(value_52)
                return value_52
            except (_Return, _Thrown) as _stmt_error:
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
                value_53 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _roots.operands[0].append(value_53)
                return value_53
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_a83b169a6a = False
def fn____npm_cache_packages_e149b34141797f1bdf_a83b169a6a(state, local_t2p_l1536_d8bb7059b9_0, local_t2p_l1537_806582c30e_1, local_t2p_l1538_ad9b9c5e2f_2, local_t2p_l1539_13f4ece946_3):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_a83b169a6a"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_a83b169a6a, unit_c5fed1039dd5
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_a83b169a6a:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_a83b169a6a = True
    with state._heap.frame(state, (local_t2p_l1536_d8bb7059b9_0, local_t2p_l1537_806582c30e_1, local_t2p_l1538_ad9b9c5e2f_2, local_t2p_l1539_13f4ece946_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l1539_13f4ece946_3.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l1536_d8bb7059b9_0.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l1537_806582c30e_1.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l1538_ad9b9c5e2f_2.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = local_t2p_l1539_13f4ece946_3.get()
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(0.0)
                _stmt_stack[-1].append(value_15)
                value_16 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_14, value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = fn____npm_cache_packages_e149b34141797f1bdf_032a09bf3a(state, value_6, value_8, value_10, value_12, value_17)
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_3b29705fd5 = False
def fn____npm_cache_packages_e149b34141797f1bdf_3b29705fd5(state, local_t2p_l1727_5c9ab8bba3_0, local_t2p_l1728_bc9a76fea5_1, local_t2p_l1729_d5fb8267a7_2, local_t2p_l1730_05bb28ad5a_3):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_3b29705fd5"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_3b29705fd5, unit_b340f7e42b41, unit_c5fed1039dd5
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_3b29705fd5:
        from pcc_npm_zod.units.v4.classic.schemas_9c70400467.functions import part_f as unit_b340f7e42b41
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_3b29705fd5 = True
    with state._heap.frame(state, (local_t2p_l1727_5c9ab8bba3_0, local_t2p_l1728_bc9a76fea5_1, local_t2p_l1729_d5fb8267a7_2, local_t2p_l1730_05bb28ad5a_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l1730_05bb28ad5a_3.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l1727_5c9ab8bba3_0.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l1728_bc9a76fea5_1.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l1729_d5fb8267a7_2.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = local_t2p_l1730_05bb28ad5a_3.get()
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(0.0)
                _stmt_stack[-1].append(value_15)
                value_16 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_14, value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = local_t2p_l1730_05bb28ad5a_3.get()
                _stmt_stack[-1].append(value_18)
                value_19 = _Cell(value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(1.0)
                _stmt_stack[-1].append(value_20)
                value_21 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_19, value_20)
                _stmt_stack[-1].append(value_21)
                value_22 = _Cell(value_21)
                _stmt_stack[-1].append(value_22)
                value_23 = unit_b340f7e42b41.fn____npm_cache_packages_e149b34141797f1bdf_e9e29271c3(state, value_6, value_8, value_10, value_12, value_17, value_22)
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_2d47c9500e = False
def fn____npm_cache_packages_e149b34141797f1bdf_2d47c9500e(state, local_t2p_l1744_8831f91762_0, local_t2p_l1745_aac493346b_1) -> None:
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_2d47c9500e"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_2d47c9500e, unit_a28d0c353178, unit_ee88391c8945
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_2d47c9500e:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_npm_zod.units.v4.classic.schemas_9c70400467.functions import part_3 as unit_ee88391c8945
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_2d47c9500e = True
    with state._heap.frame(state, (local_t2p_l1744_8831f91762_0, local_t2p_l1745_aac493346b_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l1745_aac493346b_1.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell(value_3)
                _stmt_stack[-1].append(value_4)
                value_5 = local_t2p_l1744_8831f91762_0.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                def value_7(capture0):
                    def invoke(argument1):
                        return unit_ee88391c8945.fn____npm_cache_packages_e149b34141797f1bdf_369e026090(state, capture0, _Cell(argument1))
                    def clone():
                        value_8 = capture0.get()
                        value_9 = _Cell(value_8)
                        return value_7(value_9)
                    return _Function(unit_ee88391c8945.fn____npm_cache_packages_e149b34141797f1bdf_369e026090, invoke, clone, state._function_code(unit_ee88391c8945.fn____npm_cache_packages_e149b34141797f1bdf_369e026090), (state, capture0,))
                value_10 = _roots.keep(value_7(value_6))
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_4, value_11)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_9e8ee54c1d = False
def fn____npm_cache_packages_e149b34141797f1bdf_9e8ee54c1d(state, local_t2p_l1886_7ac3c057ab_0, local_t2p_l1887_e8d24eeff2_1) -> None:
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_9e8ee54c1d"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_9e8ee54c1d, unit_a28d0c353178, unit_b340f7e42b41
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_9e8ee54c1d:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_npm_zod.units.v4.classic.schemas_9c70400467.functions import part_f as unit_b340f7e42b41
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_9e8ee54c1d = True
    with state._heap.frame(state, (local_t2p_l1886_7ac3c057ab_0, local_t2p_l1887_e8d24eeff2_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l1887_e8d24eeff2_1.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell(value_3)
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell("params_5609")
                _stmt_stack[-1].append(value_5)
                value_6 = local_t2p_l1887_e8d24eeff2_1.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncValue_8697____add93f7c70(state, value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncInitialize_6860___c134219cba(state, value_4, value_5, value_9)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_11 = local_t2p_l1887_e8d24eeff2_1.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = local_t2p_l1886_7ac3c057ab_0.get()
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                def value_15(capture0):
                    def invoke(argument1):
                        return unit_b340f7e42b41.fn____npm_cache_packages_e149b34141797f1bdf_4d13a2e322(state, capture0, _Cell(argument1))
                    def clone():
                        value_16 = capture0.get()
                        value_17 = _Cell(value_16)
                        return value_15(value_17)
                    return _Function(unit_b340f7e42b41.fn____npm_cache_packages_e149b34141797f1bdf_4d13a2e322, invoke, clone, state._function_code(unit_b340f7e42b41.fn____npm_cache_packages_e149b34141797f1bdf_4d13a2e322), (state, capture0,))
                value_18 = _roots.keep(value_15(value_14))
                value_19 = _Cell(value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_12, value_19)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_61d39646fa = False
def fn____npm_cache_packages_e149b34141797f1bdf_61d39646fa(state, local_t2p_l1927_99582d3672_0, local_t2p_l1928_f233828936_1, local_t2p_l1929_4085aa7148_2, local_t2p_l1930_d101fcf8e2_3, local_t2p_l1931_a8be34675c_4, local_t2p_l1932_807f741944_5):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_61d39646fa"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_61d39646fa, unit_5f1acd6a945c, unit_7c32103ba8d2, unit_a3f5c78ce292, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f3e69b8f1871
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_61d39646fa:
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from pcc_npm_zod.units.v4.classic import parse_22b990672e as unit_7c32103ba8d2
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_61d39646fa = True
    with state._heap.frame(state, (local_t2p_l1927_99582d3672_0, local_t2p_l1928_f233828936_1, local_t2p_l1929_4085aa7148_2, local_t2p_l1930_d101fcf8e2_3, local_t2p_l1931_a8be34675c_4, local_t2p_l1932_807f741944_5,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_7 = state.global____npm_cache_packages_e149b34141797f1bdf_86da4499d0.get()
                        _stmt_stack[-1].append(value_7)
                        value_8 = _Cell(value_7)
                        _stmt_stack[-1].append(value_8)
                        value_9 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleGetName_7e1a8f3bbb(state, value_8)
                        _stmt_stack[-1].append(value_9)
                        local_t2p_l1933_0e7d03d5a6_9 = value_9
                        _roots.scopes[-1].append(local_t2p_l1933_0e7d03d5a6_9)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_11 = local_t2p_l1933_0e7d03d5a6_9
                        value_12 = _Cell(value_11)
                        _stmt_stack[-1].append(value_12)
                        value_13 = "safeEncode"
                        value_14 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_13,))
                        _stmt_stack[-1].append(value_14)
                        value_15 = _Cell(value_14)
                        _stmt_stack[-1].append(value_15)
                        value_16 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_12, value_15)
                        _stmt_stack[-1].append(value_16)
                        local_t2p_l1934_a5aa7af499_16 = value_16
                        _roots.scopes[-1].append(local_t2p_l1934_a5aa7af499_16)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_18 = local_t2p_l1933_0e7d03d5a6_9
                        value_19 = _Cell(value_18)
                        _stmt_stack[-1].append(value_19)
                        value_20 = local_t2p_l1934_a5aa7af499_16
                        value_21 = _Cell(value_20)
                        _stmt_stack[-1].append(value_21)
                        value_22 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_19, value_21)
                        _stmt_stack[-1].append(value_22)
                        local_t2p_l1935_873eb7d470_22 = value_22
                        _roots.scopes[-1].append(local_t2p_l1935_873eb7d470_22)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_24 = local_t2p_l1935_873eb7d470_22
                    value_25 = _Cell(value_24)
                    _stmt_stack[-1].append(value_25)
                    value_26 = local_t2p_l1933_0e7d03d5a6_9
                    value_27 = _Cell(value_26)
                    _stmt_stack[-1].append(value_27)
                    value_28 = local_t2p_l1934_a5aa7af499_16
                    value_29 = _Cell(value_28)
                    _stmt_stack[-1].append(value_29)
                    with _roots.heap.scope_context:
                        try:
                            value_30 = local_t2p_l1930_d101fcf8e2_3.get()
                            value_31 = _Cell(value_30)
                            value_32 = local_t2p_l1931_a8be34675c_4.get()
                            value_33 = _Cell(value_32)
                            value_34 = local_t2p_l1932_807f741944_5.get()
                            value_35 = _Cell(value_34)
                            value_36 = _Vector([value_31, value_33, value_35], 3)
                            local_t2p_l1936_768769824c_36 = _roots.bind(_Cell(value_36))
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_38 = _roots.keep(local_t2p_l1936_768769824c_36)
                        value_39 = value_38
                    value_40 = _Cell(value_39)
                    _stmt_stack[-1].append(value_40)
                    value_41 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_25, value_27, value_29, value_40)
                    _stmt_stack[-1].append(value_41)
                    value_42 = value_41
                _roots.operands[0].append(value_42)
                return value_42
            except (_Return, _Thrown) as _stmt_error:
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
                value_43 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _roots.operands[0].append(value_43)
                return value_43
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_1824555876 = False
def fn____npm_cache_packages_e149b34141797f1bdf_1824555876(state, local_t2p_l1941_e81d1b1fb1_0, local_t2p_l1942_30afcc0432_1, local_t2p_l1943_6e28042bce_2, local_t2p_l1944_e286f8afbd_3, local_t2p_l1945_c177fcdab3_4, local_t2p_l1946_3867da3718_5):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_1824555876"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_1824555876, unit_5f1acd6a945c, unit_7c32103ba8d2, unit_a3f5c78ce292, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f3e69b8f1871
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_1824555876:
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from pcc_npm_zod.units.v4.classic import parse_22b990672e as unit_7c32103ba8d2
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_1824555876 = True
    with state._heap.frame(state, (local_t2p_l1941_e81d1b1fb1_0, local_t2p_l1942_30afcc0432_1, local_t2p_l1943_6e28042bce_2, local_t2p_l1944_e286f8afbd_3, local_t2p_l1945_c177fcdab3_4, local_t2p_l1946_3867da3718_5,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_7 = state.global____npm_cache_packages_e149b34141797f1bdf_86da4499d0.get()
                        _stmt_stack[-1].append(value_7)
                        value_8 = _Cell(value_7)
                        _stmt_stack[-1].append(value_8)
                        value_9 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleGetName_7e1a8f3bbb(state, value_8)
                        _stmt_stack[-1].append(value_9)
                        local_t2p_l1947_7d23d56ec0_9 = value_9
                        _roots.scopes[-1].append(local_t2p_l1947_7d23d56ec0_9)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_11 = local_t2p_l1947_7d23d56ec0_9
                        value_12 = _Cell(value_11)
                        _stmt_stack[-1].append(value_12)
                        value_13 = "safeDecode"
                        value_14 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_13,))
                        _stmt_stack[-1].append(value_14)
                        value_15 = _Cell(value_14)
                        _stmt_stack[-1].append(value_15)
                        value_16 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_12, value_15)
                        _stmt_stack[-1].append(value_16)
                        local_t2p_l1948_3a6e1f72a0_16 = value_16
                        _roots.scopes[-1].append(local_t2p_l1948_3a6e1f72a0_16)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_18 = local_t2p_l1947_7d23d56ec0_9
                        value_19 = _Cell(value_18)
                        _stmt_stack[-1].append(value_19)
                        value_20 = local_t2p_l1948_3a6e1f72a0_16
                        value_21 = _Cell(value_20)
                        _stmt_stack[-1].append(value_21)
                        value_22 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_19, value_21)
                        _stmt_stack[-1].append(value_22)
                        local_t2p_l1949_63bca7a4ee_22 = value_22
                        _roots.scopes[-1].append(local_t2p_l1949_63bca7a4ee_22)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_24 = local_t2p_l1949_63bca7a4ee_22
                    value_25 = _Cell(value_24)
                    _stmt_stack[-1].append(value_25)
                    value_26 = local_t2p_l1947_7d23d56ec0_9
                    value_27 = _Cell(value_26)
                    _stmt_stack[-1].append(value_27)
                    value_28 = local_t2p_l1948_3a6e1f72a0_16
                    value_29 = _Cell(value_28)
                    _stmt_stack[-1].append(value_29)
                    with _roots.heap.scope_context:
                        try:
                            value_30 = local_t2p_l1944_e286f8afbd_3.get()
                            value_31 = _Cell(value_30)
                            value_32 = local_t2p_l1945_c177fcdab3_4.get()
                            value_33 = _Cell(value_32)
                            value_34 = local_t2p_l1946_3867da3718_5.get()
                            value_35 = _Cell(value_34)
                            value_36 = _Vector([value_31, value_33, value_35], 3)
                            local_t2p_l1950_d33c759ad1_36 = _roots.bind(_Cell(value_36))
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_38 = _roots.keep(local_t2p_l1950_d33c759ad1_36)
                        value_39 = value_38
                    value_40 = _Cell(value_39)
                    _stmt_stack[-1].append(value_40)
                    value_41 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_25, value_27, value_29, value_40)
                    _stmt_stack[-1].append(value_41)
                    value_42 = value_41
                _roots.operands[0].append(value_42)
                return value_42
            except (_Return, _Thrown) as _stmt_error:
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
                value_43 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _roots.operands[0].append(value_43)
                return value_43
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_f42a6c73d5 = False
def fn____npm_cache_packages_e149b34141797f1bdf_f42a6c73d5(state, local_t2p_l2078_8b5896a18e_0, local_t2p_l2079_8512047026_1, local_t2p_l2080_34b6c3a29c_2, local_t2p_l2081_91e746e817_3):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_f42a6c73d5"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_f42a6c73d5, unit_a0a484c5344e, unit_c5fed1039dd5
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_f42a6c73d5:
        from pcc_npm_zod.units.v4.classic.schemas_9c70400467.functions import part_c as unit_a0a484c5344e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_f42a6c73d5 = True
    with state._heap.frame(state, (local_t2p_l2078_8b5896a18e_0, local_t2p_l2079_8512047026_1, local_t2p_l2080_34b6c3a29c_2, local_t2p_l2081_91e746e817_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l2081_91e746e817_3.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l2078_8b5896a18e_0.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l2079_8512047026_1.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l2081_91e746e817_3.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(0.0)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_12, value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = unit_a0a484c5344e.fn____npm_cache_packages_e149b34141797f1bdf_b729cc036d(state, value_6, value_8, value_10, value_15)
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_15f64d95fc = False
def fn____npm_cache_packages_e149b34141797f1bdf_15f64d95fc(state, local_t2p_l2231_9b2a490b24_0, local_t2p_l2232_404e9e3f0f_1, local_t2p_l2233_2bdeed0a57_2, local_t2p_l2234_5f94661316_3, local_t2p_l2235_c0d4f60c97_4):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_15f64d95fc"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_15f64d95fc, unit_5f1acd6a945c, unit_9afd73769868, unit_a3f5c78ce292, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f3e69b8f1871
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_15f64d95fc:
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from pcc_npm_zod.units.v4.classic import checks_5618dc4382 as unit_9afd73769868
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_15f64d95fc = True
    with state._heap.frame(state, (local_t2p_l2231_9b2a490b24_0, local_t2p_l2232_404e9e3f0f_1, local_t2p_l2233_2bdeed0a57_2, local_t2p_l2234_5f94661316_3, local_t2p_l2235_c0d4f60c97_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    try:
                        value_6 = local_t2p_l2234_5f94661316_3.get()
                        local_t2p_l2236_4678a28fb0_6 = value_6
                        _roots.scopes[-1].append(local_t2p_l2236_4678a28fb0_6)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_8 = local_t2p_l2236_4678a28fb0_6
                        value_9 = _Cell(value_8)
                        _stmt_stack[-1].append(value_9)
                        value_10 = "check"
                        value_11 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_10,))
                        _stmt_stack[-1].append(value_11)
                        value_12 = _Cell(value_11)
                        _stmt_stack[-1].append(value_12)
                        value_13 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_9, value_12)
                        _stmt_stack[-1].append(value_13)
                        local_t2p_l2237_6750f387a5_13 = value_13
                        _roots.scopes[-1].append(local_t2p_l2237_6750f387a5_13)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_15 = local_t2p_l2236_4678a28fb0_6
                        value_16 = _Cell(value_15)
                        _stmt_stack[-1].append(value_16)
                        value_17 = local_t2p_l2237_6750f387a5_13
                        value_18 = _Cell(value_17)
                        _stmt_stack[-1].append(value_18)
                        value_19 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_16, value_18)
                        _stmt_stack[-1].append(value_19)
                        local_t2p_l2238_9b79c57cb6_19 = value_19
                        _roots.scopes[-1].append(local_t2p_l2238_9b79c57cb6_19)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_21 = local_t2p_l2238_9b79c57cb6_19
                    value_22 = _Cell(value_21)
                    _stmt_stack[-1].append(value_22)
                    value_23 = local_t2p_l2236_4678a28fb0_6
                    value_24 = _Cell(value_23)
                    _stmt_stack[-1].append(value_24)
                    value_25 = local_t2p_l2237_6750f387a5_13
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
                                    local_t2p_l2239_37526dad64_29 = value_29
                                    _roots.scopes[-1].append(local_t2p_l2239_37526dad64_29)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_31 = local_t2p_l2239_37526dad64_29
                                    value_32 = _Cell(value_31)
                                    _stmt_stack[-1].append(value_32)
                                    value_33 = "lowercase"
                                    value_34 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_33,))
                                    _stmt_stack[-1].append(value_34)
                                    value_35 = _Cell(value_34)
                                    _stmt_stack[-1].append(value_35)
                                    value_36 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_32, value_35)
                                    _stmt_stack[-1].append(value_36)
                                    local_t2p_l2240_ef94eb23d6_36 = value_36
                                    _roots.scopes[-1].append(local_t2p_l2240_ef94eb23d6_36)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_38 = local_t2p_l2239_37526dad64_29
                                    value_39 = _Cell(value_38)
                                    _stmt_stack[-1].append(value_39)
                                    value_40 = local_t2p_l2240_ef94eb23d6_36
                                    value_41 = _Cell(value_40)
                                    _stmt_stack[-1].append(value_41)
                                    value_42 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_39, value_41)
                                    _stmt_stack[-1].append(value_42)
                                    local_t2p_l2241_fc2f39dc5b_42 = value_42
                                    _roots.scopes[-1].append(local_t2p_l2241_fc2f39dc5b_42)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_44 = local_t2p_l2241_fc2f39dc5b_42
                                value_45 = _Cell(value_44)
                                _stmt_stack[-1].append(value_45)
                                value_46 = local_t2p_l2239_37526dad64_29
                                value_47 = _Cell(value_46)
                                _stmt_stack[-1].append(value_47)
                                value_48 = local_t2p_l2240_ef94eb23d6_36
                                value_49 = _Cell(value_48)
                                _stmt_stack[-1].append(value_49)
                                with _roots.heap.scope_context:
                                    try:
                                        value_50 = local_t2p_l2235_c0d4f60c97_4.get()
                                        value_51 = _Cell(value_50)
                                        value_52 = _Vector([value_51], 1)
                                        local_t2p_l2242_5801068fa5_52 = _roots.bind(_Cell(value_52))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_54 = _roots.keep(local_t2p_l2242_5801068fa5_52)
                                    value_55 = value_54
                                value_56 = _Cell(value_55)
                                _stmt_stack[-1].append(value_56)
                                value_57 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_45, value_47, value_49, value_56)
                                _stmt_stack[-1].append(value_57)
                                value_58 = value_57
                            value_59 = _Cell(value_58)
                            _stmt_stack[-1].append(value_59)
                            value_60 = _roots.keep(_Vector([value_59], 1))
                            local_t2p_l2243_4c84cda429_60 = _roots.bind(_Cell(value_60))
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_62 = _roots.keep(local_t2p_l2243_4c84cda429_60)
                        value_63 = value_62
                    value_64 = _Cell(value_63)
                    _stmt_stack[-1].append(value_64)
                    value_65 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_22, value_24, value_26, value_64)
                    _stmt_stack[-1].append(value_65)
                    value_66 = value_65
                _roots.operands[0].append(value_66)
                return value_66
            except (_Return, _Thrown) as _stmt_error:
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
                value_67 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _roots.operands[0].append(value_67)
                return value_67
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_2e0e8ab685 = False
def fn____npm_cache_packages_e149b34141797f1bdf_2e0e8ab685(state, local_t2p_l2244_fba5a58686_0, local_t2p_l2245_ae922251fc_1, local_t2p_l2246_14a87b5388_2, local_t2p_l2247_5465214602_3):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_2e0e8ab685"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_2e0e8ab685, unit_c5fed1039dd5
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_2e0e8ab685:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_2e0e8ab685 = True
    with state._heap.frame(state, (local_t2p_l2244_fba5a58686_0, local_t2p_l2245_ae922251fc_1, local_t2p_l2246_14a87b5388_2, local_t2p_l2247_5465214602_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l2247_5465214602_3.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l2244_fba5a58686_0.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l2245_ae922251fc_1.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l2246_14a87b5388_2.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = local_t2p_l2247_5465214602_3.get()
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(0.0)
                _stmt_stack[-1].append(value_15)
                value_16 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_14, value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = fn____npm_cache_packages_e149b34141797f1bdf_15f64d95fc(state, value_6, value_8, value_10, value_12, value_17)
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_f1019aae6c = False
def fn____npm_cache_packages_e149b34141797f1bdf_f1019aae6c(state, local_t2p_l2550_631005aba6_0, local_t2p_l2551_8c75d7a2aa_1, local_t2p_l2552_532de5ce98_2, local_t2p_l2553_eb9a87f8f5_3, local_t2p_l2554_6908a723ec_4):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_f1019aae6c"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_f1019aae6c, unit_00eb3e0eb282, unit_5f1acd6a945c, unit_6b5c5ea96b87, unit_a3f5c78ce292, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f3e69b8f1871, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_f1019aae6c:
        from pcc_npm_zod.units.v4.classic import schemas_9c70400467 as unit_00eb3e0eb282
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from pcc_npm_zod.units.v4.core import index_0c60495e46 as unit_6b5c5ea96b87
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_f1019aae6c = True
    with state._heap.frame(state, (local_t2p_l2550_631005aba6_0, local_t2p_l2551_8c75d7a2aa_1, local_t2p_l2552_532de5ce98_2, local_t2p_l2553_eb9a87f8f5_3, local_t2p_l2554_6908a723ec_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    try:
                        value_6 = local_t2p_l2553_eb9a87f8f5_3.get()
                        local_t2p_l2555_01ba3e12d7_6 = value_6
                        _roots.scopes[-1].append(local_t2p_l2555_01ba3e12d7_6)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_8 = local_t2p_l2555_01ba3e12d7_6
                        value_9 = _Cell(value_8)
                        _stmt_stack[-1].append(value_9)
                        value_10 = "check"
                        value_11 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_10,))
                        _stmt_stack[-1].append(value_11)
                        value_12 = _Cell(value_11)
                        _stmt_stack[-1].append(value_12)
                        value_13 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_9, value_12)
                        _stmt_stack[-1].append(value_13)
                        local_t2p_l2556_2afbeb431a_13 = value_13
                        _roots.scopes[-1].append(local_t2p_l2556_2afbeb431a_13)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_15 = local_t2p_l2555_01ba3e12d7_6
                        value_16 = _Cell(value_15)
                        _stmt_stack[-1].append(value_16)
                        value_17 = local_t2p_l2556_2afbeb431a_13
                        value_18 = _Cell(value_17)
                        _stmt_stack[-1].append(value_18)
                        value_19 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_16, value_18)
                        _stmt_stack[-1].append(value_19)
                        local_t2p_l2557_445ce459ce_19 = value_19
                        _roots.scopes[-1].append(local_t2p_l2557_445ce459ce_19)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_21 = local_t2p_l2557_445ce459ce_19
                    value_22 = _Cell(value_21)
                    _stmt_stack[-1].append(value_22)
                    value_23 = local_t2p_l2555_01ba3e12d7_6
                    value_24 = _Cell(value_23)
                    _stmt_stack[-1].append(value_24)
                    value_25 = local_t2p_l2556_2afbeb431a_13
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
                                    local_t2p_l2558_a8d147778b_29 = value_29
                                    _roots.scopes[-1].append(local_t2p_l2558_a8d147778b_29)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_31 = local_t2p_l2558_a8d147778b_29
                                    value_32 = _Cell(value_31)
                                    _stmt_stack[-1].append(value_32)
                                    value_33 = "_cuid2"
                                    value_34 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_33,))
                                    _stmt_stack[-1].append(value_34)
                                    value_35 = _Cell(value_34)
                                    _stmt_stack[-1].append(value_35)
                                    value_36 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_32, value_35)
                                    _stmt_stack[-1].append(value_36)
                                    local_t2p_l2559_02f5992d46_36 = value_36
                                    _roots.scopes[-1].append(local_t2p_l2559_02f5992d46_36)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_38 = local_t2p_l2558_a8d147778b_29
                                    value_39 = _Cell(value_38)
                                    _stmt_stack[-1].append(value_39)
                                    value_40 = local_t2p_l2559_02f5992d46_36
                                    value_41 = _Cell(value_40)
                                    _stmt_stack[-1].append(value_41)
                                    value_42 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_39, value_41)
                                    _stmt_stack[-1].append(value_42)
                                    local_t2p_l2560_5c25be2b10_42 = value_42
                                    _roots.scopes[-1].append(local_t2p_l2560_5c25be2b10_42)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_44 = local_t2p_l2560_5c25be2b10_42
                                value_45 = _Cell(value_44)
                                _stmt_stack[-1].append(value_45)
                                value_46 = local_t2p_l2558_a8d147778b_29
                                value_47 = _Cell(value_46)
                                _stmt_stack[-1].append(value_47)
                                value_48 = local_t2p_l2559_02f5992d46_36
                                value_49 = _Cell(value_48)
                                _stmt_stack[-1].append(value_49)
                                with _roots.heap.scope_context:
                                    _stmt_stack.append([])
                                    try:
                                        value_50 = state.global____npm_cache_packages_e149b34141797f1bdf_bd7ac80578.get()
                                        _stmt_stack[-1].append(value_50)
                                        value_51 = _Cell(value_50)
                                        _stmt_stack[-1].append(value_51)
                                        value_52 = _Cell("ZodCUID2")
                                        _stmt_stack[-1].append(value_52)
                                        value_53 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_51, value_52)
                                        _stmt_stack[-1].append(value_53)
                                        value_54 = _Cell(value_53)
                                        _stmt_stack[-1].append(value_54)
                                        value_55 = local_t2p_l2554_6908a723ec_4.get()
                                        _stmt_stack[-1].append(value_55)
                                        value_56 = _Cell(value_55)
                                        _stmt_stack[-1].append(value_56)
                                        value_57 = _roots.keep(_Vector([value_54, value_56], 2))
                                        local_t2p_l2561_a57989ca00_57 = _roots.bind(_Cell(value_57))
                                    except (_Return, _Thrown) as _stmt_error:
                                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                            _stmt_stack[-2].append(_stmt_error.value)
                                        raise
                                    finally:
                                        _stmt_stack.pop()
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_59 = _roots.keep(local_t2p_l2561_a57989ca00_57)
                                    value_60 = value_59
                                value_61 = _Cell(value_60)
                                _stmt_stack[-1].append(value_61)
                                value_62 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_45, value_47, value_49, value_61)
                                _stmt_stack[-1].append(value_62)
                                value_63 = value_62
                            value_64 = _Cell(value_63)
                            _stmt_stack[-1].append(value_64)
                            value_65 = _roots.keep(_Vector([value_64], 1))
                            local_t2p_l2562_38437dc815_65 = _roots.bind(_Cell(value_65))
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_67 = _roots.keep(local_t2p_l2562_38437dc815_65)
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_bc9b73808b = False
def fn____npm_cache_packages_e149b34141797f1bdf_bc9b73808b(state, local_t2p_l2584_b154e8de5a_0, local_t2p_l2585_fc2b3daa9a_1, local_t2p_l2586_cf1c9b0c7a_2, local_t2p_l2587_8e0a1c6a47_3, local_t2p_l2588_fa62c119a8_4):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_bc9b73808b"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_bc9b73808b, unit_00eb3e0eb282, unit_5f1acd6a945c, unit_6b5c5ea96b87, unit_a3f5c78ce292, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f3e69b8f1871, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_bc9b73808b:
        from pcc_npm_zod.units.v4.classic import schemas_9c70400467 as unit_00eb3e0eb282
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from pcc_npm_zod.units.v4.core import index_0c60495e46 as unit_6b5c5ea96b87
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_bc9b73808b = True
    with state._heap.frame(state, (local_t2p_l2584_b154e8de5a_0, local_t2p_l2585_fc2b3daa9a_1, local_t2p_l2586_cf1c9b0c7a_2, local_t2p_l2587_8e0a1c6a47_3, local_t2p_l2588_fa62c119a8_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    try:
                        value_6 = local_t2p_l2587_8e0a1c6a47_3.get()
                        local_t2p_l2589_df2f43f6e6_6 = value_6
                        _roots.scopes[-1].append(local_t2p_l2589_df2f43f6e6_6)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_8 = local_t2p_l2589_df2f43f6e6_6
                        value_9 = _Cell(value_8)
                        _stmt_stack[-1].append(value_9)
                        value_10 = "check"
                        value_11 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_10,))
                        _stmt_stack[-1].append(value_11)
                        value_12 = _Cell(value_11)
                        _stmt_stack[-1].append(value_12)
                        value_13 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_9, value_12)
                        _stmt_stack[-1].append(value_13)
                        local_t2p_l2590_bb4a26d32c_13 = value_13
                        _roots.scopes[-1].append(local_t2p_l2590_bb4a26d32c_13)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_15 = local_t2p_l2589_df2f43f6e6_6
                        value_16 = _Cell(value_15)
                        _stmt_stack[-1].append(value_16)
                        value_17 = local_t2p_l2590_bb4a26d32c_13
                        value_18 = _Cell(value_17)
                        _stmt_stack[-1].append(value_18)
                        value_19 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_16, value_18)
                        _stmt_stack[-1].append(value_19)
                        local_t2p_l2591_aaceddaff7_19 = value_19
                        _roots.scopes[-1].append(local_t2p_l2591_aaceddaff7_19)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_21 = local_t2p_l2591_aaceddaff7_19
                    value_22 = _Cell(value_21)
                    _stmt_stack[-1].append(value_22)
                    value_23 = local_t2p_l2589_df2f43f6e6_6
                    value_24 = _Cell(value_23)
                    _stmt_stack[-1].append(value_24)
                    value_25 = local_t2p_l2590_bb4a26d32c_13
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
                                    local_t2p_l2592_7f88551ed6_29 = value_29
                                    _roots.scopes[-1].append(local_t2p_l2592_7f88551ed6_29)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_31 = local_t2p_l2592_7f88551ed6_29
                                    value_32 = _Cell(value_31)
                                    _stmt_stack[-1].append(value_32)
                                    value_33 = "_base64"
                                    value_34 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_33,))
                                    _stmt_stack[-1].append(value_34)
                                    value_35 = _Cell(value_34)
                                    _stmt_stack[-1].append(value_35)
                                    value_36 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_32, value_35)
                                    _stmt_stack[-1].append(value_36)
                                    local_t2p_l2593_ab8eb839e7_36 = value_36
                                    _roots.scopes[-1].append(local_t2p_l2593_ab8eb839e7_36)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_38 = local_t2p_l2592_7f88551ed6_29
                                    value_39 = _Cell(value_38)
                                    _stmt_stack[-1].append(value_39)
                                    value_40 = local_t2p_l2593_ab8eb839e7_36
                                    value_41 = _Cell(value_40)
                                    _stmt_stack[-1].append(value_41)
                                    value_42 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_39, value_41)
                                    _stmt_stack[-1].append(value_42)
                                    local_t2p_l2594_ea5c1a321f_42 = value_42
                                    _roots.scopes[-1].append(local_t2p_l2594_ea5c1a321f_42)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_44 = local_t2p_l2594_ea5c1a321f_42
                                value_45 = _Cell(value_44)
                                _stmt_stack[-1].append(value_45)
                                value_46 = local_t2p_l2592_7f88551ed6_29
                                value_47 = _Cell(value_46)
                                _stmt_stack[-1].append(value_47)
                                value_48 = local_t2p_l2593_ab8eb839e7_36
                                value_49 = _Cell(value_48)
                                _stmt_stack[-1].append(value_49)
                                with _roots.heap.scope_context:
                                    _stmt_stack.append([])
                                    try:
                                        value_50 = state.global____npm_cache_packages_e149b34141797f1bdf_fa19c038b8.get()
                                        _stmt_stack[-1].append(value_50)
                                        value_51 = _Cell(value_50)
                                        _stmt_stack[-1].append(value_51)
                                        value_52 = _Cell("ZodBase64")
                                        _stmt_stack[-1].append(value_52)
                                        value_53 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_51, value_52)
                                        _stmt_stack[-1].append(value_53)
                                        value_54 = _Cell(value_53)
                                        _stmt_stack[-1].append(value_54)
                                        value_55 = local_t2p_l2588_fa62c119a8_4.get()
                                        _stmt_stack[-1].append(value_55)
                                        value_56 = _Cell(value_55)
                                        _stmt_stack[-1].append(value_56)
                                        value_57 = _roots.keep(_Vector([value_54, value_56], 2))
                                        local_t2p_l2595_59b0245e7d_57 = _roots.bind(_Cell(value_57))
                                    except (_Return, _Thrown) as _stmt_error:
                                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                            _stmt_stack[-2].append(_stmt_error.value)
                                        raise
                                    finally:
                                        _stmt_stack.pop()
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_59 = _roots.keep(local_t2p_l2595_59b0245e7d_57)
                                    value_60 = value_59
                                value_61 = _Cell(value_60)
                                _stmt_stack[-1].append(value_61)
                                value_62 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_45, value_47, value_49, value_61)
                                _stmt_stack[-1].append(value_62)
                                value_63 = value_62
                            value_64 = _Cell(value_63)
                            _stmt_stack[-1].append(value_64)
                            value_65 = _roots.keep(_Vector([value_64], 1))
                            local_t2p_l2596_227c040324_65 = _roots.bind(_Cell(value_65))
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_67 = _roots.keep(local_t2p_l2596_227c040324_65)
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_b18edb6dd0 = False
def fn____npm_cache_packages_e149b34141797f1bdf_b18edb6dd0(state, local_t2p_l2784_ded9404392_0, local_t2p_l2785_fac439e9ff_1, local_t2p_l2786_55dffeaa26_2, local_t2p_l2787_f079a6e465_3):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_b18edb6dd0"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_b18edb6dd0, unit_8370d0d48394, unit_c5fed1039dd5
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_b18edb6dd0:
        from pcc_npm_zod.units.v4.classic.schemas_9c70400467.functions import part_5 as unit_8370d0d48394
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_b18edb6dd0 = True
    with state._heap.frame(state, (local_t2p_l2784_ded9404392_0, local_t2p_l2785_fac439e9ff_1, local_t2p_l2786_55dffeaa26_2, local_t2p_l2787_f079a6e465_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l2787_f079a6e465_3.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l2784_ded9404392_0.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l2785_fac439e9ff_1.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l2786_55dffeaa26_2.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = local_t2p_l2787_f079a6e465_3.get()
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(0.0)
                _stmt_stack[-1].append(value_15)
                value_16 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_14, value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = unit_8370d0d48394.fn____npm_cache_packages_e149b34141797f1bdf_07578001b7(state, value_6, value_8, value_10, value_12, value_17)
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_9409c53bfd = False
def fn____npm_cache_packages_e149b34141797f1bdf_9409c53bfd(state, local_t2p_l3209_b4a043f9b4_0, local_t2p_l3210_afda40da82_1, local_t2p_l3211_90eb69b7e1_2, local_t2p_l3212_dd6f0d125a_3):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_9409c53bfd"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_9409c53bfd, unit_a35211fef9ef, unit_c5fed1039dd5
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_9409c53bfd:
        from pcc_npm_zod.units.v4.classic.schemas_9c70400467.functions import part_9 as unit_a35211fef9ef
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_9409c53bfd = True
    with state._heap.frame(state, (local_t2p_l3209_b4a043f9b4_0, local_t2p_l3210_afda40da82_1, local_t2p_l3211_90eb69b7e1_2, local_t2p_l3212_dd6f0d125a_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l3212_dd6f0d125a_3.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l3209_b4a043f9b4_0.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l3210_afda40da82_1.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l3212_dd6f0d125a_3.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(0.0)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_12, value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = local_t2p_l3212_dd6f0d125a_3.get()
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(1.0)
                _stmt_stack[-1].append(value_18)
                value_19 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_17, value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = unit_a35211fef9ef.fn____npm_cache_packages_e149b34141797f1bdf_83d938025c(state, value_6, value_8, value_10, value_15, value_20)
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_dc4680c7ff = False
def fn____npm_cache_packages_e149b34141797f1bdf_dc4680c7ff(state, local_t2p_l3450_4d56c8ac06_0, local_t2p_l3451_d935fdf43f_1, local_t2p_l3452_c8393e8ce0_2, local_t2p_l3453_36e3b45c01_3, local_t2p_l3454_e1ee2b0f22_4, local_t2p_l3455_4a2a5aa69a_5):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_dc4680c7ff"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_dc4680c7ff, unit_5f1acd6a945c, unit_9afd73769868, unit_a3f5c78ce292, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f3e69b8f1871
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_dc4680c7ff:
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from pcc_npm_zod.units.v4.classic import checks_5618dc4382 as unit_9afd73769868
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_dc4680c7ff = True
    with state._heap.frame(state, (local_t2p_l3450_4d56c8ac06_0, local_t2p_l3451_d935fdf43f_1, local_t2p_l3452_c8393e8ce0_2, local_t2p_l3453_36e3b45c01_3, local_t2p_l3454_e1ee2b0f22_4, local_t2p_l3455_4a2a5aa69a_5,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    try:
                        value_7 = local_t2p_l3453_36e3b45c01_3.get()
                        local_t2p_l3456_e2f22c3609_7 = value_7
                        _roots.scopes[-1].append(local_t2p_l3456_e2f22c3609_7)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_9 = local_t2p_l3456_e2f22c3609_7
                        value_10 = _Cell(value_9)
                        _stmt_stack[-1].append(value_10)
                        value_11 = "check"
                        value_12 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_11,))
                        _stmt_stack[-1].append(value_12)
                        value_13 = _Cell(value_12)
                        _stmt_stack[-1].append(value_13)
                        value_14 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_10, value_13)
                        _stmt_stack[-1].append(value_14)
                        local_t2p_l3457_b763ec8194_14 = value_14
                        _roots.scopes[-1].append(local_t2p_l3457_b763ec8194_14)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_16 = local_t2p_l3456_e2f22c3609_7
                        value_17 = _Cell(value_16)
                        _stmt_stack[-1].append(value_17)
                        value_18 = local_t2p_l3457_b763ec8194_14
                        value_19 = _Cell(value_18)
                        _stmt_stack[-1].append(value_19)
                        value_20 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_17, value_19)
                        _stmt_stack[-1].append(value_20)
                        local_t2p_l3458_696b705923_20 = value_20
                        _roots.scopes[-1].append(local_t2p_l3458_696b705923_20)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_22 = local_t2p_l3458_696b705923_20
                    value_23 = _Cell(value_22)
                    _stmt_stack[-1].append(value_23)
                    value_24 = local_t2p_l3456_e2f22c3609_7
                    value_25 = _Cell(value_24)
                    _stmt_stack[-1].append(value_25)
                    value_26 = local_t2p_l3457_b763ec8194_14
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
                                    local_t2p_l3459_74a0134125_30 = value_30
                                    _roots.scopes[-1].append(local_t2p_l3459_74a0134125_30)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_32 = local_t2p_l3459_74a0134125_30
                                    value_33 = _Cell(value_32)
                                    _stmt_stack[-1].append(value_33)
                                    value_34 = "lt"
                                    value_35 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_34,))
                                    _stmt_stack[-1].append(value_35)
                                    value_36 = _Cell(value_35)
                                    _stmt_stack[-1].append(value_36)
                                    value_37 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_33, value_36)
                                    _stmt_stack[-1].append(value_37)
                                    local_t2p_l3460_6f95e04e75_37 = value_37
                                    _roots.scopes[-1].append(local_t2p_l3460_6f95e04e75_37)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_39 = local_t2p_l3459_74a0134125_30
                                    value_40 = _Cell(value_39)
                                    _stmt_stack[-1].append(value_40)
                                    value_41 = local_t2p_l3460_6f95e04e75_37
                                    value_42 = _Cell(value_41)
                                    _stmt_stack[-1].append(value_42)
                                    value_43 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_40, value_42)
                                    _stmt_stack[-1].append(value_43)
                                    local_t2p_l3461_0318d228cb_43 = value_43
                                    _roots.scopes[-1].append(local_t2p_l3461_0318d228cb_43)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_45 = local_t2p_l3461_0318d228cb_43
                                value_46 = _Cell(value_45)
                                _stmt_stack[-1].append(value_46)
                                value_47 = local_t2p_l3459_74a0134125_30
                                value_48 = _Cell(value_47)
                                _stmt_stack[-1].append(value_48)
                                value_49 = local_t2p_l3460_6f95e04e75_37
                                value_50 = _Cell(value_49)
                                _stmt_stack[-1].append(value_50)
                                with _roots.heap.scope_context:
                                    try:
                                        value_51 = local_t2p_l3454_e1ee2b0f22_4.get()
                                        value_52 = _Cell(value_51)
                                        value_53 = local_t2p_l3455_4a2a5aa69a_5.get()
                                        value_54 = _Cell(value_53)
                                        value_55 = _Vector([value_52, value_54], 2)
                                        local_t2p_l3462_c8c926eca0_55 = _roots.bind(_Cell(value_55))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_57 = _roots.keep(local_t2p_l3462_c8c926eca0_55)
                                    value_58 = value_57
                                value_59 = _Cell(value_58)
                                _stmt_stack[-1].append(value_59)
                                value_60 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_46, value_48, value_50, value_59)
                                _stmt_stack[-1].append(value_60)
                                value_61 = value_60
                            value_62 = _Cell(value_61)
                            _stmt_stack[-1].append(value_62)
                            value_63 = _roots.keep(_Vector([value_62], 1))
                            local_t2p_l3463_1e9ec76b6c_63 = _roots.bind(_Cell(value_63))
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_65 = _roots.keep(local_t2p_l3463_1e9ec76b6c_63)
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_55bf633d0a = False
def fn____npm_cache_packages_e149b34141797f1bdf_55bf633d0a(state, local_t2p_l3826_5c914413ce_0, local_t2p_l3827_ad535620fe_1, local_t2p_l3828_e5aa75ccfc_2, local_t2p_l3829_357f39158a_3):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_55bf633d0a"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_55bf633d0a, unit_c5fed1039dd5, unit_e53d153a4575
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_55bf633d0a:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_npm_zod.units.v4.classic.schemas_9c70400467.functions import part_b as unit_e53d153a4575
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_55bf633d0a = True
    with state._heap.frame(state, (local_t2p_l3826_5c914413ce_0, local_t2p_l3827_ad535620fe_1, local_t2p_l3828_e5aa75ccfc_2, local_t2p_l3829_357f39158a_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l3829_357f39158a_3.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l3826_5c914413ce_0.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l3827_ad535620fe_1.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l3828_e5aa75ccfc_2.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = local_t2p_l3829_357f39158a_3.get()
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(0.0)
                _stmt_stack[-1].append(value_15)
                value_16 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_14, value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = local_t2p_l3829_357f39158a_3.get()
                _stmt_stack[-1].append(value_18)
                value_19 = _Cell(value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(1.0)
                _stmt_stack[-1].append(value_20)
                value_21 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_19, value_20)
                _stmt_stack[-1].append(value_21)
                value_22 = _Cell(value_21)
                _stmt_stack[-1].append(value_22)
                value_23 = unit_e53d153a4575.fn____npm_cache_packages_e149b34141797f1bdf_6c0ccd3219(state, value_6, value_8, value_10, value_12, value_17, value_22)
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_4334040bee = False
def fn____npm_cache_packages_e149b34141797f1bdf_4334040bee(state, local_t2p_l4297_842e97df38_0, local_t2p_l4298_4e0839c57d_1, local_t2p_l4299_c7f88130e9_2, local_t2p_l4300_0890868588_3, local_t2p_l4301_41b7b18b3e_4):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_4334040bee"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_4334040bee, unit_00eb3e0eb282, unit_0afbff367454, unit_2e7fff15e28b, unit_4d89f1d7a209, unit_5f1acd6a945c, unit_6b5c5ea96b87, unit_7b3fe7ddb961, unit_828088ed5a09, unit_a3f5c78ce292, unit_ac73ed8aef22, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f3e69b8f1871, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_4334040bee:
        from pcc_npm_zod.units.v4.classic import schemas_9c70400467 as unit_00eb3e0eb282
        from pcc_npm_zod.units.v4.classic.schemas_9c70400467.functions import part_4 as unit_0afbff367454
        from pcc_npm_zod.units.v4.classic.schemas_9c70400467.functions import part_8 as unit_2e7fff15e28b
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from pcc_npm_zod.units.v4.core import index_0c60495e46 as unit_6b5c5ea96b87
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_npm_zod.units.v4.classic.schemas_9c70400467.functions import part_d as unit_828088ed5a09
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_4334040bee = True
    with state._heap.frame(state, (local_t2p_l4297_842e97df38_0, local_t2p_l4298_4e0839c57d_1, local_t2p_l4299_c7f88130e9_2, local_t2p_l4300_0890868588_3, local_t2p_l4301_41b7b18b3e_4,)) as _roots:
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
                        value_10 = _Cell("$ZodDate")
                        _stmt_stack[-1].append(value_10)
                        value_11 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_9, value_10)
                        _stmt_stack[-1].append(value_11)
                        local_t2p_l4302_b83e4fafd0_11 = value_11
                        _roots.scopes[-1].append(local_t2p_l4302_b83e4fafd0_11)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_13 = local_t2p_l4302_b83e4fafd0_11
                        value_14 = _Cell(value_13)
                        _stmt_stack[-1].append(value_14)
                        value_15 = "init"
                        value_16 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_15,))
                        _stmt_stack[-1].append(value_16)
                        value_17 = _Cell(value_16)
                        _stmt_stack[-1].append(value_17)
                        value_18 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_14, value_17)
                        _stmt_stack[-1].append(value_18)
                        local_t2p_l4303_c00054f792_18 = value_18
                        _roots.scopes[-1].append(local_t2p_l4303_c00054f792_18)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_20 = local_t2p_l4302_b83e4fafd0_11
                        value_21 = _Cell(value_20)
                        _stmt_stack[-1].append(value_21)
                        value_22 = local_t2p_l4303_c00054f792_18
                        value_23 = _Cell(value_22)
                        _stmt_stack[-1].append(value_23)
                        value_24 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_21, value_23)
                        _stmt_stack[-1].append(value_24)
                        local_t2p_l4304_86f08bc0e3_24 = value_24
                        _roots.scopes[-1].append(local_t2p_l4304_86f08bc0e3_24)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_26 = local_t2p_l4304_86f08bc0e3_24
                    value_27 = _Cell(value_26)
                    _stmt_stack[-1].append(value_27)
                    value_28 = local_t2p_l4302_b83e4fafd0_11
                    value_29 = _Cell(value_28)
                    _stmt_stack[-1].append(value_29)
                    value_30 = local_t2p_l4303_c00054f792_18
                    value_31 = _Cell(value_30)
                    _stmt_stack[-1].append(value_31)
                    with _roots.heap.scope_context:
                        try:
                            value_32 = local_t2p_l4300_0890868588_3.get()
                            value_33 = _Cell(value_32)
                            value_34 = local_t2p_l4301_41b7b18b3e_4.get()
                            value_35 = _Cell(value_34)
                            value_36 = _Vector([value_33, value_35], 2)
                            local_t2p_l4305_3b4d08c942_36 = _roots.bind(_Cell(value_36))
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_38 = _roots.keep(local_t2p_l4305_3b4d08c942_36)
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
                        local_t2p_l4306_2a80341208_46 = value_46
                        _roots.scopes[-1].append(local_t2p_l4306_2a80341208_46)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_48 = local_t2p_l4306_2a80341208_46
                        value_49 = _Cell(value_48)
                        _stmt_stack[-1].append(value_49)
                        value_50 = "init"
                        value_51 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_50,))
                        _stmt_stack[-1].append(value_51)
                        value_52 = _Cell(value_51)
                        _stmt_stack[-1].append(value_52)
                        value_53 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_49, value_52)
                        _stmt_stack[-1].append(value_53)
                        local_t2p_l4307_437e88982c_53 = value_53
                        _roots.scopes[-1].append(local_t2p_l4307_437e88982c_53)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_55 = local_t2p_l4306_2a80341208_46
                        value_56 = _Cell(value_55)
                        _stmt_stack[-1].append(value_56)
                        value_57 = local_t2p_l4307_437e88982c_53
                        value_58 = _Cell(value_57)
                        _stmt_stack[-1].append(value_58)
                        value_59 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_56, value_58)
                        _stmt_stack[-1].append(value_59)
                        local_t2p_l4308_d3d6beabab_59 = value_59
                        _roots.scopes[-1].append(local_t2p_l4308_d3d6beabab_59)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_61 = local_t2p_l4308_d3d6beabab_59
                    value_62 = _Cell(value_61)
                    _stmt_stack[-1].append(value_62)
                    value_63 = local_t2p_l4306_2a80341208_46
                    value_64 = _Cell(value_63)
                    _stmt_stack[-1].append(value_64)
                    value_65 = local_t2p_l4307_437e88982c_53
                    value_66 = _Cell(value_65)
                    _stmt_stack[-1].append(value_66)
                    with _roots.heap.scope_context:
                        try:
                            value_67 = local_t2p_l4300_0890868588_3.get()
                            value_68 = _Cell(value_67)
                            value_69 = local_t2p_l4301_41b7b18b3e_4.get()
                            value_70 = _Cell(value_69)
                            value_71 = _Vector([value_68, value_70], 2)
                            local_t2p_l4309_e1aa11c7e6_71 = _roots.bind(_Cell(value_71))
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_73 = _roots.keep(local_t2p_l4309_e1aa11c7e6_71)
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
                        value_78 = local_t2p_l4300_0890868588_3.get()
                        _stmt_stack[-1].append(value_78)
                        value_79 = _Cell(value_78)
                        _stmt_stack[-1].append(value_79)
                        value_80 = _Cell("_zod")
                        _stmt_stack[-1].append(value_80)
                        value_81 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_79, value_80)
                        _stmt_stack[-1].append(value_81)
                        local_t2p_l4310_dac793c51a_81 = value_81
                        _roots.scopes[-1].append(local_t2p_l4310_dac793c51a_81)
                    except (_Return, _Thrown) as _stmt_error:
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
                        local_t2p_l4311_48b617a487_84 = value_84
                        _roots.scopes[-1].append(local_t2p_l4311_48b617a487_84)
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
                            value_88 = _Cell("(ctx, json, params) => processors.dateProcessor(inst, ctx, json, params)")
                            _stmt_stack[-1].append(value_88)
                            value_89 = _Cell(False)
                            _stmt_stack[-1].append(value_89)
                            value_90 = _Cell(True)
                            _stmt_stack[-1].append(value_90)
                            value_91 = local_t2p_l4300_0890868588_3.get()
                            _stmt_stack[-1].append(value_91)
                            value_92 = _Cell(value_91)
                            _stmt_stack[-1].append(value_92)
                            def value_93(capture0):
                                def invoke(argument1, argument2, argument3, argument4):
                                    return unit_2e7fff15e28b.fn____npm_cache_packages_e149b34141797f1bdf_0feb0662a4(state, capture0, _Cell(argument1), _Cell(argument2), _Cell(argument3), _Cell(argument4))
                                def clone():
                                    value_94 = capture0.get()
                                    value_95 = _storage._copy_e18b50ad06c684(value_94, True)
                                    value_96 = _Cell(value_95)
                                    return value_93(value_96)
                                return _Function(unit_2e7fff15e28b.fn____npm_cache_packages_e149b34141797f1bdf_0feb0662a4, invoke, clone, state._function_code(unit_2e7fff15e28b.fn____npm_cache_packages_e149b34141797f1bdf_0feb0662a4), (state, capture0,))
                            value_97 = _roots.keep(value_93(value_92))
                            value_98 = _Cell(value_97)
                            _stmt_stack[-1].append(value_98)
                            value_99 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSourceCallable_69742____9385e20999(state, value_86, value_87, value_88, value_89, value_90, value_98)
                            _stmt_stack[-1].append(value_99)
                            local_t2p_l4312_a46070ef31_99 = value_99
                            _roots.scopes[-1].append(local_t2p_l4312_a46070ef31_99)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_101 = local_t2p_l4310_dac793c51a_81
                            value_102 = _Cell(value_101)
                            _stmt_stack[-1].append(value_102)
                            value_103 = local_t2p_l4311_48b617a487_84
                            value_104 = _Cell(value_103)
                            _stmt_stack[-1].append(value_104)
                            value_105 = local_t2p_l4312_a46070ef31_99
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
                        value_109 = local_t2p_l4312_a46070ef31_99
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
                        value_112 = local_t2p_l4300_0890868588_3.get()
                        local_t2p_l4313_6f09dfef19_112 = value_112
                        _roots.scopes[-1].append(local_t2p_l4313_6f09dfef19_112)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    try:
                        value_114 = "min"
                        value_115 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_114,))
                        local_t2p_l4314_d9cd71c613_115 = value_115
                        _roots.scopes[-1].append(local_t2p_l4314_d9cd71c613_115)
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
                            value_118 = _Cell(2.0)
                            _stmt_stack[-1].append(value_118)
                            value_119 = _Cell("(value, params) => inst.check(checks.gte(value, params))")
                            _stmt_stack[-1].append(value_119)
                            value_120 = _Cell(False)
                            _stmt_stack[-1].append(value_120)
                            value_121 = _Cell(True)
                            _stmt_stack[-1].append(value_121)
                            value_122 = local_t2p_l4300_0890868588_3.get()
                            _stmt_stack[-1].append(value_122)
                            value_123 = _Cell(value_122)
                            _stmt_stack[-1].append(value_123)
                            def value_124(capture0):
                                def invoke(argument1, argument2, argument3, argument4):
                                    return unit_0afbff367454.fn____npm_cache_packages_e149b34141797f1bdf_b64dd0800f(state, capture0, _Cell(argument1), _Cell(argument2), _Cell(argument3), _Cell(argument4))
                                def clone():
                                    value_125 = capture0.get()
                                    value_126 = _storage._copy_e18b50ad06c684(value_125, True)
                                    value_127 = _Cell(value_126)
                                    return value_124(value_127)
                                return _Function(unit_0afbff367454.fn____npm_cache_packages_e149b34141797f1bdf_b64dd0800f, invoke, clone, state._function_code(unit_0afbff367454.fn____npm_cache_packages_e149b34141797f1bdf_b64dd0800f), (state, capture0,))
                            value_128 = _roots.keep(value_124(value_123))
                            value_129 = _Cell(value_128)
                            _stmt_stack[-1].append(value_129)
                            value_130 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSourceCallable_69742____9385e20999(state, value_117, value_118, value_119, value_120, value_121, value_129)
                            _stmt_stack[-1].append(value_130)
                            local_t2p_l4315_95ac4f011e_130 = value_130
                            _roots.scopes[-1].append(local_t2p_l4315_95ac4f011e_130)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_132 = local_t2p_l4313_6f09dfef19_112
                            value_133 = _Cell(value_132)
                            _stmt_stack[-1].append(value_133)
                            value_134 = local_t2p_l4314_d9cd71c613_115
                            value_135 = _Cell(value_134)
                            _stmt_stack[-1].append(value_135)
                            value_136 = local_t2p_l4315_95ac4f011e_130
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
                        value_140 = local_t2p_l4315_95ac4f011e_130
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
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    try:
                        value_143 = local_t2p_l4300_0890868588_3.get()
                        local_t2p_l4316_7ef57c711d_143 = value_143
                        _roots.scopes[-1].append(local_t2p_l4316_7ef57c711d_143)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    try:
                        value_145 = "max"
                        value_146 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_145,))
                        local_t2p_l4317_66468745b5_146 = value_146
                        _roots.scopes[-1].append(local_t2p_l4317_66468745b5_146)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_148 = _Cell("")
                            _stmt_stack[-1].append(value_148)
                            value_149 = _Cell(2.0)
                            _stmt_stack[-1].append(value_149)
                            value_150 = _Cell("(value, params) => inst.check(checks.lte(value, params))")
                            _stmt_stack[-1].append(value_150)
                            value_151 = _Cell(False)
                            _stmt_stack[-1].append(value_151)
                            value_152 = _Cell(True)
                            _stmt_stack[-1].append(value_152)
                            value_153 = local_t2p_l4300_0890868588_3.get()
                            _stmt_stack[-1].append(value_153)
                            value_154 = _Cell(value_153)
                            _stmt_stack[-1].append(value_154)
                            def value_155(capture0):
                                def invoke(argument1, argument2, argument3, argument4):
                                    return unit_828088ed5a09.fn____npm_cache_packages_e149b34141797f1bdf_b4590e6a87(state, capture0, _Cell(argument1), _Cell(argument2), _Cell(argument3), _Cell(argument4))
                                def clone():
                                    value_156 = capture0.get()
                                    value_157 = _storage._copy_e18b50ad06c684(value_156, True)
                                    value_158 = _Cell(value_157)
                                    return value_155(value_158)
                                return _Function(unit_828088ed5a09.fn____npm_cache_packages_e149b34141797f1bdf_b4590e6a87, invoke, clone, state._function_code(unit_828088ed5a09.fn____npm_cache_packages_e149b34141797f1bdf_b4590e6a87), (state, capture0,))
                            value_159 = _roots.keep(value_155(value_154))
                            value_160 = _Cell(value_159)
                            _stmt_stack[-1].append(value_160)
                            value_161 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSourceCallable_69742____9385e20999(state, value_148, value_149, value_150, value_151, value_152, value_160)
                            _stmt_stack[-1].append(value_161)
                            local_t2p_l4318_9d92ce6339_161 = value_161
                            _roots.scopes[-1].append(local_t2p_l4318_9d92ce6339_161)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_163 = local_t2p_l4316_7ef57c711d_143
                            value_164 = _Cell(value_163)
                            _stmt_stack[-1].append(value_164)
                            value_165 = local_t2p_l4317_66468745b5_146
                            value_166 = _Cell(value_165)
                            _stmt_stack[-1].append(value_166)
                            value_167 = local_t2p_l4318_9d92ce6339_161
                            value_168 = _Cell(value_167)
                            _stmt_stack[-1].append(value_168)
                            value_169 = _Cell(True)
                            _stmt_stack[-1].append(value_169)
                            value_170 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsSetKeyMode_350822____ffe83925bb(state, value_164, value_166, value_168, value_169)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_171 = local_t2p_l4318_9d92ce6339_161
                        value_172 = value_171
                    value_173 = _roots.keep(value_172)
            except (_Return, _Thrown) as _stmt_error:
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
                value_174 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _roots.operands[0].append(value_174)
                return value_174
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_197b8efa31 = False
def fn____npm_cache_packages_e149b34141797f1bdf_197b8efa31(state, local_t2p_l4349_47820b002c_0, local_t2p_l4350_b24e8bbbd6_1, local_t2p_l4351_a95e97438c_2, local_t2p_l4352_ffaff7ad9d_3):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_197b8efa31"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_197b8efa31, unit_828088ed5a09, unit_c5fed1039dd5
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_197b8efa31:
        from pcc_npm_zod.units.v4.classic.schemas_9c70400467.functions import part_d as unit_828088ed5a09
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_197b8efa31 = True
    with state._heap.frame(state, (local_t2p_l4349_47820b002c_0, local_t2p_l4350_b24e8bbbd6_1, local_t2p_l4351_a95e97438c_2, local_t2p_l4352_ffaff7ad9d_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l4352_ffaff7ad9d_3.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l4349_47820b002c_0.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l4350_b24e8bbbd6_1.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l4352_ffaff7ad9d_3.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(0.0)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_12, value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = unit_828088ed5a09.fn____npm_cache_packages_e149b34141797f1bdf_e47266a816(state, value_6, value_8, value_10, value_15)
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_04918a4476 = False
def fn____npm_cache_packages_e149b34141797f1bdf_04918a4476(state, local_t2p_l4678_70b5caa5af_0, local_t2p_l4679_2a76c0ab7d_1, local_t2p_l4680_cf2c7f071c_2, local_t2p_l4681_207f9b5e4e_3, local_t2p_l4682_93d77bb48a_4):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_04918a4476"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_04918a4476, unit_5f1acd6a945c, unit_6b5c5ea96b87, unit_a3f5c78ce292, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f3e69b8f1871
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_04918a4476:
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from pcc_npm_zod.units.v4.core import index_0c60495e46 as unit_6b5c5ea96b87
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_04918a4476 = True
    with state._heap.frame(state, (local_t2p_l4678_70b5caa5af_0, local_t2p_l4679_2a76c0ab7d_1, local_t2p_l4680_cf2c7f071c_2, local_t2p_l4681_207f9b5e4e_3, local_t2p_l4682_93d77bb48a_4,)) as _roots:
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
                        value_8 = _Cell("util")
                        _stmt_stack[-1].append(value_8)
                        value_9 = _Cell("util")
                        _stmt_stack[-1].append(value_9)
                        value_10 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleReadImp_0de124bd2a(state, value_7, value_8, value_9)
                        _stmt_stack[-1].append(value_10)
                        local_t2p_l4683_7748107a2a_10 = value_10
                        _roots.scopes[-1].append(local_t2p_l4683_7748107a2a_10)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_12 = local_t2p_l4683_7748107a2a_10
                        value_13 = _Cell(value_12)
                        _stmt_stack[-1].append(value_13)
                        value_14 = "pick"
                        value_15 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_14,))
                        _stmt_stack[-1].append(value_15)
                        value_16 = _Cell(value_15)
                        _stmt_stack[-1].append(value_16)
                        value_17 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_13, value_16)
                        _stmt_stack[-1].append(value_17)
                        local_t2p_l4684_7840bd5e32_17 = value_17
                        _roots.scopes[-1].append(local_t2p_l4684_7840bd5e32_17)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_19 = local_t2p_l4683_7748107a2a_10
                        value_20 = _Cell(value_19)
                        _stmt_stack[-1].append(value_20)
                        value_21 = local_t2p_l4684_7840bd5e32_17
                        value_22 = _Cell(value_21)
                        _stmt_stack[-1].append(value_22)
                        value_23 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_20, value_22)
                        _stmt_stack[-1].append(value_23)
                        local_t2p_l4685_312a307a90_23 = value_23
                        _roots.scopes[-1].append(local_t2p_l4685_312a307a90_23)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_25 = local_t2p_l4685_312a307a90_23
                    value_26 = _Cell(value_25)
                    _stmt_stack[-1].append(value_26)
                    value_27 = local_t2p_l4683_7748107a2a_10
                    value_28 = _Cell(value_27)
                    _stmt_stack[-1].append(value_28)
                    value_29 = local_t2p_l4684_7840bd5e32_17
                    value_30 = _Cell(value_29)
                    _stmt_stack[-1].append(value_30)
                    with _roots.heap.scope_context:
                        try:
                            value_31 = local_t2p_l4681_207f9b5e4e_3.get()
                            value_32 = _Cell(value_31)
                            value_33 = local_t2p_l4682_93d77bb48a_4.get()
                            value_34 = _Cell(value_33)
                            value_35 = _Vector([value_32, value_34], 2)
                            local_t2p_l4686_cc15001dfb_35 = _roots.bind(_Cell(value_35))
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_37 = _roots.keep(local_t2p_l4686_cc15001dfb_35)
                        value_38 = value_37
                    value_39 = _Cell(value_38)
                    _stmt_stack[-1].append(value_39)
                    value_40 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_26, value_28, value_30, value_39)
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_b088a528d1 = False
def fn____npm_cache_packages_e149b34141797f1bdf_b088a528d1(state, local_t2p_l4739_af941952d0_0, local_t2p_l4740_3d84062337_1, local_t2p_l4741_d1f910d251_2, local_t2p_l4742_57f4cab4ff_3):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_b088a528d1"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_b088a528d1, unit_b340f7e42b41, unit_de618a50001c
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_b088a528d1:
        from pcc_npm_zod.units.v4.classic.schemas_9c70400467.functions import part_f as unit_b340f7e42b41
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_b088a528d1 = True
    with state._heap.frame(state, (local_t2p_l4739_af941952d0_0, local_t2p_l4740_3d84062337_1, local_t2p_l4741_d1f910d251_2, local_t2p_l4742_57f4cab4ff_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l4742_57f4cab4ff_3.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l4739_af941952d0_0.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l4740_3d84062337_1.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l4741_d1f910d251_2.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = local_t2p_l4742_57f4cab4ff_3.get()
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(0.0)
                _stmt_stack[-1].append(value_15)
                value_16 = unit_de618a50001c.fn_t2p_rt_core_ts_jsArgsFrom_102063____f77b86cb42(state, value_14, value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = unit_b340f7e42b41.fn____npm_cache_packages_e149b34141797f1bdf_e66ebf6bbf(state, value_6, value_8, value_10, value_12, value_17)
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_a8133659d3 = False
def fn____npm_cache_packages_e149b34141797f1bdf_a8133659d3(state, local_t2p_l4874_9c559fd729_0, local_t2p_l4875_e2b7bce7f6_1, local_t2p_l4876_0a4aa37e51_2, local_t2p_l4877_a223293d71_3, local_t2p_l4878_053f4a50ce_4, local_t2p_l4879_23018b4869_5, local_t2p_l4880_d467fd5f5f_6):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_a8133659d3"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_a8133659d3, unit_0ff292b212bb, unit_5f1acd6a945c, unit_a3f5c78ce292, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f3e69b8f1871
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_a8133659d3:
        from pcc_npm_zod.units.v4.core import json_schema_processors_4f9652e92f as unit_0ff292b212bb
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_a8133659d3 = True
    with state._heap.frame(state, (local_t2p_l4874_9c559fd729_0, local_t2p_l4875_e2b7bce7f6_1, local_t2p_l4876_0a4aa37e51_2, local_t2p_l4877_a223293d71_3, local_t2p_l4878_053f4a50ce_4, local_t2p_l4879_23018b4869_5, local_t2p_l4880_d467fd5f5f_6,)) as _roots:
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
                        local_t2p_l4881_d323ad1819_10 = value_10
                        _roots.scopes[-1].append(local_t2p_l4881_d323ad1819_10)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_12 = local_t2p_l4881_d323ad1819_10
                        value_13 = _Cell(value_12)
                        _stmt_stack[-1].append(value_13)
                        value_14 = "tupleProcessor"
                        value_15 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_14,))
                        _stmt_stack[-1].append(value_15)
                        value_16 = _Cell(value_15)
                        _stmt_stack[-1].append(value_16)
                        value_17 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_13, value_16)
                        _stmt_stack[-1].append(value_17)
                        local_t2p_l4882_e9863786b3_17 = value_17
                        _roots.scopes[-1].append(local_t2p_l4882_e9863786b3_17)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_19 = local_t2p_l4881_d323ad1819_10
                        value_20 = _Cell(value_19)
                        _stmt_stack[-1].append(value_20)
                        value_21 = local_t2p_l4882_e9863786b3_17
                        value_22 = _Cell(value_21)
                        _stmt_stack[-1].append(value_22)
                        value_23 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_20, value_22)
                        _stmt_stack[-1].append(value_23)
                        local_t2p_l4883_0c3862572f_23 = value_23
                        _roots.scopes[-1].append(local_t2p_l4883_0c3862572f_23)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_25 = local_t2p_l4883_0c3862572f_23
                    value_26 = _Cell(value_25)
                    _stmt_stack[-1].append(value_26)
                    value_27 = local_t2p_l4881_d323ad1819_10
                    value_28 = _Cell(value_27)
                    _stmt_stack[-1].append(value_28)
                    value_29 = local_t2p_l4882_e9863786b3_17
                    value_30 = _Cell(value_29)
                    _stmt_stack[-1].append(value_30)
                    with _roots.heap.scope_context:
                        try:
                            value_31 = local_t2p_l4874_9c559fd729_0.get()
                            value_32 = _Cell(value_31)
                            value_33 = local_t2p_l4878_053f4a50ce_4.get()
                            value_34 = _Cell(value_33)
                            value_35 = local_t2p_l4879_23018b4869_5.get()
                            value_36 = _Cell(value_35)
                            value_37 = local_t2p_l4880_d467fd5f5f_6.get()
                            value_38 = _Cell(value_37)
                            value_39 = _Vector([value_32, value_34, value_36, value_38], 4)
                            local_t2p_l4884_27153daa53_39 = _roots.bind(_Cell(value_39))
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_41 = _roots.keep(local_t2p_l4884_27153daa53_39)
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_1f9cd721e6 = False
def fn____npm_cache_packages_e149b34141797f1bdf_1f9cd721e6(state, local_t2p_l4885_8d01d64fce_0, local_t2p_l4886_e07747d034_1, local_t2p_l4887_27d478ec9a_2, local_t2p_l4888_7ca8987f92_3, local_t2p_l4889_63405aa59b_4):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_1f9cd721e6"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_1f9cd721e6, unit_c5fed1039dd5
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_1f9cd721e6:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_1f9cd721e6 = True
    with state._heap.frame(state, (local_t2p_l4885_8d01d64fce_0, local_t2p_l4886_e07747d034_1, local_t2p_l4887_27d478ec9a_2, local_t2p_l4888_7ca8987f92_3, local_t2p_l4889_63405aa59b_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_6 = local_t2p_l4885_8d01d64fce_0.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = local_t2p_l4889_63405aa59b_4.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = local_t2p_l4886_e07747d034_1.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = local_t2p_l4887_27d478ec9a_2.get()
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = local_t2p_l4889_63405aa59b_4.get()
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(0.0)
                _stmt_stack[-1].append(value_16)
                value_17 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_15, value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = local_t2p_l4889_63405aa59b_4.get()
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell(1.0)
                _stmt_stack[-1].append(value_21)
                value_22 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_20, value_21)
                _stmt_stack[-1].append(value_22)
                value_23 = _Cell(value_22)
                _stmt_stack[-1].append(value_23)
                value_24 = local_t2p_l4889_63405aa59b_4.get()
                _stmt_stack[-1].append(value_24)
                value_25 = _Cell(value_24)
                _stmt_stack[-1].append(value_25)
                value_26 = _Cell(2.0)
                _stmt_stack[-1].append(value_26)
                value_27 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_25, value_26)
                _stmt_stack[-1].append(value_27)
                value_28 = _Cell(value_27)
                _stmt_stack[-1].append(value_28)
                value_29 = fn____npm_cache_packages_e149b34141797f1bdf_a8133659d3(state, value_7, value_9, value_11, value_13, value_18, value_23, value_28)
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_acb733a0bc = False
def fn____npm_cache_packages_e149b34141797f1bdf_acb733a0bc(state, local_t2p_l4911_7491c6d8dd_0, local_t2p_l4912_917a45e32a_1, local_t2p_l4913_ab1385467d_2, local_t2p_l4914_f53def28e6_3, local_t2p_l4915_b924f9fb8c_4):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_acb733a0bc"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_acb733a0bc, unit_3d0c4d3b503e, unit_a3f5c78ce292, unit_ac73ed8aef22, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f3e69b8f1871
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_acb733a0bc:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_acb733a0bc = True
    with state._heap.frame(state, (local_t2p_l4911_7491c6d8dd_0, local_t2p_l4912_917a45e32a_1, local_t2p_l4913_ab1385467d_2, local_t2p_l4914_f53def28e6_3, local_t2p_l4915_b924f9fb8c_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    try:
                        value_6 = local_t2p_l4914_f53def28e6_3.get()
                        local_t2p_l4916_5739ba14f0_6 = value_6
                        _roots.scopes[-1].append(local_t2p_l4916_5739ba14f0_6)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_8 = local_t2p_l4916_5739ba14f0_6
                        value_9 = _Cell(value_8)
                        _stmt_stack[-1].append(value_9)
                        value_10 = "clone"
                        value_11 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_10,))
                        _stmt_stack[-1].append(value_11)
                        value_12 = _Cell(value_11)
                        _stmt_stack[-1].append(value_12)
                        value_13 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_9, value_12)
                        _stmt_stack[-1].append(value_13)
                        local_t2p_l4917_4b6bc69a6f_13 = value_13
                        _roots.scopes[-1].append(local_t2p_l4917_4b6bc69a6f_13)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_15 = local_t2p_l4916_5739ba14f0_6
                        value_16 = _Cell(value_15)
                        _stmt_stack[-1].append(value_16)
                        value_17 = local_t2p_l4917_4b6bc69a6f_13
                        value_18 = _Cell(value_17)
                        _stmt_stack[-1].append(value_18)
                        value_19 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_16, value_18)
                        _stmt_stack[-1].append(value_19)
                        local_t2p_l4918_7209c12fe7_19 = value_19
                        _roots.scopes[-1].append(local_t2p_l4918_7209c12fe7_19)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_21 = local_t2p_l4918_7209c12fe7_19
                    value_22 = _Cell(value_21)
                    _stmt_stack[-1].append(value_22)
                    value_23 = local_t2p_l4916_5739ba14f0_6
                    value_24 = _Cell(value_23)
                    _stmt_stack[-1].append(value_24)
                    value_25 = local_t2p_l4917_4b6bc69a6f_13
                    value_26 = _Cell(value_25)
                    _stmt_stack[-1].append(value_26)
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    value_27 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsObjectNew_20922____a57459e7b5(state)
                                    _stmt_stack[-1].append(value_27)
                                    local_t2p_l4919_98bdd9a77e_27 = value_27
                                    _roots.scopes[-1].append(local_t2p_l4919_98bdd9a77e_27)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_29 = local_t2p_l4919_98bdd9a77e_27
                                    value_30 = _Cell(value_29)
                                    _stmt_stack[-1].append(value_30)
                                    value_31 = local_t2p_l4914_f53def28e6_3.get()
                                    _stmt_stack[-1].append(value_31)
                                    value_32 = _Cell(value_31)
                                    _stmt_stack[-1].append(value_32)
                                    value_33 = _Cell("_zod")
                                    _stmt_stack[-1].append(value_33)
                                    value_34 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_32, value_33)
                                    _stmt_stack[-1].append(value_34)
                                    value_35 = _Cell(value_34)
                                    _stmt_stack[-1].append(value_35)
                                    value_36 = _Cell("def")
                                    _stmt_stack[-1].append(value_36)
                                    value_37 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_35, value_36)
                                    _stmt_stack[-1].append(value_37)
                                    value_38 = _Cell(value_37)
                                    _stmt_stack[-1].append(value_38)
                                    value_39 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsCopyDataProperties_3927_6916c1250d(state, value_30, value_38)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_40 = local_t2p_l4919_98bdd9a77e_27
                                    value_41 = _Cell(value_40)
                                    _stmt_stack[-1].append(value_41)
                                    value_42 = _Cell("rest")
                                    _stmt_stack[-1].append(value_42)
                                    value_43 = local_t2p_l4915_b924f9fb8c_4.get()
                                    _stmt_stack[-1].append(value_43)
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
                                value_46 = local_t2p_l4919_98bdd9a77e_27
                                value_47 = value_46
                            value_48 = _Cell(value_47)
                            _stmt_stack[-1].append(value_48)
                            value_49 = _roots.keep(_Vector([value_48], 1))
                            local_t2p_l4920_b3bca4ccce_49 = _roots.bind(_Cell(value_49))
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_51 = _roots.keep(local_t2p_l4920_b3bca4ccce_49)
                        value_52 = value_51
                    value_53 = _Cell(value_52)
                    _stmt_stack[-1].append(value_53)
                    value_54 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_22, value_24, value_26, value_53)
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_a1cef812e3 = False
def fn____npm_cache_packages_e149b34141797f1bdf_a1cef812e3(state, local_t2p_l4935_12912bcad8_0, local_t2p_l4936_958a568ca7_1, local_t2p_l4937_4acfc0083f_2, local_t2p_l4938_5862412e80_3):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_a1cef812e3"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_a1cef812e3, unit_3d0c4d3b503e, unit_4d89f1d7a209, unit_978244ecfe9e, unit_9cf40e83cb9a, unit_a28d0c353178, unit_a3f5c78ce292, unit_a5207ceb8459, unit_ac73ed8aef22, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f3e69b8f1871, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_a1cef812e3:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_npm_zod.units.v4.classic.schemas_9c70400467.functions import part_e as unit_a5207ceb8459
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_a1cef812e3 = True
    with state._heap.frame(state, (local_t2p_l4935_12912bcad8_0, local_t2p_l4936_958a568ca7_1, local_t2p_l4937_4acfc0083f_2, local_t2p_l4938_5862412e80_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = _Cell("def")
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(False)
                _stmt_stack[-1].append(value_6)
                value_7 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_5, value_6)
                _stmt_stack[-1].append(value_7)
                local_t2p_l4939_77e7104d5c_7 = value_7
                _roots.scopes[-1].append(local_t2p_l4939_77e7104d5c_7)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_9 = local_t2p_l4939_77e7104d5c_7
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l4938_5862412e80_3.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell("_zod")
                _stmt_stack[-1].append(value_13)
                value_14 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_12, value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell("def")
                _stmt_stack[-1].append(value_16)
                value_17 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_15, value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_10, value_18)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                        value_20 = local_t2p_l4939_77e7104d5c_7
                        value_21 = _Cell(value_20)
                        _stmt_stack[-1].append(value_21)
                        value_22 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_21)
                        _stmt_stack[-1].append(value_22)
                        value_23 = _Cell(value_22)
                        _stmt_stack[-1].append(value_23)
                        value_24 = _Cell("checks")
                        _stmt_stack[-1].append(value_24)
                        value_25 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_23, value_24)
                        _stmt_stack[-1].append(value_25)
                        local_t2p_l4940_213d253ea4_25 = value_25
                        _roots.scopes[-1].append(local_t2p_l4940_213d253ea4_25)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_27 = local_t2p_l4940_213d253ea4_25
                    value_28 = value_27.tag
                    value_29 = value_28 == 0
                    value_30 = value_29
                    if not value_29:
                        value_31 = local_t2p_l4940_213d253ea4_25
                        value_32 = value_31.tag
                        value_33 = value_32 == 1
                        value_30 = value_33
                    if value_30:
                        value_35 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                        _stmt_stack[-1].append(value_35)
                        value_34 = value_35
                    else:
                        value_36 = local_t2p_l4940_213d253ea4_25
                        value_37 = _Cell(value_36)
                        _stmt_stack[-1].append(value_37)
                        value_38 = _Cell("length")
                        _stmt_stack[-1].append(value_38)
                        value_39 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_37, value_38)
                        _stmt_stack[-1].append(value_39)
                        value_34 = value_39
                    value_40 = _roots.keep(value_34)
                value_41 = _Cell(value_40)
                _stmt_stack[-1].append(value_41)
                value_42 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_41)
                if value_42:
                    _stmt_stack.append([])
                    try:
                        value_43 = _Cell("Error")
                        _stmt_stack[-1].append(value_43)
                        value_44 = _Cell(True)
                        _stmt_stack[-1].append(value_44)
                        value_45 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_43, value_44)
                        _stmt_stack[-1].append(value_45)
                        value_46 = _Cell(value_45)
                        _stmt_stack[-1].append(value_46)
                        with _roots.heap.scope_context:
                            try:
                                value_47 = ".partial() cannot be used on tuple schemas containing refinements"
                                value_48 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_47,))
                                value_49 = _Cell(value_48)
                                value_50 = _Vector([value_49], 1)
                                local_t2p_l4941_a524ad737c_50 = _roots.bind(_Cell(value_50))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_52 = _roots.keep(local_t2p_l4941_a524ad737c_50)
                            value_53 = value_52
                        value_54 = _Cell(value_53)
                        _stmt_stack[-1].append(value_54)
                        value_55 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsConstruct_93031____6c343b9dd2(state, value_46, value_54)
                        _stmt_stack[-1].append(value_55)
                        raise _Thrown("_exception_e18b50ad06c684", value_55, True)
                    except (_Return, _Thrown) as _stmt_error:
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
            with _roots.heap.statement_context:
                with _roots.heap.scope_context:
                    try:
                        value_56 = local_t2p_l4938_5862412e80_3.get()
                        local_t2p_l4942_9ea2520437_56 = value_56
                        _roots.scopes[-1].append(local_t2p_l4942_9ea2520437_56)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_58 = local_t2p_l4942_9ea2520437_56
                        value_59 = _Cell(value_58)
                        _stmt_stack[-1].append(value_59)
                        value_60 = "clone"
                        value_61 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_60,))
                        _stmt_stack[-1].append(value_61)
                        value_62 = _Cell(value_61)
                        _stmt_stack[-1].append(value_62)
                        value_63 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_59, value_62)
                        _stmt_stack[-1].append(value_63)
                        local_t2p_l4943_e052286dad_63 = value_63
                        _roots.scopes[-1].append(local_t2p_l4943_e052286dad_63)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_65 = local_t2p_l4942_9ea2520437_56
                        value_66 = _Cell(value_65)
                        _stmt_stack[-1].append(value_66)
                        value_67 = local_t2p_l4943_e052286dad_63
                        value_68 = _Cell(value_67)
                        _stmt_stack[-1].append(value_68)
                        value_69 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_66, value_68)
                        _stmt_stack[-1].append(value_69)
                        local_t2p_l4944_478401b9e7_69 = value_69
                        _roots.scopes[-1].append(local_t2p_l4944_478401b9e7_69)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_71 = local_t2p_l4944_478401b9e7_69
                    value_72 = _Cell(value_71)
                    _stmt_stack[-1].append(value_72)
                    value_73 = local_t2p_l4942_9ea2520437_56
                    value_74 = _Cell(value_73)
                    _stmt_stack[-1].append(value_74)
                    value_75 = local_t2p_l4943_e052286dad_63
                    value_76 = _Cell(value_75)
                    _stmt_stack[-1].append(value_76)
                    with _roots.heap.scope_context:
                        with _roots.heap.statement_context:
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    value_77 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsObjectNew_20922____a57459e7b5(state)
                                    _stmt_stack[-1].append(value_77)
                                    local_t2p_l4945_a45c739e0a_77 = value_77
                                    _roots.scopes[-1].append(local_t2p_l4945_a45c739e0a_77)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_79 = local_t2p_l4945_a45c739e0a_77
                                    value_80 = _Cell(value_79)
                                    _stmt_stack[-1].append(value_80)
                                    value_81 = local_t2p_l4939_77e7104d5c_7
                                    value_82 = _Cell(value_81)
                                    _stmt_stack[-1].append(value_82)
                                    value_83 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_82)
                                    _stmt_stack[-1].append(value_83)
                                    value_84 = _Cell(value_83)
                                    _stmt_stack[-1].append(value_84)
                                    value_85 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsCopyDataProperties_3927_6916c1250d(state, value_80, value_84)
                                except (_Return, _Thrown) as _stmt_error:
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
                                    value_86 = local_t2p_l4945_a45c739e0a_77
                                    value_87 = _Cell(value_86)
                                    _stmt_stack[-1].append(value_87)
                                    value_88 = _Cell("items")
                                    _stmt_stack[-1].append(value_88)
                                    with _roots.heap.scope_context:
                                        _stmt_stack.append([])
                                        try:
                                            value_89 = local_t2p_l4939_77e7104d5c_7
                                            value_90 = _Cell(value_89)
                                            _stmt_stack[-1].append(value_90)
                                            value_91 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_90)
                                            _stmt_stack[-1].append(value_91)
                                            value_92 = _Cell(value_91)
                                            _stmt_stack[-1].append(value_92)
                                            value_93 = _Cell("items")
                                            _stmt_stack[-1].append(value_93)
                                            value_94 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_92, value_93)
                                            _stmt_stack[-1].append(value_94)
                                            local_t2p_l4946_40b3c75e6b_94 = value_94
                                            _roots.scopes[-1].append(local_t2p_l4946_40b3c75e6b_94)
                                        except (_Return, _Thrown) as _stmt_error:
                                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                _stmt_stack[-2].append(_stmt_error.value)
                                            raise
                                        finally:
                                            _stmt_stack.pop()
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        _stmt_stack.append([])
                                        try:
                                            value_96 = local_t2p_l4946_40b3c75e6b_94
                                            value_97 = _Cell(value_96)
                                            _stmt_stack[-1].append(value_97)
                                            value_98 = "map"
                                            value_99 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_98,))
                                            _stmt_stack[-1].append(value_99)
                                            value_100 = _Cell(value_99)
                                            _stmt_stack[-1].append(value_100)
                                            value_101 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_97, value_100)
                                            _stmt_stack[-1].append(value_101)
                                            local_t2p_l4947_44ae5958dd_101 = value_101
                                            _roots.scopes[-1].append(local_t2p_l4947_44ae5958dd_101)
                                        except (_Return, _Thrown) as _stmt_error:
                                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                _stmt_stack[-2].append(_stmt_error.value)
                                            raise
                                        finally:
                                            _stmt_stack.pop()
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        _stmt_stack.append([])
                                        try:
                                            value_103 = local_t2p_l4946_40b3c75e6b_94
                                            value_104 = _Cell(value_103)
                                            _stmt_stack[-1].append(value_104)
                                            value_105 = local_t2p_l4947_44ae5958dd_101
                                            value_106 = _Cell(value_105)
                                            _stmt_stack[-1].append(value_106)
                                            value_107 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_104, value_106)
                                            _stmt_stack[-1].append(value_107)
                                            local_t2p_l4948_13d1a2a316_107 = value_107
                                            _roots.scopes[-1].append(local_t2p_l4948_13d1a2a316_107)
                                        except (_Return, _Thrown) as _stmt_error:
                                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                _stmt_stack[-2].append(_stmt_error.value)
                                            raise
                                        finally:
                                            _stmt_stack.pop()
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        value_109 = local_t2p_l4948_13d1a2a316_107
                                        value_110 = _Cell(value_109)
                                        _stmt_stack[-1].append(value_110)
                                        value_111 = local_t2p_l4946_40b3c75e6b_94
                                        value_112 = _Cell(value_111)
                                        _stmt_stack[-1].append(value_112)
                                        value_113 = local_t2p_l4947_44ae5958dd_101
                                        value_114 = _Cell(value_113)
                                        _stmt_stack[-1].append(value_114)
                                        def value_115():
                                            with _roots.heap.scope_context:
                                                with _roots.heap.statement_context:
                                                    value_116 = _Cell("")
                                                    _stmt_stack[-1].append(value_116)
                                                    value_117 = _Cell(1.0)
                                                    _stmt_stack[-1].append(value_117)
                                                    value_118 = _Cell("(item) => new ZodOptional({ type: \"optional\", innerType: item })")
                                                    _stmt_stack[-1].append(value_118)
                                                    value_119 = _Cell(False)
                                                    _stmt_stack[-1].append(value_119)
                                                    value_120 = _Cell(True)
                                                    _stmt_stack[-1].append(value_120)
                                                    def value_121():
                                                        def invoke(argument0, argument1, argument2, argument3):
                                                            return unit_a5207ceb8459.fn____npm_cache_packages_e149b34141797f1bdf_8048c67421(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                                                        def clone():
                                                            return value_121()
                                                        return _Function(unit_a5207ceb8459.fn____npm_cache_packages_e149b34141797f1bdf_8048c67421, invoke, clone, state._function_code(unit_a5207ceb8459.fn____npm_cache_packages_e149b34141797f1bdf_8048c67421), (state, ))
                                                    value_122 = _roots.keep(value_121())
                                                    value_123 = _Cell(value_122)
                                                    _stmt_stack[-1].append(value_123)
                                                    value_124 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSourceCallable_69742____9385e20999(state, value_116, value_117, value_118, value_119, value_120, value_123)
                                                    _stmt_stack[-1].append(value_124)
                                                    value_125 = _Cell(value_124)
                                                    _stmt_stack[-1].append(value_125)
                                                    value_126 = _roots.keep(_Vector([value_125], 1))
                                                    local_t2p_l4949_78c2a23324_126 = _roots.bind(_Cell(value_126))
                                                value_128 = _roots.keep(local_t2p_l4949_78c2a23324_126)
                                                value_129 = value_128
                                            return value_129
                                        value_130 = _roots.keep(value_115())
                                        value_131 = _Cell(value_130)
                                        _stmt_stack[-1].append(value_131)
                                        value_132 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_110, value_112, value_114, value_131)
                                        _stmt_stack[-1].append(value_132)
                                        value_133 = value_132
                                    value_134 = _Cell(value_133)
                                    _stmt_stack[-1].append(value_134)
                                    value_135 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_87, value_88, value_134)
                                value_136 = local_t2p_l4945_a45c739e0a_77
                                value_137 = value_136
                            value_138 = _Cell(value_137)
                            _stmt_stack[-1].append(value_138)
                            value_139 = _roots.keep(_Vector([value_138], 1))
                            local_t2p_l4950_85d1a6c778_139 = _roots.bind(_Cell(value_139))
                        value_141 = _roots.keep(local_t2p_l4950_85d1a6c778_139)
                        value_142 = value_141
                    value_143 = _Cell(value_142)
                    _stmt_stack[-1].append(value_143)
                    value_144 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_72, value_74, value_76, value_143)
                    _stmt_stack[-1].append(value_144)
                    value_145 = value_144
                raise _Return(value_145)
            _stmt_stack.append([])
            try:
                value_146 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_146)
                raise _Return(value_146)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_9b7978256c = False
def fn____npm_cache_packages_e149b34141797f1bdf_9b7978256c(state, local_t2p_l5013_7840464934_0, local_t2p_l5014_604d5779ed_1, local_t2p_l5015_6a75d70318_2, local_t2p_l5016_3a297eb75b_3, local_t2p_l5017_923756c6e0_4):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_9b7978256c"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_9b7978256c, unit_0afbff367454, unit_c5fed1039dd5
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_9b7978256c:
        from pcc_npm_zod.units.v4.classic.schemas_9c70400467.functions import part_4 as unit_0afbff367454
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_9b7978256c = True
    with state._heap.frame(state, (local_t2p_l5013_7840464934_0, local_t2p_l5014_604d5779ed_1, local_t2p_l5015_6a75d70318_2, local_t2p_l5016_3a297eb75b_3, local_t2p_l5017_923756c6e0_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_6 = local_t2p_l5013_7840464934_0.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = local_t2p_l5017_923756c6e0_4.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = local_t2p_l5014_604d5779ed_1.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = local_t2p_l5015_6a75d70318_2.get()
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = local_t2p_l5017_923756c6e0_4.get()
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(0.0)
                _stmt_stack[-1].append(value_16)
                value_17 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_15, value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = local_t2p_l5017_923756c6e0_4.get()
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell(1.0)
                _stmt_stack[-1].append(value_21)
                value_22 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_20, value_21)
                _stmt_stack[-1].append(value_22)
                value_23 = _Cell(value_22)
                _stmt_stack[-1].append(value_23)
                value_24 = local_t2p_l5017_923756c6e0_4.get()
                _stmt_stack[-1].append(value_24)
                value_25 = _Cell(value_24)
                _stmt_stack[-1].append(value_25)
                value_26 = _Cell(2.0)
                _stmt_stack[-1].append(value_26)
                value_27 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_25, value_26)
                _stmt_stack[-1].append(value_27)
                value_28 = _Cell(value_27)
                _stmt_stack[-1].append(value_28)
                value_29 = unit_0afbff367454.fn____npm_cache_packages_e149b34141797f1bdf_24ea867259(state, value_7, value_9, value_11, value_13, value_18, value_23, value_28)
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_67549cf481 = False
def fn____npm_cache_packages_e149b34141797f1bdf_67549cf481(state, local_t2p_l5090_4b9058437e_0, local_t2p_l5091_0baa3d47ab_1, local_t2p_l5092_2f067398e0_2, local_t2p_l5093_99d1ecb983_3, local_t2p_l5094_bfed0206d6_4):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_67549cf481"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_67549cf481, unit_00eb3e0eb282, unit_0afbff367454, unit_1b50368bf055, unit_232313f05355, unit_4d89f1d7a209, unit_5f1acd6a945c, unit_6b5c5ea96b87, unit_7b3fe7ddb961, unit_8bbb157562b1, unit_a0a484c5344e, unit_a3f5c78ce292, unit_a5207ceb8459, unit_ac73ed8aef22, unit_d79bc5f7d0bd, unit_e5be3c197458, unit_eb829ee37b31, unit_f3e69b8f1871, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_67549cf481:
        from pcc_npm_zod.units.v4.classic import schemas_9c70400467 as unit_00eb3e0eb282
        from pcc_npm_zod.units.v4.classic.schemas_9c70400467.functions import part_4 as unit_0afbff367454
        from pcc_npm_zod.units.v4.classic.schemas_9c70400467.functions import part_0 as unit_1b50368bf055
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from pcc_npm_zod.units.v4.core import index_0c60495e46 as unit_6b5c5ea96b87
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_npm_zod.units.v4.classic.schemas_9c70400467.functions import part_c as unit_a0a484c5344e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_npm_zod.units.v4.classic.schemas_9c70400467.functions import part_e as unit_a5207ceb8459
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_npm_zod.units.v4.classic.schemas_9c70400467.functions import part_2 as unit_e5be3c197458
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_67549cf481 = True
    with state._heap.frame(state, (local_t2p_l5090_4b9058437e_0, local_t2p_l5091_0baa3d47ab_1, local_t2p_l5092_2f067398e0_2, local_t2p_l5093_99d1ecb983_3, local_t2p_l5094_bfed0206d6_4,)) as _roots:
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
                        return unit_a0a484c5344e.fn____npm_cache_packages_e149b34141797f1bdf_5d056d1c22(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                    def clone():
                        return value_12()
                    return _Function(unit_a0a484c5344e.fn____npm_cache_packages_e149b34141797f1bdf_5d056d1c22, invoke, clone, state._function_code(unit_a0a484c5344e.fn____npm_cache_packages_e149b34141797f1bdf_5d056d1c22), (state, ))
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
                        local_t2p_l5095_9a905ebc83_19 = _roots.bind(_Cell(value_19))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_21 = _roots.keep(local_t2p_l5095_9a905ebc83_19)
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
                        value_31 = _Cell("$ZodMap")
                        _stmt_stack[-1].append(value_31)
                        value_32 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_30, value_31)
                        _stmt_stack[-1].append(value_32)
                        local_t2p_l5096_dcb36aefd5_32 = value_32
                        _roots.scopes[-1].append(local_t2p_l5096_dcb36aefd5_32)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_34 = local_t2p_l5096_dcb36aefd5_32
                        value_35 = _Cell(value_34)
                        _stmt_stack[-1].append(value_35)
                        value_36 = "init"
                        value_37 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_36,))
                        _stmt_stack[-1].append(value_37)
                        value_38 = _Cell(value_37)
                        _stmt_stack[-1].append(value_38)
                        value_39 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_35, value_38)
                        _stmt_stack[-1].append(value_39)
                        local_t2p_l5097_1c3b9fc206_39 = value_39
                        _roots.scopes[-1].append(local_t2p_l5097_1c3b9fc206_39)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_41 = local_t2p_l5096_dcb36aefd5_32
                        value_42 = _Cell(value_41)
                        _stmt_stack[-1].append(value_42)
                        value_43 = local_t2p_l5097_1c3b9fc206_39
                        value_44 = _Cell(value_43)
                        _stmt_stack[-1].append(value_44)
                        value_45 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_42, value_44)
                        _stmt_stack[-1].append(value_45)
                        local_t2p_l5098_0bf17748fd_45 = value_45
                        _roots.scopes[-1].append(local_t2p_l5098_0bf17748fd_45)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_47 = local_t2p_l5098_0bf17748fd_45
                    value_48 = _Cell(value_47)
                    _stmt_stack[-1].append(value_48)
                    value_49 = local_t2p_l5096_dcb36aefd5_32
                    value_50 = _Cell(value_49)
                    _stmt_stack[-1].append(value_50)
                    value_51 = local_t2p_l5097_1c3b9fc206_39
                    value_52 = _Cell(value_51)
                    _stmt_stack[-1].append(value_52)
                    with _roots.heap.scope_context:
                        try:
                            value_53 = local_t2p_l5093_99d1ecb983_3.get()
                            value_54 = _Cell(value_53)
                            value_55 = local_t2p_l5094_bfed0206d6_4.get()
                            value_56 = _Cell(value_55)
                            value_57 = _Vector([value_54, value_56], 2)
                            local_t2p_l5099_e5e79b65eb_57 = _roots.bind(_Cell(value_57))
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_59 = _roots.keep(local_t2p_l5099_e5e79b65eb_57)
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
                        local_t2p_l5100_e87849f283_67 = value_67
                        _roots.scopes[-1].append(local_t2p_l5100_e87849f283_67)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_69 = local_t2p_l5100_e87849f283_67
                        value_70 = _Cell(value_69)
                        _stmt_stack[-1].append(value_70)
                        value_71 = "init"
                        value_72 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_71,))
                        _stmt_stack[-1].append(value_72)
                        value_73 = _Cell(value_72)
                        _stmt_stack[-1].append(value_73)
                        value_74 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_70, value_73)
                        _stmt_stack[-1].append(value_74)
                        local_t2p_l5101_605a439bf7_74 = value_74
                        _roots.scopes[-1].append(local_t2p_l5101_605a439bf7_74)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_76 = local_t2p_l5100_e87849f283_67
                        value_77 = _Cell(value_76)
                        _stmt_stack[-1].append(value_77)
                        value_78 = local_t2p_l5101_605a439bf7_74
                        value_79 = _Cell(value_78)
                        _stmt_stack[-1].append(value_79)
                        value_80 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_77, value_79)
                        _stmt_stack[-1].append(value_80)
                        local_t2p_l5102_9cdc7caa64_80 = value_80
                        _roots.scopes[-1].append(local_t2p_l5102_9cdc7caa64_80)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_82 = local_t2p_l5102_9cdc7caa64_80
                    value_83 = _Cell(value_82)
                    _stmt_stack[-1].append(value_83)
                    value_84 = local_t2p_l5100_e87849f283_67
                    value_85 = _Cell(value_84)
                    _stmt_stack[-1].append(value_85)
                    value_86 = local_t2p_l5101_605a439bf7_74
                    value_87 = _Cell(value_86)
                    _stmt_stack[-1].append(value_87)
                    with _roots.heap.scope_context:
                        try:
                            value_88 = local_t2p_l5093_99d1ecb983_3.get()
                            value_89 = _Cell(value_88)
                            value_90 = local_t2p_l5094_bfed0206d6_4.get()
                            value_91 = _Cell(value_90)
                            value_92 = _Vector([value_89, value_91], 2)
                            local_t2p_l5103_e7d95fd790_92 = _roots.bind(_Cell(value_92))
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_94 = _roots.keep(local_t2p_l5103_e7d95fd790_92)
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
                        value_99 = local_t2p_l5093_99d1ecb983_3.get()
                        _stmt_stack[-1].append(value_99)
                        value_100 = _Cell(value_99)
                        _stmt_stack[-1].append(value_100)
                        value_101 = _Cell("_zod")
                        _stmt_stack[-1].append(value_101)
                        value_102 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_100, value_101)
                        _stmt_stack[-1].append(value_102)
                        local_t2p_l5104_7ab4c773ea_102 = value_102
                        _roots.scopes[-1].append(local_t2p_l5104_7ab4c773ea_102)
                    except (_Return, _Thrown) as _stmt_error:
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
                        local_t2p_l5105_12cbc62b74_105 = value_105
                        _roots.scopes[-1].append(local_t2p_l5105_12cbc62b74_105)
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
                            value_109 = _Cell("(ctx, json, params) => processors.mapProcessor(inst, ctx, json, params)")
                            _stmt_stack[-1].append(value_109)
                            value_110 = _Cell(False)
                            _stmt_stack[-1].append(value_110)
                            value_111 = _Cell(True)
                            _stmt_stack[-1].append(value_111)
                            value_112 = local_t2p_l5093_99d1ecb983_3.get()
                            _stmt_stack[-1].append(value_112)
                            value_113 = _Cell(value_112)
                            _stmt_stack[-1].append(value_113)
                            def value_114(capture0):
                                def invoke(argument1, argument2, argument3, argument4):
                                    return fn____npm_cache_packages_e149b34141797f1bdf_9b7978256c(state, capture0, _Cell(argument1), _Cell(argument2), _Cell(argument3), _Cell(argument4))
                                def clone():
                                    value_115 = capture0.get()
                                    value_116 = _storage._copy_e18b50ad06c684(value_115, True)
                                    value_117 = _Cell(value_116)
                                    return value_114(value_117)
                                return _Function(fn____npm_cache_packages_e149b34141797f1bdf_9b7978256c, invoke, clone, state._function_code(fn____npm_cache_packages_e149b34141797f1bdf_9b7978256c), (state, capture0,))
                            value_118 = _roots.keep(value_114(value_113))
                            value_119 = _Cell(value_118)
                            _stmt_stack[-1].append(value_119)
                            value_120 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSourceCallable_69742____9385e20999(state, value_107, value_108, value_109, value_110, value_111, value_119)
                            _stmt_stack[-1].append(value_120)
                            local_t2p_l5106_3121d7484e_120 = value_120
                            _roots.scopes[-1].append(local_t2p_l5106_3121d7484e_120)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_122 = local_t2p_l5104_7ab4c773ea_102
                            value_123 = _Cell(value_122)
                            _stmt_stack[-1].append(value_123)
                            value_124 = local_t2p_l5105_12cbc62b74_105
                            value_125 = _Cell(value_124)
                            _stmt_stack[-1].append(value_125)
                            value_126 = local_t2p_l5106_3121d7484e_120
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
                        value_130 = local_t2p_l5106_3121d7484e_120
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
                        value_133 = local_t2p_l5093_99d1ecb983_3.get()
                        local_t2p_l5107_9899a2a582_133 = value_133
                        _roots.scopes[-1].append(local_t2p_l5107_9899a2a582_133)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    try:
                        value_135 = "keyType"
                        value_136 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_135,))
                        local_t2p_l5108_c86d92b8e9_136 = value_136
                        _roots.scopes[-1].append(local_t2p_l5108_c86d92b8e9_136)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_138 = local_t2p_l5094_bfed0206d6_4.get()
                            _stmt_stack[-1].append(value_138)
                            value_139 = _Cell(value_138)
                            _stmt_stack[-1].append(value_139)
                            value_140 = _Cell("keyType")
                            _stmt_stack[-1].append(value_140)
                            value_141 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_139, value_140)
                            _stmt_stack[-1].append(value_141)
                            local_t2p_l5109_18e1990d97_141 = value_141
                            _roots.scopes[-1].append(local_t2p_l5109_18e1990d97_141)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_143 = local_t2p_l5107_9899a2a582_133
                            value_144 = _Cell(value_143)
                            _stmt_stack[-1].append(value_144)
                            value_145 = local_t2p_l5108_c86d92b8e9_136
                            value_146 = _Cell(value_145)
                            _stmt_stack[-1].append(value_146)
                            value_147 = local_t2p_l5109_18e1990d97_141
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
                        value_151 = local_t2p_l5109_18e1990d97_141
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
                        value_154 = local_t2p_l5093_99d1ecb983_3.get()
                        local_t2p_l5110_1825155b5e_154 = value_154
                        _roots.scopes[-1].append(local_t2p_l5110_1825155b5e_154)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    try:
                        value_156 = "valueType"
                        value_157 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_156,))
                        local_t2p_l5111_ff43bcb939_157 = value_157
                        _roots.scopes[-1].append(local_t2p_l5111_ff43bcb939_157)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_159 = local_t2p_l5094_bfed0206d6_4.get()
                            _stmt_stack[-1].append(value_159)
                            value_160 = _Cell(value_159)
                            _stmt_stack[-1].append(value_160)
                            value_161 = _Cell("valueType")
                            _stmt_stack[-1].append(value_161)
                            value_162 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_160, value_161)
                            _stmt_stack[-1].append(value_162)
                            local_t2p_l5112_716a788377_162 = value_162
                            _roots.scopes[-1].append(local_t2p_l5112_716a788377_162)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_164 = local_t2p_l5110_1825155b5e_154
                            value_165 = _Cell(value_164)
                            _stmt_stack[-1].append(value_165)
                            value_166 = local_t2p_l5111_ff43bcb939_157
                            value_167 = _Cell(value_166)
                            _stmt_stack[-1].append(value_167)
                            value_168 = local_t2p_l5112_716a788377_162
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
                        value_172 = local_t2p_l5112_716a788377_162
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
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    try:
                        value_175 = local_t2p_l5093_99d1ecb983_3.get()
                        local_t2p_l5113_53ddac1dc7_175 = value_175
                        _roots.scopes[-1].append(local_t2p_l5113_53ddac1dc7_175)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    try:
                        value_177 = "min"
                        value_178 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_177,))
                        local_t2p_l5114_ab114b2219_178 = value_178
                        _roots.scopes[-1].append(local_t2p_l5114_ab114b2219_178)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_180 = _Cell("")
                            _stmt_stack[-1].append(value_180)
                            value_181 = _Cell(0.0)
                            _stmt_stack[-1].append(value_181)
                            value_182 = _Cell("(...args) => inst.check(core._minSize(...args))")
                            _stmt_stack[-1].append(value_182)
                            value_183 = _Cell(False)
                            _stmt_stack[-1].append(value_183)
                            value_184 = _Cell(True)
                            _stmt_stack[-1].append(value_184)
                            value_185 = local_t2p_l5093_99d1ecb983_3.get()
                            _stmt_stack[-1].append(value_185)
                            value_186 = _Cell(value_185)
                            _stmt_stack[-1].append(value_186)
                            def value_187(capture0):
                                def invoke(argument1, argument2, argument3, argument4):
                                    return unit_e5be3c197458.fn____npm_cache_packages_e149b34141797f1bdf_b6a3e26ff4(state, capture0, _Cell(argument1), _Cell(argument2), _Cell(argument3), _Cell(argument4))
                                def clone():
                                    value_188 = capture0.get()
                                    value_189 = _storage._copy_e18b50ad06c684(value_188, True)
                                    value_190 = _Cell(value_189)
                                    return value_187(value_190)
                                return _Function(unit_e5be3c197458.fn____npm_cache_packages_e149b34141797f1bdf_b6a3e26ff4, invoke, clone, state._function_code(unit_e5be3c197458.fn____npm_cache_packages_e149b34141797f1bdf_b6a3e26ff4), (state, capture0,))
                            value_191 = _roots.keep(value_187(value_186))
                            value_192 = _Cell(value_191)
                            _stmt_stack[-1].append(value_192)
                            value_193 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSourceCallable_69742____9385e20999(state, value_180, value_181, value_182, value_183, value_184, value_192)
                            _stmt_stack[-1].append(value_193)
                            local_t2p_l5115_5a6b861f4d_193 = value_193
                            _roots.scopes[-1].append(local_t2p_l5115_5a6b861f4d_193)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_195 = local_t2p_l5113_53ddac1dc7_175
                            value_196 = _Cell(value_195)
                            _stmt_stack[-1].append(value_196)
                            value_197 = local_t2p_l5114_ab114b2219_178
                            value_198 = _Cell(value_197)
                            _stmt_stack[-1].append(value_198)
                            value_199 = local_t2p_l5115_5a6b861f4d_193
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
                        value_203 = local_t2p_l5115_5a6b861f4d_193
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
                with _roots.heap.scope_context:
                    try:
                        value_206 = local_t2p_l5093_99d1ecb983_3.get()
                        local_t2p_l5116_5f7f03c124_206 = value_206
                        _roots.scopes[-1].append(local_t2p_l5116_5f7f03c124_206)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    try:
                        value_208 = "nonempty"
                        value_209 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_208,))
                        local_t2p_l5117_2a07da5e21_209 = value_209
                        _roots.scopes[-1].append(local_t2p_l5117_2a07da5e21_209)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_211 = _Cell("")
                            _stmt_stack[-1].append(value_211)
                            value_212 = _Cell(1.0)
                            _stmt_stack[-1].append(value_212)
                            value_213 = _Cell("(params) => inst.check(core._minSize(1, params))")
                            _stmt_stack[-1].append(value_213)
                            value_214 = _Cell(False)
                            _stmt_stack[-1].append(value_214)
                            value_215 = _Cell(True)
                            _stmt_stack[-1].append(value_215)
                            value_216 = local_t2p_l5093_99d1ecb983_3.get()
                            _stmt_stack[-1].append(value_216)
                            value_217 = _Cell(value_216)
                            _stmt_stack[-1].append(value_217)
                            def value_218(capture0):
                                def invoke(argument1, argument2, argument3, argument4):
                                    return unit_0afbff367454.fn____npm_cache_packages_e149b34141797f1bdf_b762931a9c(state, capture0, _Cell(argument1), _Cell(argument2), _Cell(argument3), _Cell(argument4))
                                def clone():
                                    value_219 = capture0.get()
                                    value_220 = _storage._copy_e18b50ad06c684(value_219, True)
                                    value_221 = _Cell(value_220)
                                    return value_218(value_221)
                                return _Function(unit_0afbff367454.fn____npm_cache_packages_e149b34141797f1bdf_b762931a9c, invoke, clone, state._function_code(unit_0afbff367454.fn____npm_cache_packages_e149b34141797f1bdf_b762931a9c), (state, capture0,))
                            value_222 = _roots.keep(value_218(value_217))
                            value_223 = _Cell(value_222)
                            _stmt_stack[-1].append(value_223)
                            value_224 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSourceCallable_69742____9385e20999(state, value_211, value_212, value_213, value_214, value_215, value_223)
                            _stmt_stack[-1].append(value_224)
                            local_t2p_l5118_dd1d7919ea_224 = value_224
                            _roots.scopes[-1].append(local_t2p_l5118_dd1d7919ea_224)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_226 = local_t2p_l5116_5f7f03c124_206
                            value_227 = _Cell(value_226)
                            _stmt_stack[-1].append(value_227)
                            value_228 = local_t2p_l5117_2a07da5e21_209
                            value_229 = _Cell(value_228)
                            _stmt_stack[-1].append(value_229)
                            value_230 = local_t2p_l5118_dd1d7919ea_224
                            value_231 = _Cell(value_230)
                            _stmt_stack[-1].append(value_231)
                            value_232 = _Cell(True)
                            _stmt_stack[-1].append(value_232)
                            value_233 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsSetKeyMode_350822____ffe83925bb(state, value_227, value_229, value_231, value_232)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_234 = local_t2p_l5118_dd1d7919ea_224
                        value_235 = value_234
                    value_236 = _roots.keep(value_235)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                        value_237 = local_t2p_l5093_99d1ecb983_3.get()
                        local_t2p_l5119_2489c7a614_237 = value_237
                        _roots.scopes[-1].append(local_t2p_l5119_2489c7a614_237)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    try:
                        value_239 = "max"
                        value_240 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_239,))
                        local_t2p_l5120_13718f2fa0_240 = value_240
                        _roots.scopes[-1].append(local_t2p_l5120_13718f2fa0_240)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_242 = _Cell("")
                            _stmt_stack[-1].append(value_242)
                            value_243 = _Cell(0.0)
                            _stmt_stack[-1].append(value_243)
                            value_244 = _Cell("(...args) => inst.check(core._maxSize(...args))")
                            _stmt_stack[-1].append(value_244)
                            value_245 = _Cell(False)
                            _stmt_stack[-1].append(value_245)
                            value_246 = _Cell(True)
                            _stmt_stack[-1].append(value_246)
                            value_247 = local_t2p_l5093_99d1ecb983_3.get()
                            _stmt_stack[-1].append(value_247)
                            value_248 = _Cell(value_247)
                            _stmt_stack[-1].append(value_248)
                            def value_249(capture0):
                                def invoke(argument1, argument2, argument3, argument4):
                                    return unit_a5207ceb8459.fn____npm_cache_packages_e149b34141797f1bdf_7f8023daa7(state, capture0, _Cell(argument1), _Cell(argument2), _Cell(argument3), _Cell(argument4))
                                def clone():
                                    value_250 = capture0.get()
                                    value_251 = _storage._copy_e18b50ad06c684(value_250, True)
                                    value_252 = _Cell(value_251)
                                    return value_249(value_252)
                                return _Function(unit_a5207ceb8459.fn____npm_cache_packages_e149b34141797f1bdf_7f8023daa7, invoke, clone, state._function_code(unit_a5207ceb8459.fn____npm_cache_packages_e149b34141797f1bdf_7f8023daa7), (state, capture0,))
                            value_253 = _roots.keep(value_249(value_248))
                            value_254 = _Cell(value_253)
                            _stmt_stack[-1].append(value_254)
                            value_255 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSourceCallable_69742____9385e20999(state, value_242, value_243, value_244, value_245, value_246, value_254)
                            _stmt_stack[-1].append(value_255)
                            local_t2p_l5121_b1fec94539_255 = value_255
                            _roots.scopes[-1].append(local_t2p_l5121_b1fec94539_255)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_257 = local_t2p_l5119_2489c7a614_237
                            value_258 = _Cell(value_257)
                            _stmt_stack[-1].append(value_258)
                            value_259 = local_t2p_l5120_13718f2fa0_240
                            value_260 = _Cell(value_259)
                            _stmt_stack[-1].append(value_260)
                            value_261 = local_t2p_l5121_b1fec94539_255
                            value_262 = _Cell(value_261)
                            _stmt_stack[-1].append(value_262)
                            value_263 = _Cell(True)
                            _stmt_stack[-1].append(value_263)
                            value_264 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsSetKeyMode_350822____ffe83925bb(state, value_258, value_260, value_262, value_263)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_265 = local_t2p_l5121_b1fec94539_255
                        value_266 = value_265
                    value_267 = _roots.keep(value_266)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                        value_268 = local_t2p_l5093_99d1ecb983_3.get()
                        local_t2p_l5122_a4baffda4e_268 = value_268
                        _roots.scopes[-1].append(local_t2p_l5122_a4baffda4e_268)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    try:
                        value_270 = "size"
                        value_271 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_270,))
                        local_t2p_l5123_15171601e6_271 = value_271
                        _roots.scopes[-1].append(local_t2p_l5123_15171601e6_271)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_273 = _Cell("")
                            _stmt_stack[-1].append(value_273)
                            value_274 = _Cell(0.0)
                            _stmt_stack[-1].append(value_274)
                            value_275 = _Cell("(...args) => inst.check(core._size(...args))")
                            _stmt_stack[-1].append(value_275)
                            value_276 = _Cell(False)
                            _stmt_stack[-1].append(value_276)
                            value_277 = _Cell(True)
                            _stmt_stack[-1].append(value_277)
                            value_278 = local_t2p_l5093_99d1ecb983_3.get()
                            _stmt_stack[-1].append(value_278)
                            value_279 = _Cell(value_278)
                            _stmt_stack[-1].append(value_279)
                            def value_280(capture0):
                                def invoke(argument1, argument2, argument3, argument4):
                                    return unit_1b50368bf055.fn____npm_cache_packages_e149b34141797f1bdf_09e5e6f5f8(state, capture0, _Cell(argument1), _Cell(argument2), _Cell(argument3), _Cell(argument4))
                                def clone():
                                    value_281 = capture0.get()
                                    value_282 = _storage._copy_e18b50ad06c684(value_281, True)
                                    value_283 = _Cell(value_282)
                                    return value_280(value_283)
                                return _Function(unit_1b50368bf055.fn____npm_cache_packages_e149b34141797f1bdf_09e5e6f5f8, invoke, clone, state._function_code(unit_1b50368bf055.fn____npm_cache_packages_e149b34141797f1bdf_09e5e6f5f8), (state, capture0,))
                            value_284 = _roots.keep(value_280(value_279))
                            value_285 = _Cell(value_284)
                            _stmt_stack[-1].append(value_285)
                            value_286 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSourceCallable_69742____9385e20999(state, value_273, value_274, value_275, value_276, value_277, value_285)
                            _stmt_stack[-1].append(value_286)
                            local_t2p_l5124_177bda7da7_286 = value_286
                            _roots.scopes[-1].append(local_t2p_l5124_177bda7da7_286)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_288 = local_t2p_l5122_a4baffda4e_268
                            value_289 = _Cell(value_288)
                            _stmt_stack[-1].append(value_289)
                            value_290 = local_t2p_l5123_15171601e6_271
                            value_291 = _Cell(value_290)
                            _stmt_stack[-1].append(value_291)
                            value_292 = local_t2p_l5124_177bda7da7_286
                            value_293 = _Cell(value_292)
                            _stmt_stack[-1].append(value_293)
                            value_294 = _Cell(True)
                            _stmt_stack[-1].append(value_294)
                            value_295 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsSetKeyMode_350822____ffe83925bb(state, value_289, value_291, value_293, value_294)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_296 = local_t2p_l5124_177bda7da7_286
                        value_297 = value_296
                    value_298 = _roots.keep(value_297)
            except (_Return, _Thrown) as _stmt_error:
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
                value_299 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _roots.operands[0].append(value_299)
                return value_299
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_56ee68c605 = False
def fn____npm_cache_packages_e149b34141797f1bdf_56ee68c605(state, local_t2p_l5140_bc0e41b71c_0, local_t2p_l5141_9443f3676e_1, local_t2p_l5142_c12829ff89_2, local_t2p_l5143_9370364352_3, local_t2p_l5144_7e438ece30_4):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_56ee68c605"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_56ee68c605, unit_a35211fef9ef, unit_c5fed1039dd5
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_56ee68c605:
        from pcc_npm_zod.units.v4.classic.schemas_9c70400467.functions import part_9 as unit_a35211fef9ef
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_56ee68c605 = True
    with state._heap.frame(state, (local_t2p_l5140_bc0e41b71c_0, local_t2p_l5141_9443f3676e_1, local_t2p_l5142_c12829ff89_2, local_t2p_l5143_9370364352_3, local_t2p_l5144_7e438ece30_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_6 = local_t2p_l5140_bc0e41b71c_0.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = local_t2p_l5144_7e438ece30_4.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = local_t2p_l5141_9443f3676e_1.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = local_t2p_l5142_c12829ff89_2.get()
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = local_t2p_l5144_7e438ece30_4.get()
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(0.0)
                _stmt_stack[-1].append(value_16)
                value_17 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_15, value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = local_t2p_l5144_7e438ece30_4.get()
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell(1.0)
                _stmt_stack[-1].append(value_21)
                value_22 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_20, value_21)
                _stmt_stack[-1].append(value_22)
                value_23 = _Cell(value_22)
                _stmt_stack[-1].append(value_23)
                value_24 = local_t2p_l5144_7e438ece30_4.get()
                _stmt_stack[-1].append(value_24)
                value_25 = _Cell(value_24)
                _stmt_stack[-1].append(value_25)
                value_26 = _Cell(2.0)
                _stmt_stack[-1].append(value_26)
                value_27 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_25, value_26)
                _stmt_stack[-1].append(value_27)
                value_28 = _Cell(value_27)
                _stmt_stack[-1].append(value_28)
                value_29 = unit_a35211fef9ef.fn____npm_cache_packages_e149b34141797f1bdf_70b5ea3f92(state, value_7, value_9, value_11, value_13, value_18, value_23, value_28)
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_7a5a80dd38 = False
def fn____npm_cache_packages_e149b34141797f1bdf_7a5a80dd38(state, local_t2p_l5246_7ffda3fae8_0, local_t2p_l5247_8f04af9579_1, local_t2p_l5248_dcee3dd9b7_2, local_t2p_l5249_f5049440c1_3):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_7a5a80dd38"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_7a5a80dd38, unit_828088ed5a09, unit_c5fed1039dd5
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_7a5a80dd38:
        from pcc_npm_zod.units.v4.classic.schemas_9c70400467.functions import part_d as unit_828088ed5a09
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_7a5a80dd38 = True
    with state._heap.frame(state, (local_t2p_l5246_7ffda3fae8_0, local_t2p_l5247_8f04af9579_1, local_t2p_l5248_dcee3dd9b7_2, local_t2p_l5249_f5049440c1_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l5249_f5049440c1_3.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l5246_7ffda3fae8_0.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l5247_8f04af9579_1.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l5249_f5049440c1_3.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(0.0)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_12, value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = local_t2p_l5249_f5049440c1_3.get()
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(1.0)
                _stmt_stack[-1].append(value_18)
                value_19 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_17, value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = unit_828088ed5a09.fn____npm_cache_packages_e149b34141797f1bdf_f457856273(state, value_6, value_8, value_10, value_15, value_20)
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_036020f13e = False
def fn____npm_cache_packages_e149b34141797f1bdf_036020f13e(state, local_t2p_l5333_768fa0fcb4_0, local_t2p_l5334_4fda45fcc7_1, local_t2p_l5335_5b7661fcfd_2, local_t2p_l5336_3490a734fc_3, local_t2p_l5337_efac68b55a_4):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_036020f13e"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_036020f13e, unit_00eb3e0eb282, unit_0afbff367454, unit_2e7fff15e28b, unit_4d89f1d7a209, unit_5f1acd6a945c, unit_6b5c5ea96b87, unit_73e301235121, unit_7b3fe7ddb961, unit_9cf40e83cb9a, unit_a3f5c78ce292, unit_a5207ceb8459, unit_ac73ed8aef22, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f3e69b8f1871, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_036020f13e:
        from pcc_npm_zod.units.v4.classic import schemas_9c70400467 as unit_00eb3e0eb282
        from pcc_npm_zod.units.v4.classic.schemas_9c70400467.functions import part_4 as unit_0afbff367454
        from pcc_npm_zod.units.v4.classic.schemas_9c70400467.functions import part_8 as unit_2e7fff15e28b
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from pcc_npm_zod.units.v4.core import index_0c60495e46 as unit_6b5c5ea96b87
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_npm_zod.units.v4.classic.schemas_9c70400467.functions import part_e as unit_a5207ceb8459
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_036020f13e = True
    with state._heap.frame(state, (local_t2p_l5333_768fa0fcb4_0, local_t2p_l5334_4fda45fcc7_1, local_t2p_l5335_5b7661fcfd_2, local_t2p_l5336_3490a734fc_3, local_t2p_l5337_efac68b55a_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_6 = _Cell("keys")
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(False)
                _stmt_stack[-1].append(value_7)
                value_8 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_6, value_7)
                _stmt_stack[-1].append(value_8)
                local_t2p_l5338_58d95f9bbe_8 = value_8
                _roots.scopes[-1].append(local_t2p_l5338_58d95f9bbe_8)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                        value_10 = state.global____npm_cache_packages_e149b34141797f1bdf_add16e8266.get()
                        _stmt_stack[-1].append(value_10)
                        value_11 = _Cell(value_10)
                        _stmt_stack[-1].append(value_11)
                        value_12 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleGetName_7e1a8f3bbb(state, value_11)
                        _stmt_stack[-1].append(value_12)
                        value_13 = _Cell(value_12)
                        _stmt_stack[-1].append(value_13)
                        value_14 = _Cell("$ZodEnum")
                        _stmt_stack[-1].append(value_14)
                        value_15 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_13, value_14)
                        _stmt_stack[-1].append(value_15)
                        local_t2p_l5339_96571e3a84_15 = value_15
                        _roots.scopes[-1].append(local_t2p_l5339_96571e3a84_15)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_17 = local_t2p_l5339_96571e3a84_15
                        value_18 = _Cell(value_17)
                        _stmt_stack[-1].append(value_18)
                        value_19 = "init"
                        value_20 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_19,))
                        _stmt_stack[-1].append(value_20)
                        value_21 = _Cell(value_20)
                        _stmt_stack[-1].append(value_21)
                        value_22 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_18, value_21)
                        _stmt_stack[-1].append(value_22)
                        local_t2p_l5340_7f4817c973_22 = value_22
                        _roots.scopes[-1].append(local_t2p_l5340_7f4817c973_22)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_24 = local_t2p_l5339_96571e3a84_15
                        value_25 = _Cell(value_24)
                        _stmt_stack[-1].append(value_25)
                        value_26 = local_t2p_l5340_7f4817c973_22
                        value_27 = _Cell(value_26)
                        _stmt_stack[-1].append(value_27)
                        value_28 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_25, value_27)
                        _stmt_stack[-1].append(value_28)
                        local_t2p_l5341_3ce3d297d7_28 = value_28
                        _roots.scopes[-1].append(local_t2p_l5341_3ce3d297d7_28)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_30 = local_t2p_l5341_3ce3d297d7_28
                    value_31 = _Cell(value_30)
                    _stmt_stack[-1].append(value_31)
                    value_32 = local_t2p_l5339_96571e3a84_15
                    value_33 = _Cell(value_32)
                    _stmt_stack[-1].append(value_33)
                    value_34 = local_t2p_l5340_7f4817c973_22
                    value_35 = _Cell(value_34)
                    _stmt_stack[-1].append(value_35)
                    with _roots.heap.scope_context:
                        try:
                            value_36 = local_t2p_l5336_3490a734fc_3.get()
                            value_37 = _Cell(value_36)
                            value_38 = local_t2p_l5337_efac68b55a_4.get()
                            value_39 = _Cell(value_38)
                            value_40 = _Vector([value_37, value_39], 2)
                            local_t2p_l5342_f2ef910e83_40 = _roots.bind(_Cell(value_40))
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_42 = _roots.keep(local_t2p_l5342_f2ef910e83_40)
                        value_43 = value_42
                    value_44 = _Cell(value_43)
                    _stmt_stack[-1].append(value_44)
                    value_45 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_31, value_33, value_35, value_44)
                    _stmt_stack[-1].append(value_45)
                    value_46 = value_45
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                        value_47 = state.global____npm_cache_packages_e149b34141797f1bdf_f96d644f6b.get()
                        _stmt_stack[-1].append(value_47)
                        value_48 = _Cell(value_47)
                        _stmt_stack[-1].append(value_48)
                        value_49 = _Cell("ZodType")
                        _stmt_stack[-1].append(value_49)
                        value_50 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_48, value_49)
                        _stmt_stack[-1].append(value_50)
                        local_t2p_l5343_cb69975c3c_50 = value_50
                        _roots.scopes[-1].append(local_t2p_l5343_cb69975c3c_50)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_52 = local_t2p_l5343_cb69975c3c_50
                        value_53 = _Cell(value_52)
                        _stmt_stack[-1].append(value_53)
                        value_54 = "init"
                        value_55 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_54,))
                        _stmt_stack[-1].append(value_55)
                        value_56 = _Cell(value_55)
                        _stmt_stack[-1].append(value_56)
                        value_57 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_53, value_56)
                        _stmt_stack[-1].append(value_57)
                        local_t2p_l5344_f4246a6df0_57 = value_57
                        _roots.scopes[-1].append(local_t2p_l5344_f4246a6df0_57)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_59 = local_t2p_l5343_cb69975c3c_50
                        value_60 = _Cell(value_59)
                        _stmt_stack[-1].append(value_60)
                        value_61 = local_t2p_l5344_f4246a6df0_57
                        value_62 = _Cell(value_61)
                        _stmt_stack[-1].append(value_62)
                        value_63 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_60, value_62)
                        _stmt_stack[-1].append(value_63)
                        local_t2p_l5345_dfe133b351_63 = value_63
                        _roots.scopes[-1].append(local_t2p_l5345_dfe133b351_63)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_65 = local_t2p_l5345_dfe133b351_63
                    value_66 = _Cell(value_65)
                    _stmt_stack[-1].append(value_66)
                    value_67 = local_t2p_l5343_cb69975c3c_50
                    value_68 = _Cell(value_67)
                    _stmt_stack[-1].append(value_68)
                    value_69 = local_t2p_l5344_f4246a6df0_57
                    value_70 = _Cell(value_69)
                    _stmt_stack[-1].append(value_70)
                    with _roots.heap.scope_context:
                        try:
                            value_71 = local_t2p_l5336_3490a734fc_3.get()
                            value_72 = _Cell(value_71)
                            value_73 = local_t2p_l5337_efac68b55a_4.get()
                            value_74 = _Cell(value_73)
                            value_75 = _Vector([value_72, value_74], 2)
                            local_t2p_l5346_eff1dfa518_75 = _roots.bind(_Cell(value_75))
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_77 = _roots.keep(local_t2p_l5346_eff1dfa518_75)
                        value_78 = value_77
                    value_79 = _Cell(value_78)
                    _stmt_stack[-1].append(value_79)
                    value_80 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_66, value_68, value_70, value_79)
                    _stmt_stack[-1].append(value_80)
                    value_81 = value_80
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                        value_82 = local_t2p_l5336_3490a734fc_3.get()
                        _stmt_stack[-1].append(value_82)
                        value_83 = _Cell(value_82)
                        _stmt_stack[-1].append(value_83)
                        value_84 = _Cell("_zod")
                        _stmt_stack[-1].append(value_84)
                        value_85 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_83, value_84)
                        _stmt_stack[-1].append(value_85)
                        local_t2p_l5347_dd817ad968_85 = value_85
                        _roots.scopes[-1].append(local_t2p_l5347_dd817ad968_85)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_87 = "processJSONSchema"
                        value_88 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_87,))
                        local_t2p_l5348_7156c1bea7_88 = value_88
                        _roots.scopes[-1].append(local_t2p_l5348_7156c1bea7_88)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_90 = _Cell("")
                            _stmt_stack[-1].append(value_90)
                            value_91 = _Cell(3.0)
                            _stmt_stack[-1].append(value_91)
                            value_92 = _Cell("(ctx, json, params) => processors.enumProcessor(inst, ctx, json, params)")
                            _stmt_stack[-1].append(value_92)
                            value_93 = _Cell(False)
                            _stmt_stack[-1].append(value_93)
                            value_94 = _Cell(True)
                            _stmt_stack[-1].append(value_94)
                            value_95 = local_t2p_l5336_3490a734fc_3.get()
                            _stmt_stack[-1].append(value_95)
                            value_96 = _Cell(value_95)
                            _stmt_stack[-1].append(value_96)
                            def value_97(capture0):
                                def invoke(argument1, argument2, argument3, argument4):
                                    return unit_0afbff367454.fn____npm_cache_packages_e149b34141797f1bdf_e6ccb08699(state, capture0, _Cell(argument1), _Cell(argument2), _Cell(argument3), _Cell(argument4))
                                def clone():
                                    value_98 = capture0.get()
                                    value_99 = _storage._copy_e18b50ad06c684(value_98, True)
                                    value_100 = _Cell(value_99)
                                    return value_97(value_100)
                                return _Function(unit_0afbff367454.fn____npm_cache_packages_e149b34141797f1bdf_e6ccb08699, invoke, clone, state._function_code(unit_0afbff367454.fn____npm_cache_packages_e149b34141797f1bdf_e6ccb08699), (state, capture0,))
                            value_101 = _roots.keep(value_97(value_96))
                            value_102 = _Cell(value_101)
                            _stmt_stack[-1].append(value_102)
                            value_103 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSourceCallable_69742____9385e20999(state, value_90, value_91, value_92, value_93, value_94, value_102)
                            _stmt_stack[-1].append(value_103)
                            local_t2p_l5349_83377689f0_103 = value_103
                            _roots.scopes[-1].append(local_t2p_l5349_83377689f0_103)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_105 = local_t2p_l5347_dd817ad968_85
                            value_106 = _Cell(value_105)
                            _stmt_stack[-1].append(value_106)
                            value_107 = local_t2p_l5348_7156c1bea7_88
                            value_108 = _Cell(value_107)
                            _stmt_stack[-1].append(value_108)
                            value_109 = local_t2p_l5349_83377689f0_103
                            value_110 = _Cell(value_109)
                            _stmt_stack[-1].append(value_110)
                            value_111 = _Cell(True)
                            _stmt_stack[-1].append(value_111)
                            value_112 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsSetKeyMode_350822____ffe83925bb(state, value_106, value_108, value_110, value_111)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_113 = local_t2p_l5349_83377689f0_103
                        value_114 = value_113
                    value_115 = _roots.keep(value_114)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                        value_116 = local_t2p_l5336_3490a734fc_3.get()
                        local_t2p_l5350_4a07e22c8c_116 = value_116
                        _roots.scopes[-1].append(local_t2p_l5350_4a07e22c8c_116)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    try:
                        value_118 = "enum"
                        value_119 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_118,))
                        local_t2p_l5351_a676dfa5e4_119 = value_119
                        _roots.scopes[-1].append(local_t2p_l5351_a676dfa5e4_119)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_121 = local_t2p_l5337_efac68b55a_4.get()
                            _stmt_stack[-1].append(value_121)
                            value_122 = _Cell(value_121)
                            _stmt_stack[-1].append(value_122)
                            value_123 = _Cell("entries")
                            _stmt_stack[-1].append(value_123)
                            value_124 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_122, value_123)
                            _stmt_stack[-1].append(value_124)
                            local_t2p_l5352_5ca7c58104_124 = value_124
                            _roots.scopes[-1].append(local_t2p_l5352_5ca7c58104_124)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_126 = local_t2p_l5350_4a07e22c8c_116
                            value_127 = _Cell(value_126)
                            _stmt_stack[-1].append(value_127)
                            value_128 = local_t2p_l5351_a676dfa5e4_119
                            value_129 = _Cell(value_128)
                            _stmt_stack[-1].append(value_129)
                            value_130 = local_t2p_l5352_5ca7c58104_124
                            value_131 = _Cell(value_130)
                            _stmt_stack[-1].append(value_131)
                            value_132 = _Cell(True)
                            _stmt_stack[-1].append(value_132)
                            value_133 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsSetKeyMode_350822____ffe83925bb(state, value_127, value_129, value_131, value_132)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_134 = local_t2p_l5352_5ca7c58104_124
                        value_135 = value_134
                    value_136 = _roots.keep(value_135)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                        value_137 = local_t2p_l5336_3490a734fc_3.get()
                        local_t2p_l5353_d39918aefa_137 = value_137
                        _roots.scopes[-1].append(local_t2p_l5353_d39918aefa_137)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    try:
                        value_139 = "options"
                        value_140 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_139,))
                        local_t2p_l5354_0211d10576_140 = value_140
                        _roots.scopes[-1].append(local_t2p_l5354_0211d10576_140)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            with _roots.heap.scope_context:
                                try:
                                    value_142 = _Vector([], 0)
                                    local_t2p_l5355_532a5712cb_142 = _roots.bind(_Cell(value_142))
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_144 = _roots.keep(local_t2p_l5355_532a5712cb_142)
                                    value_145 = _Cell(value_144)
                                    _stmt_stack[-1].append(value_145)
                                    value_146 = local_t2p_l5336_3490a734fc_3.get()
                                    _stmt_stack[-1].append(value_146)
                                    value_147 = _Cell(value_146)
                                    _stmt_stack[-1].append(value_147)
                                    value_148 = _Cell("_zod")
                                    _stmt_stack[-1].append(value_148)
                                    value_149 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_147, value_148)
                                    _stmt_stack[-1].append(value_149)
                                    value_150 = _Cell(value_149)
                                    _stmt_stack[-1].append(value_150)
                                    value_151 = _Cell("values")
                                    _stmt_stack[-1].append(value_151)
                                    value_152 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_150, value_151)
                                    _stmt_stack[-1].append(value_152)
                                    value_153 = _Cell(value_152)
                                    _stmt_stack[-1].append(value_153)
                                    value_154 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsSpreadInto_288579____b1ff4e4db0(state, value_145, value_153)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_155 = _roots.keep(local_t2p_l5355_532a5712cb_142)
                                value_156 = value_155
                            value_157 = _Cell(value_156)
                            _stmt_stack[-1].append(value_157)
                            value_158 = unit_73e301235121.fn_t2p_rt_core_ts_jsArrayNew_64458____3abe00c775(state, value_157)
                            _stmt_stack[-1].append(value_158)
                            local_t2p_l5356_fb27fe4469_158 = value_158
                            _roots.scopes[-1].append(local_t2p_l5356_fb27fe4469_158)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_160 = local_t2p_l5353_d39918aefa_137
                            value_161 = _Cell(value_160)
                            _stmt_stack[-1].append(value_161)
                            value_162 = local_t2p_l5354_0211d10576_140
                            value_163 = _Cell(value_162)
                            _stmt_stack[-1].append(value_163)
                            value_164 = local_t2p_l5356_fb27fe4469_158
                            value_165 = _Cell(value_164)
                            _stmt_stack[-1].append(value_165)
                            value_166 = _Cell(True)
                            _stmt_stack[-1].append(value_166)
                            value_167 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsSetKeyMode_350822____ffe83925bb(state, value_161, value_163, value_165, value_166)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_168 = local_t2p_l5356_fb27fe4469_158
                        value_169 = value_168
                    value_170 = _roots.keep(value_169)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_171 = local_t2p_l5338_58d95f9bbe_8
                value_172 = _Cell(value_171)
                _stmt_stack[-1].append(value_172)
                value_173 = _Cell("Set")
                _stmt_stack[-1].append(value_173)
                value_174 = _Cell(True)
                _stmt_stack[-1].append(value_174)
                value_175 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_173, value_174)
                _stmt_stack[-1].append(value_175)
                value_176 = _Cell(value_175)
                _stmt_stack[-1].append(value_176)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                value_177 = _Cell("Object")
                                _stmt_stack[-1].append(value_177)
                                value_178 = _Cell(True)
                                _stmt_stack[-1].append(value_178)
                                value_179 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_177, value_178)
                                _stmt_stack[-1].append(value_179)
                                local_t2p_l5357_fd85f1ecdc_179 = value_179
                                _roots.scopes[-1].append(local_t2p_l5357_fd85f1ecdc_179)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_181 = local_t2p_l5357_fd85f1ecdc_179
                                value_182 = _Cell(value_181)
                                _stmt_stack[-1].append(value_182)
                                value_183 = "keys"
                                value_184 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_183,))
                                _stmt_stack[-1].append(value_184)
                                value_185 = _Cell(value_184)
                                _stmt_stack[-1].append(value_185)
                                value_186 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_182, value_185)
                                _stmt_stack[-1].append(value_186)
                                local_t2p_l5358_869f1b07d6_186 = value_186
                                _roots.scopes[-1].append(local_t2p_l5358_869f1b07d6_186)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_188 = local_t2p_l5357_fd85f1ecdc_179
                                value_189 = _Cell(value_188)
                                _stmt_stack[-1].append(value_189)
                                value_190 = local_t2p_l5358_869f1b07d6_186
                                value_191 = _Cell(value_190)
                                _stmt_stack[-1].append(value_191)
                                value_192 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_189, value_191)
                                _stmt_stack[-1].append(value_192)
                                local_t2p_l5359_4e81b7e6ae_192 = value_192
                                _roots.scopes[-1].append(local_t2p_l5359_4e81b7e6ae_192)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_194 = local_t2p_l5359_4e81b7e6ae_192
                            value_195 = _Cell(value_194)
                            _stmt_stack[-1].append(value_195)
                            value_196 = local_t2p_l5357_fd85f1ecdc_179
                            value_197 = _Cell(value_196)
                            _stmt_stack[-1].append(value_197)
                            value_198 = local_t2p_l5358_869f1b07d6_186
                            value_199 = _Cell(value_198)
                            _stmt_stack[-1].append(value_199)
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    value_200 = local_t2p_l5337_efac68b55a_4.get()
                                    _stmt_stack[-1].append(value_200)
                                    value_201 = _Cell(value_200)
                                    _stmt_stack[-1].append(value_201)
                                    value_202 = _Cell("entries")
                                    _stmt_stack[-1].append(value_202)
                                    value_203 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_201, value_202)
                                    _stmt_stack[-1].append(value_203)
                                    value_204 = _Cell(value_203)
                                    _stmt_stack[-1].append(value_204)
                                    value_205 = _roots.keep(_Vector([value_204], 1))
                                    local_t2p_l5360_c6fa0303af_205 = _roots.bind(_Cell(value_205))
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_207 = _roots.keep(local_t2p_l5360_c6fa0303af_205)
                                value_208 = value_207
                            value_209 = _Cell(value_208)
                            _stmt_stack[-1].append(value_209)
                            value_210 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_195, value_197, value_199, value_209)
                            _stmt_stack[-1].append(value_210)
                            value_211 = value_210
                        value_212 = _Cell(value_211)
                        _stmt_stack[-1].append(value_212)
                        value_213 = _roots.keep(_Vector([value_212], 1))
                        local_t2p_l5361_a9dfc09665_213 = _roots.bind(_Cell(value_213))
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_215 = _roots.keep(local_t2p_l5361_a9dfc09665_213)
                    value_216 = value_215
                value_217 = _Cell(value_216)
                _stmt_stack[-1].append(value_217)
                value_218 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsConstruct_93031____6c343b9dd2(state, value_176, value_217)
                _stmt_stack[-1].append(value_218)
                value_219 = _Cell(value_218)
                _stmt_stack[-1].append(value_219)
                value_220 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_172, value_219)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                        value_221 = local_t2p_l5336_3490a734fc_3.get()
                        local_t2p_l5362_04d49c2f7f_221 = value_221
                        _roots.scopes[-1].append(local_t2p_l5362_04d49c2f7f_221)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    try:
                        value_223 = "extract"
                        value_224 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_223,))
                        local_t2p_l5363_802d5c9629_224 = value_224
                        _roots.scopes[-1].append(local_t2p_l5363_802d5c9629_224)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_226 = _Cell("")
                            _stmt_stack[-1].append(value_226)
                            value_227 = _Cell(2.0)
                            _stmt_stack[-1].append(value_227)
                            value_228 = _Cell("(values, params) => {\n        const newEntries = {};\n        for (const value of values) {\n            if (keys.has(value)) {\n                newEntries[value] = def.entries[value];\n            }\n            else\n                throw new Error(`Key ${value} not found in enum`);\n        }\n        return new ZodEnum({\n            ...def,\n            checks: [],\n            ...util.normalizeParams(params),\n            entries: newEntries,\n        });\n    }")
                            _stmt_stack[-1].append(value_228)
                            value_229 = _Cell(False)
                            _stmt_stack[-1].append(value_229)
                            value_230 = _Cell(True)
                            _stmt_stack[-1].append(value_230)
                            value_231 = local_t2p_l5337_efac68b55a_4.get()
                            _stmt_stack[-1].append(value_231)
                            value_232 = _Cell(value_231)
                            _stmt_stack[-1].append(value_232)
                            value_233 = local_t2p_l5338_58d95f9bbe_8
                            value_234 = _Cell(value_233)
                            _stmt_stack[-1].append(value_234)
                            def value_235(capture0, capture1):
                                def invoke(argument2, argument3, argument4, argument5):
                                    return unit_2e7fff15e28b.fn____npm_cache_packages_e149b34141797f1bdf_56116e1742(state, capture0, capture1, _Cell(argument2), _Cell(argument3), _Cell(argument4), _Cell(argument5))
                                def clone():
                                    value_236 = capture0.get()
                                    value_237 = _storage._copy_e18b50ad06c684(value_236, True)
                                    value_238 = _Cell(value_237)
                                    value_239 = capture1.get()
                                    value_240 = _Cell(value_239)
                                    return value_235(value_238, value_240)
                                return _Function(unit_2e7fff15e28b.fn____npm_cache_packages_e149b34141797f1bdf_56116e1742, invoke, clone, state._function_code(unit_2e7fff15e28b.fn____npm_cache_packages_e149b34141797f1bdf_56116e1742), (state, capture0, capture1,))
                            value_241 = _roots.keep(value_235(value_232, value_234))
                            value_242 = _Cell(value_241)
                            _stmt_stack[-1].append(value_242)
                            value_243 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSourceCallable_69742____9385e20999(state, value_226, value_227, value_228, value_229, value_230, value_242)
                            _stmt_stack[-1].append(value_243)
                            local_t2p_l5364_da830f4043_243 = value_243
                            _roots.scopes[-1].append(local_t2p_l5364_da830f4043_243)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_245 = local_t2p_l5362_04d49c2f7f_221
                            value_246 = _Cell(value_245)
                            _stmt_stack[-1].append(value_246)
                            value_247 = local_t2p_l5363_802d5c9629_224
                            value_248 = _Cell(value_247)
                            _stmt_stack[-1].append(value_248)
                            value_249 = local_t2p_l5364_da830f4043_243
                            value_250 = _Cell(value_249)
                            _stmt_stack[-1].append(value_250)
                            value_251 = _Cell(True)
                            _stmt_stack[-1].append(value_251)
                            value_252 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsSetKeyMode_350822____ffe83925bb(state, value_246, value_248, value_250, value_251)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_253 = local_t2p_l5364_da830f4043_243
                        value_254 = value_253
                    value_255 = _roots.keep(value_254)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                        value_256 = local_t2p_l5336_3490a734fc_3.get()
                        local_t2p_l5365_0a5b38e574_256 = value_256
                        _roots.scopes[-1].append(local_t2p_l5365_0a5b38e574_256)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    try:
                        value_258 = "exclude"
                        value_259 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_258,))
                        local_t2p_l5366_c4aabee191_259 = value_259
                        _roots.scopes[-1].append(local_t2p_l5366_c4aabee191_259)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_261 = _Cell("")
                            _stmt_stack[-1].append(value_261)
                            value_262 = _Cell(2.0)
                            _stmt_stack[-1].append(value_262)
                            value_263 = _Cell("(values, params) => {\n        const newEntries = { ...def.entries };\n        for (const value of values) {\n            if (keys.has(value)) {\n                delete newEntries[value];\n            }\n            else\n                throw new Error(`Key ${value} not found in enum`);\n        }\n        return new ZodEnum({\n            ...def,\n            checks: [],\n            ...util.normalizeParams(params),\n            entries: newEntries,\n        });\n    }")
                            _stmt_stack[-1].append(value_263)
                            value_264 = _Cell(False)
                            _stmt_stack[-1].append(value_264)
                            value_265 = _Cell(True)
                            _stmt_stack[-1].append(value_265)
                            value_266 = local_t2p_l5337_efac68b55a_4.get()
                            _stmt_stack[-1].append(value_266)
                            value_267 = _Cell(value_266)
                            _stmt_stack[-1].append(value_267)
                            value_268 = local_t2p_l5338_58d95f9bbe_8
                            value_269 = _Cell(value_268)
                            _stmt_stack[-1].append(value_269)
                            def value_270(capture0, capture1):
                                def invoke(argument2, argument3, argument4, argument5):
                                    return unit_a5207ceb8459.fn____npm_cache_packages_e149b34141797f1bdf_7102f2d3c9(state, capture0, capture1, _Cell(argument2), _Cell(argument3), _Cell(argument4), _Cell(argument5))
                                def clone():
                                    value_271 = capture0.get()
                                    value_272 = _storage._copy_e18b50ad06c684(value_271, True)
                                    value_273 = _Cell(value_272)
                                    value_274 = capture1.get()
                                    value_275 = _Cell(value_274)
                                    return value_270(value_273, value_275)
                                return _Function(unit_a5207ceb8459.fn____npm_cache_packages_e149b34141797f1bdf_7102f2d3c9, invoke, clone, state._function_code(unit_a5207ceb8459.fn____npm_cache_packages_e149b34141797f1bdf_7102f2d3c9), (state, capture0, capture1,))
                            value_276 = _roots.keep(value_270(value_267, value_269))
                            value_277 = _Cell(value_276)
                            _stmt_stack[-1].append(value_277)
                            value_278 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSourceCallable_69742____9385e20999(state, value_261, value_262, value_263, value_264, value_265, value_277)
                            _stmt_stack[-1].append(value_278)
                            local_t2p_l5367_c836ffb1b1_278 = value_278
                            _roots.scopes[-1].append(local_t2p_l5367_c836ffb1b1_278)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_280 = local_t2p_l5365_0a5b38e574_256
                            value_281 = _Cell(value_280)
                            _stmt_stack[-1].append(value_281)
                            value_282 = local_t2p_l5366_c4aabee191_259
                            value_283 = _Cell(value_282)
                            _stmt_stack[-1].append(value_283)
                            value_284 = local_t2p_l5367_c836ffb1b1_278
                            value_285 = _Cell(value_284)
                            _stmt_stack[-1].append(value_285)
                            value_286 = _Cell(True)
                            _stmt_stack[-1].append(value_286)
                            value_287 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsSetKeyMode_350822____ffe83925bb(state, value_281, value_283, value_285, value_286)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_288 = local_t2p_l5367_c836ffb1b1_278
                        value_289 = value_288
                    value_290 = _roots.keep(value_289)
            except (_Return, _Thrown) as _stmt_error:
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
                value_291 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _roots.operands[0].append(value_291)
                return value_291
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_aafe559396 = False
def fn____npm_cache_packages_e149b34141797f1bdf_aafe559396(state, local_t2p_l5377_0de2e29741_0, local_t2p_l5378_23d4caefc0_1, local_t2p_l5379_88369b755d_2, local_t2p_l5380_7fc0ae54f1_3):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_aafe559396"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_aafe559396, unit_c2860a9a99e2, unit_c5fed1039dd5
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_aafe559396:
        from pcc_npm_zod.units.v4.classic.schemas_9c70400467.functions import part_1 as unit_c2860a9a99e2
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_aafe559396 = True
    with state._heap.frame(state, (local_t2p_l5377_0de2e29741_0, local_t2p_l5378_23d4caefc0_1, local_t2p_l5379_88369b755d_2, local_t2p_l5380_7fc0ae54f1_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l5380_7fc0ae54f1_3.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l5377_0de2e29741_0.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l5378_23d4caefc0_1.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l5380_7fc0ae54f1_3.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(0.0)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_12, value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = unit_c2860a9a99e2.fn____npm_cache_packages_e149b34141797f1bdf_6aa6f7b1be(state, value_6, value_8, value_10, value_15)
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_0008ef6cbd = False
def fn____npm_cache_packages_e149b34141797f1bdf_0008ef6cbd(state, local_t2p_l5403_0e5704b1fc_0, local_t2p_l5404_0330b41095_1, local_t2p_l5405_f35f4adf76_2, local_t2p_l5406_cfa1b8bb64_3, local_t2p_l5407_60d74f8c91_4):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_0008ef6cbd"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_0008ef6cbd, unit_0afbff367454
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_0008ef6cbd:
        from pcc_npm_zod.units.v4.classic.schemas_9c70400467.functions import part_4 as unit_0afbff367454
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_0008ef6cbd = True
    with state._heap.frame(state, (local_t2p_l5403_0e5704b1fc_0, local_t2p_l5404_0330b41095_1, local_t2p_l5405_f35f4adf76_2, local_t2p_l5406_cfa1b8bb64_3, local_t2p_l5407_60d74f8c91_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_6 = local_t2p_l5403_0e5704b1fc_0.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = local_t2p_l5407_60d74f8c91_4.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = local_t2p_l5404_0330b41095_1.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = local_t2p_l5405_f35f4adf76_2.get()
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = local_t2p_l5406_cfa1b8bb64_3.get()
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = unit_0afbff367454.fn____npm_cache_packages_e149b34141797f1bdf_6be215f460(state, value_7, value_9, value_11, value_13, value_15)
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_8b65b21dca = False
def fn____npm_cache_packages_e149b34141797f1bdf_8b65b21dca(state, local_t2p_l5811_34921ff64f_0, local_t2p_l5812_a796d30556_1, local_t2p_l5813_25bb6f5895_2, local_t2p_l5814_7e99da37cc_3):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_8b65b21dca"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_8b65b21dca, unit_2e7fff15e28b, unit_c5fed1039dd5
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_8b65b21dca:
        from pcc_npm_zod.units.v4.classic.schemas_9c70400467.functions import part_8 as unit_2e7fff15e28b
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_8b65b21dca = True
    with state._heap.frame(state, (local_t2p_l5811_34921ff64f_0, local_t2p_l5812_a796d30556_1, local_t2p_l5813_25bb6f5895_2, local_t2p_l5814_7e99da37cc_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l5814_7e99da37cc_3.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l5811_34921ff64f_0.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l5812_a796d30556_1.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l5814_7e99da37cc_3.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(0.0)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_12, value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = local_t2p_l5814_7e99da37cc_3.get()
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(1.0)
                _stmt_stack[-1].append(value_18)
                value_19 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_17, value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = unit_2e7fff15e28b.fn____npm_cache_packages_e149b34141797f1bdf_6d3ad24a9b(state, value_6, value_8, value_10, value_15, value_20)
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_525d84220a = False
def fn____npm_cache_packages_e149b34141797f1bdf_525d84220a(state, local_t2p_l5929_46f9a87d74_0, local_t2p_l5930_7dd4ae37e9_1, local_t2p_l5931_fa1145bd9d_2, local_t2p_l5932_6cd92c6cc8_3, local_t2p_l5933_486bcfd2ea_4):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_525d84220a"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_525d84220a, unit_232313f05355, unit_5f1acd6a945c, unit_6b5c5ea96b87, unit_978244ecfe9e, unit_a3f5c78ce292, unit_c5fed1039dd5, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f3e69b8f1871
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_525d84220a:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from pcc_npm_zod.units.v4.core import index_0c60495e46 as unit_6b5c5ea96b87
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_525d84220a = True
    with state._heap.frame(state, (local_t2p_l5929_46f9a87d74_0, local_t2p_l5930_7dd4ae37e9_1, local_t2p_l5931_fa1145bd9d_2, local_t2p_l5932_6cd92c6cc8_3, local_t2p_l5933_486bcfd2ea_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_6 = local_t2p_l5929_46f9a87d74_0.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsTypeof_132606____0bac68399c(state, value_7)
                value_9 = value_8
                value_10 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_9,))
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = "function"
                value_13 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_12,))
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = unit_232313f05355.fn_t2p_rt_core_ts_jsStrictEqual_117061____1e7d8e9286(state, value_11, value_14)
                value_16 = value_15
                value_17 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_16,))
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_18)
                if value_19:
                    value_21 = local_t2p_l5929_46f9a87d74_0.get()
                    _stmt_stack[-1].append(value_21)
                    value_22 = _Cell(value_21)
                    _stmt_stack[-1].append(value_22)
                    value_23 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                    _stmt_stack[-1].append(value_23)
                    value_24 = _Cell(value_23)
                    _stmt_stack[-1].append(value_24)
                    with _roots.heap.scope_context:
                        try:
                            value_25 = _Vector([], 0)
                            local_t2p_l5934_98eae58daa_25 = _roots.bind(_Cell(value_25))
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_27 = _roots.keep(local_t2p_l5934_98eae58daa_25)
                        value_28 = value_27
                    value_29 = _Cell(value_28)
                    _stmt_stack[-1].append(value_29)
                    value_30 = _Cell("defaultValue")
                    _stmt_stack[-1].append(value_30)
                    value_31 = _Cell(True)
                    _stmt_stack[-1].append(value_31)
                    value_32 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_22, value_24, value_29, value_30, value_31)
                    _stmt_stack[-1].append(value_32)
                    value_20 = value_32
                else:
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_33 = state.global____npm_cache_packages_e149b34141797f1bdf_add16e8266.get()
                            _stmt_stack[-1].append(value_33)
                            value_34 = _Cell(value_33)
                            _stmt_stack[-1].append(value_34)
                            value_35 = _Cell("util")
                            _stmt_stack[-1].append(value_35)
                            value_36 = _Cell("util")
                            _stmt_stack[-1].append(value_36)
                            value_37 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleReadImp_0de124bd2a(state, value_34, value_35, value_36)
                            _stmt_stack[-1].append(value_37)
                            local_t2p_l5935_e2e5852b2d_37 = value_37
                            _roots.scopes[-1].append(local_t2p_l5935_e2e5852b2d_37)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_39 = local_t2p_l5935_e2e5852b2d_37
                            value_40 = _Cell(value_39)
                            _stmt_stack[-1].append(value_40)
                            value_41 = "shallowClone"
                            value_42 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_41,))
                            _stmt_stack[-1].append(value_42)
                            value_43 = _Cell(value_42)
                            _stmt_stack[-1].append(value_43)
                            value_44 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_40, value_43)
                            _stmt_stack[-1].append(value_44)
                            local_t2p_l5936_243fda5e1d_44 = value_44
                            _roots.scopes[-1].append(local_t2p_l5936_243fda5e1d_44)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_46 = local_t2p_l5935_e2e5852b2d_37
                            value_47 = _Cell(value_46)
                            _stmt_stack[-1].append(value_47)
                            value_48 = local_t2p_l5936_243fda5e1d_44
                            value_49 = _Cell(value_48)
                            _stmt_stack[-1].append(value_49)
                            value_50 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_47, value_49)
                            _stmt_stack[-1].append(value_50)
                            local_t2p_l5937_1c150fbd09_50 = value_50
                            _roots.scopes[-1].append(local_t2p_l5937_1c150fbd09_50)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_52 = local_t2p_l5937_1c150fbd09_50
                        value_53 = _Cell(value_52)
                        _stmt_stack[-1].append(value_53)
                        value_54 = local_t2p_l5935_e2e5852b2d_37
                        value_55 = _Cell(value_54)
                        _stmt_stack[-1].append(value_55)
                        value_56 = local_t2p_l5936_243fda5e1d_44
                        value_57 = _Cell(value_56)
                        _stmt_stack[-1].append(value_57)
                        with _roots.heap.scope_context:
                            try:
                                value_58 = local_t2p_l5929_46f9a87d74_0.get()
                                value_59 = _Cell(value_58)
                                value_60 = _Vector([value_59], 1)
                                local_t2p_l5938_94d185ecb3_60 = _roots.bind(_Cell(value_60))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_62 = _roots.keep(local_t2p_l5938_94d185ecb3_60)
                            value_63 = value_62
                        value_64 = _Cell(value_63)
                        _stmt_stack[-1].append(value_64)
                        value_65 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_53, value_55, value_57, value_64)
                        _stmt_stack[-1].append(value_65)
                        value_66 = value_65
                    value_20 = value_66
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
            try:
                value_67 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _roots.operands[0].append(value_67)
                return value_67
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_fffc5387e3 = False
def fn____npm_cache_packages_e149b34141797f1bdf_fffc5387e3(state, local_t2p_l5955_4ddfcebb91_0, local_t2p_l5956_10c42a55f1_1, local_t2p_l5957_f9877b8d1f_2, local_t2p_l5958_5271bf52e9_3, local_t2p_l5959_1dca8df7aa_4):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_fffc5387e3"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_fffc5387e3, unit_2e7fff15e28b, unit_c5fed1039dd5
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_fffc5387e3:
        from pcc_npm_zod.units.v4.classic.schemas_9c70400467.functions import part_8 as unit_2e7fff15e28b
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_fffc5387e3 = True
    with state._heap.frame(state, (local_t2p_l5955_4ddfcebb91_0, local_t2p_l5956_10c42a55f1_1, local_t2p_l5957_f9877b8d1f_2, local_t2p_l5958_5271bf52e9_3, local_t2p_l5959_1dca8df7aa_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_6 = local_t2p_l5955_4ddfcebb91_0.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = local_t2p_l5959_1dca8df7aa_4.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = local_t2p_l5956_10c42a55f1_1.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = local_t2p_l5957_f9877b8d1f_2.get()
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = local_t2p_l5959_1dca8df7aa_4.get()
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(0.0)
                _stmt_stack[-1].append(value_16)
                value_17 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_15, value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = local_t2p_l5959_1dca8df7aa_4.get()
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell(1.0)
                _stmt_stack[-1].append(value_21)
                value_22 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_20, value_21)
                _stmt_stack[-1].append(value_22)
                value_23 = _Cell(value_22)
                _stmt_stack[-1].append(value_23)
                value_24 = local_t2p_l5959_1dca8df7aa_4.get()
                _stmt_stack[-1].append(value_24)
                value_25 = _Cell(value_24)
                _stmt_stack[-1].append(value_25)
                value_26 = _Cell(2.0)
                _stmt_stack[-1].append(value_26)
                value_27 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_25, value_26)
                _stmt_stack[-1].append(value_27)
                value_28 = _Cell(value_27)
                _stmt_stack[-1].append(value_28)
                value_29 = unit_2e7fff15e28b.fn____npm_cache_packages_e149b34141797f1bdf_79f8123ba9(state, value_7, value_9, value_11, value_13, value_18, value_23, value_28)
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_31b7dbf040 = False
def fn____npm_cache_packages_e149b34141797f1bdf_31b7dbf040(state, local_t2p_l6203_413ec9eed4_0, local_t2p_l6204_98ec5b9c5f_1, local_t2p_l6205_7804cefe6d_2, local_t2p_l6206_81fd9314b8_3, local_t2p_l6207_f8b2ecca90_4, local_t2p_l6208_86c09f50de_5, local_t2p_l6209_35c971d0eb_6):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_31b7dbf040"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_31b7dbf040, unit_0ff292b212bb, unit_5f1acd6a945c, unit_a3f5c78ce292, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f3e69b8f1871
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_31b7dbf040:
        from pcc_npm_zod.units.v4.core import json_schema_processors_4f9652e92f as unit_0ff292b212bb
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_31b7dbf040 = True
    with state._heap.frame(state, (local_t2p_l6203_413ec9eed4_0, local_t2p_l6204_98ec5b9c5f_1, local_t2p_l6205_7804cefe6d_2, local_t2p_l6206_81fd9314b8_3, local_t2p_l6207_f8b2ecca90_4, local_t2p_l6208_86c09f50de_5, local_t2p_l6209_35c971d0eb_6,)) as _roots:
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
                        local_t2p_l6210_03ff6ea5c9_10 = value_10
                        _roots.scopes[-1].append(local_t2p_l6210_03ff6ea5c9_10)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_12 = local_t2p_l6210_03ff6ea5c9_10
                        value_13 = _Cell(value_12)
                        _stmt_stack[-1].append(value_13)
                        value_14 = "readonlyProcessor"
                        value_15 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_14,))
                        _stmt_stack[-1].append(value_15)
                        value_16 = _Cell(value_15)
                        _stmt_stack[-1].append(value_16)
                        value_17 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_13, value_16)
                        _stmt_stack[-1].append(value_17)
                        local_t2p_l6211_e9c476ead8_17 = value_17
                        _roots.scopes[-1].append(local_t2p_l6211_e9c476ead8_17)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_19 = local_t2p_l6210_03ff6ea5c9_10
                        value_20 = _Cell(value_19)
                        _stmt_stack[-1].append(value_20)
                        value_21 = local_t2p_l6211_e9c476ead8_17
                        value_22 = _Cell(value_21)
                        _stmt_stack[-1].append(value_22)
                        value_23 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_20, value_22)
                        _stmt_stack[-1].append(value_23)
                        local_t2p_l6212_4b5d2f00ab_23 = value_23
                        _roots.scopes[-1].append(local_t2p_l6212_4b5d2f00ab_23)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_25 = local_t2p_l6212_4b5d2f00ab_23
                    value_26 = _Cell(value_25)
                    _stmt_stack[-1].append(value_26)
                    value_27 = local_t2p_l6210_03ff6ea5c9_10
                    value_28 = _Cell(value_27)
                    _stmt_stack[-1].append(value_28)
                    value_29 = local_t2p_l6211_e9c476ead8_17
                    value_30 = _Cell(value_29)
                    _stmt_stack[-1].append(value_30)
                    with _roots.heap.scope_context:
                        try:
                            value_31 = local_t2p_l6203_413ec9eed4_0.get()
                            value_32 = _Cell(value_31)
                            value_33 = local_t2p_l6207_f8b2ecca90_4.get()
                            value_34 = _Cell(value_33)
                            value_35 = local_t2p_l6208_86c09f50de_5.get()
                            value_36 = _Cell(value_35)
                            value_37 = local_t2p_l6209_35c971d0eb_6.get()
                            value_38 = _Cell(value_37)
                            value_39 = _Vector([value_32, value_34, value_36, value_38], 4)
                            local_t2p_l6213_dc96cee669_39 = _roots.bind(_Cell(value_39))
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_41 = _roots.keep(local_t2p_l6213_dc96cee669_39)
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_3b98837487 = False
def fn____npm_cache_packages_e149b34141797f1bdf_3b98837487(state, local_t2p_l6298_a5fed31144_0, local_t2p_l6299_5a566a98c9_1, local_t2p_l6300_ddaf82ab3c_2, local_t2p_l6301_baf9c6ab79_3, local_t2p_l6302_ae1f1e7b35_4):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_3b98837487"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_3b98837487, unit_828088ed5a09, unit_c5fed1039dd5
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_3b98837487:
        from pcc_npm_zod.units.v4.classic.schemas_9c70400467.functions import part_d as unit_828088ed5a09
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_3b98837487 = True
    with state._heap.frame(state, (local_t2p_l6298_a5fed31144_0, local_t2p_l6299_5a566a98c9_1, local_t2p_l6300_ddaf82ab3c_2, local_t2p_l6301_baf9c6ab79_3, local_t2p_l6302_ae1f1e7b35_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_6 = local_t2p_l6298_a5fed31144_0.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = local_t2p_l6302_ae1f1e7b35_4.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = local_t2p_l6299_5a566a98c9_1.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = local_t2p_l6300_ddaf82ab3c_2.get()
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = local_t2p_l6302_ae1f1e7b35_4.get()
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(0.0)
                _stmt_stack[-1].append(value_16)
                value_17 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_15, value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = local_t2p_l6302_ae1f1e7b35_4.get()
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell(1.0)
                _stmt_stack[-1].append(value_21)
                value_22 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_20, value_21)
                _stmt_stack[-1].append(value_22)
                value_23 = _Cell(value_22)
                _stmt_stack[-1].append(value_23)
                value_24 = local_t2p_l6302_ae1f1e7b35_4.get()
                _stmt_stack[-1].append(value_24)
                value_25 = _Cell(value_24)
                _stmt_stack[-1].append(value_25)
                value_26 = _Cell(2.0)
                _stmt_stack[-1].append(value_26)
                value_27 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_25, value_26)
                _stmt_stack[-1].append(value_27)
                value_28 = _Cell(value_27)
                _stmt_stack[-1].append(value_28)
                value_29 = unit_828088ed5a09.fn____npm_cache_packages_e149b34141797f1bdf_cdddae2e3d(state, value_7, value_9, value_11, value_13, value_18, value_23, value_28)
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_5002d3b086 = False
def fn____npm_cache_packages_e149b34141797f1bdf_5002d3b086(state, local_t2p_l6403_e4c9eb5b35_0, local_t2p_l6404_a9ebb170b3_1, local_t2p_l6405_03316d618e_2, local_t2p_l6406_97d3c15d78_3, local_t2p_l6407_eb865fe1e5_4):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_5002d3b086"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_5002d3b086, unit_00eb3e0eb282, unit_4d89f1d7a209, unit_5f1acd6a945c, unit_6b5c5ea96b87, unit_7b3fe7ddb961, unit_a3f5c78ce292, unit_ac73ed8aef22, unit_b340f7e42b41, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f3e69b8f1871, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_5002d3b086:
        from pcc_npm_zod.units.v4.classic import schemas_9c70400467 as unit_00eb3e0eb282
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from pcc_npm_zod.units.v4.core import index_0c60495e46 as unit_6b5c5ea96b87
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_npm_zod.units.v4.classic.schemas_9c70400467.functions import part_f as unit_b340f7e42b41
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_5002d3b086 = True
    with state._heap.frame(state, (local_t2p_l6403_e4c9eb5b35_0, local_t2p_l6404_a9ebb170b3_1, local_t2p_l6405_03316d618e_2, local_t2p_l6406_97d3c15d78_3, local_t2p_l6407_eb865fe1e5_4,)) as _roots:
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
                        value_10 = _Cell("$ZodFunction")
                        _stmt_stack[-1].append(value_10)
                        value_11 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_9, value_10)
                        _stmt_stack[-1].append(value_11)
                        local_t2p_l6408_f06e313bcf_11 = value_11
                        _roots.scopes[-1].append(local_t2p_l6408_f06e313bcf_11)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_13 = local_t2p_l6408_f06e313bcf_11
                        value_14 = _Cell(value_13)
                        _stmt_stack[-1].append(value_14)
                        value_15 = "init"
                        value_16 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_15,))
                        _stmt_stack[-1].append(value_16)
                        value_17 = _Cell(value_16)
                        _stmt_stack[-1].append(value_17)
                        value_18 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_14, value_17)
                        _stmt_stack[-1].append(value_18)
                        local_t2p_l6409_2449cbb814_18 = value_18
                        _roots.scopes[-1].append(local_t2p_l6409_2449cbb814_18)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_20 = local_t2p_l6408_f06e313bcf_11
                        value_21 = _Cell(value_20)
                        _stmt_stack[-1].append(value_21)
                        value_22 = local_t2p_l6409_2449cbb814_18
                        value_23 = _Cell(value_22)
                        _stmt_stack[-1].append(value_23)
                        value_24 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_21, value_23)
                        _stmt_stack[-1].append(value_24)
                        local_t2p_l6410_539d149342_24 = value_24
                        _roots.scopes[-1].append(local_t2p_l6410_539d149342_24)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_26 = local_t2p_l6410_539d149342_24
                    value_27 = _Cell(value_26)
                    _stmt_stack[-1].append(value_27)
                    value_28 = local_t2p_l6408_f06e313bcf_11
                    value_29 = _Cell(value_28)
                    _stmt_stack[-1].append(value_29)
                    value_30 = local_t2p_l6409_2449cbb814_18
                    value_31 = _Cell(value_30)
                    _stmt_stack[-1].append(value_31)
                    with _roots.heap.scope_context:
                        try:
                            value_32 = local_t2p_l6406_97d3c15d78_3.get()
                            value_33 = _Cell(value_32)
                            value_34 = local_t2p_l6407_eb865fe1e5_4.get()
                            value_35 = _Cell(value_34)
                            value_36 = _Vector([value_33, value_35], 2)
                            local_t2p_l6411_cef7b3cde4_36 = _roots.bind(_Cell(value_36))
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_38 = _roots.keep(local_t2p_l6411_cef7b3cde4_36)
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
                        local_t2p_l6412_84099ccb17_46 = value_46
                        _roots.scopes[-1].append(local_t2p_l6412_84099ccb17_46)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_48 = local_t2p_l6412_84099ccb17_46
                        value_49 = _Cell(value_48)
                        _stmt_stack[-1].append(value_49)
                        value_50 = "init"
                        value_51 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_50,))
                        _stmt_stack[-1].append(value_51)
                        value_52 = _Cell(value_51)
                        _stmt_stack[-1].append(value_52)
                        value_53 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_49, value_52)
                        _stmt_stack[-1].append(value_53)
                        local_t2p_l6413_823b2a097c_53 = value_53
                        _roots.scopes[-1].append(local_t2p_l6413_823b2a097c_53)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_55 = local_t2p_l6412_84099ccb17_46
                        value_56 = _Cell(value_55)
                        _stmt_stack[-1].append(value_56)
                        value_57 = local_t2p_l6413_823b2a097c_53
                        value_58 = _Cell(value_57)
                        _stmt_stack[-1].append(value_58)
                        value_59 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_56, value_58)
                        _stmt_stack[-1].append(value_59)
                        local_t2p_l6414_64284d0821_59 = value_59
                        _roots.scopes[-1].append(local_t2p_l6414_64284d0821_59)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_61 = local_t2p_l6414_64284d0821_59
                    value_62 = _Cell(value_61)
                    _stmt_stack[-1].append(value_62)
                    value_63 = local_t2p_l6412_84099ccb17_46
                    value_64 = _Cell(value_63)
                    _stmt_stack[-1].append(value_64)
                    value_65 = local_t2p_l6413_823b2a097c_53
                    value_66 = _Cell(value_65)
                    _stmt_stack[-1].append(value_66)
                    with _roots.heap.scope_context:
                        try:
                            value_67 = local_t2p_l6406_97d3c15d78_3.get()
                            value_68 = _Cell(value_67)
                            value_69 = local_t2p_l6407_eb865fe1e5_4.get()
                            value_70 = _Cell(value_69)
                            value_71 = _Vector([value_68, value_70], 2)
                            local_t2p_l6415_705a115dac_71 = _roots.bind(_Cell(value_71))
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_73 = _roots.keep(local_t2p_l6415_705a115dac_71)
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
                        value_78 = local_t2p_l6406_97d3c15d78_3.get()
                        _stmt_stack[-1].append(value_78)
                        value_79 = _Cell(value_78)
                        _stmt_stack[-1].append(value_79)
                        value_80 = _Cell("_zod")
                        _stmt_stack[-1].append(value_80)
                        value_81 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_79, value_80)
                        _stmt_stack[-1].append(value_81)
                        local_t2p_l6416_aebafea8c6_81 = value_81
                        _roots.scopes[-1].append(local_t2p_l6416_aebafea8c6_81)
                    except (_Return, _Thrown) as _stmt_error:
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
                        local_t2p_l6417_346c26da05_84 = value_84
                        _roots.scopes[-1].append(local_t2p_l6417_346c26da05_84)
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
                            value_88 = _Cell("(ctx, json, params) => processors.functionProcessor(inst, ctx, json, params)")
                            _stmt_stack[-1].append(value_88)
                            value_89 = _Cell(False)
                            _stmt_stack[-1].append(value_89)
                            value_90 = _Cell(True)
                            _stmt_stack[-1].append(value_90)
                            value_91 = local_t2p_l6406_97d3c15d78_3.get()
                            _stmt_stack[-1].append(value_91)
                            value_92 = _Cell(value_91)
                            _stmt_stack[-1].append(value_92)
                            def value_93(capture0):
                                def invoke(argument1, argument2, argument3, argument4):
                                    return unit_b340f7e42b41.fn____npm_cache_packages_e149b34141797f1bdf_99b499feb2(state, capture0, _Cell(argument1), _Cell(argument2), _Cell(argument3), _Cell(argument4))
                                def clone():
                                    value_94 = capture0.get()
                                    value_95 = _storage._copy_e18b50ad06c684(value_94, True)
                                    value_96 = _Cell(value_95)
                                    return value_93(value_96)
                                return _Function(unit_b340f7e42b41.fn____npm_cache_packages_e149b34141797f1bdf_99b499feb2, invoke, clone, state._function_code(unit_b340f7e42b41.fn____npm_cache_packages_e149b34141797f1bdf_99b499feb2), (state, capture0,))
                            value_97 = _roots.keep(value_93(value_92))
                            value_98 = _Cell(value_97)
                            _stmt_stack[-1].append(value_98)
                            value_99 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSourceCallable_69742____9385e20999(state, value_86, value_87, value_88, value_89, value_90, value_98)
                            _stmt_stack[-1].append(value_99)
                            local_t2p_l6418_178bdb92fd_99 = value_99
                            _roots.scopes[-1].append(local_t2p_l6418_178bdb92fd_99)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_101 = local_t2p_l6416_aebafea8c6_81
                            value_102 = _Cell(value_101)
                            _stmt_stack[-1].append(value_102)
                            value_103 = local_t2p_l6417_346c26da05_84
                            value_104 = _Cell(value_103)
                            _stmt_stack[-1].append(value_104)
                            value_105 = local_t2p_l6418_178bdb92fd_99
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
                        value_109 = local_t2p_l6418_178bdb92fd_99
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_48ced2175b = False
def fn____npm_cache_packages_e149b34141797f1bdf_48ced2175b(state, local_t2p_l6636_1ddbc12240_0, local_t2p_l6637_b4f278170d_1, local_t2p_l6638_7d213eda16_2, local_t2p_l6639_336b099077_3):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_48ced2175b"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_48ced2175b, unit_8919bab78af2, unit_c5fed1039dd5
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_48ced2175b:
        from pcc_npm_zod.units.v4.classic.schemas_9c70400467.functions import part_7 as unit_8919bab78af2
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_48ced2175b = True
    with state._heap.frame(state, (local_t2p_l6636_1ddbc12240_0, local_t2p_l6637_b4f278170d_1, local_t2p_l6638_7d213eda16_2, local_t2p_l6639_336b099077_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l6637_b4f278170d_1.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l6639_336b099077_3.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l6636_1ddbc12240_0.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l6639_336b099077_3.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(0.0)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_12, value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = unit_8919bab78af2.fn____npm_cache_packages_e149b34141797f1bdf_1d2fd14a4c(state, value_6, value_8, value_10, value_15)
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_49c5de372c = False
def fn____npm_cache_packages_e149b34141797f1bdf_49c5de372c(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_49c5de372c"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_49c5de372c, unit_00eb3e0eb282
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_49c5de372c:
        from pcc_npm_zod.units.v4.classic import schemas_9c70400467 as unit_00eb3e0eb282
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_49c5de372c = True
    with state._heap.lock:
        _leaf_result = None
        try:
            value_1 = state.global____npm_cache_packages_e149b34141797f1bdf_017f092586.get()
            _leaf_result = value_1
            return _leaf_result
        finally:
            state._heap.poll((state, _leaf_result))

_linked_fn____npm_cache_packages_e149b34141797f1bdf_7430d2058b = False
def fn____npm_cache_packages_e149b34141797f1bdf_7430d2058b(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_7430d2058b"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_7430d2058b, unit_8919bab78af2, unit_8bbb157562b1
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_7430d2058b:
        from pcc_npm_zod.units.v4.classic.schemas_9c70400467.functions import part_7 as unit_8919bab78af2
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_7430d2058b = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = _Cell("___npm_cache_packages_e149b34141797f1bdf7181e56e30667a353ec3e85b0e7585c78692f24071ee73c11dc3b64aa3dba401bcb276dd83e5ec7b8a5179f47df2182316020c088fd484_package_v4_classic_schemas_js:26881")
                _stmt_stack[-1].append(value_1)
                value_2 = _Cell("never")
                _stmt_stack[-1].append(value_2)
                value_3 = _Cell(1.0)
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell("function never(params) {\n    return core._never(ZodNever, params);\n}")
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(True)
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(True)
                _stmt_stack[-1].append(value_6)
                def value_7():
                    def invoke(argument0, argument1, argument2, argument3):
                        return unit_8919bab78af2.fn____npm_cache_packages_e149b34141797f1bdf_c48549c1fc(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                    def clone():
                        return value_7()
                    return _Function(unit_8919bab78af2.fn____npm_cache_packages_e149b34141797f1bdf_c48549c1fc, invoke, clone, state._function_code(unit_8919bab78af2.fn____npm_cache_packages_e149b34141797f1bdf_c48549c1fc), (state, ))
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_798ac6d7ec = False
def fn____npm_cache_packages_e149b34141797f1bdf_798ac6d7ec(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_798ac6d7ec"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_798ac6d7ec, unit_00eb3e0eb282
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_798ac6d7ec:
        from pcc_npm_zod.units.v4.classic import schemas_9c70400467 as unit_00eb3e0eb282
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_798ac6d7ec = True
    with state._heap.lock:
        _leaf_result = None
        try:
            value_1 = state.global____npm_cache_packages_e149b34141797f1bdf_0507682ad8.get()
            _leaf_result = value_1
            return _leaf_result
        finally:
            state._heap.poll((state, _leaf_result))

_linked_fn____npm_cache_packages_e149b34141797f1bdf_e768e1b627 = False
def fn____npm_cache_packages_e149b34141797f1bdf_e768e1b627(state, local_t2p_l6772_306abe0742_0, local_t2p_l6773_ccdbe55ef7_1, local_t2p_l6774_7ebf8592ae_2, local_t2p_l6775_eb6e064cd6_3):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_e768e1b627"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_e768e1b627, unit_0afbff367454, unit_c5fed1039dd5
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_e768e1b627:
        from pcc_npm_zod.units.v4.classic.schemas_9c70400467.functions import part_4 as unit_0afbff367454
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_e768e1b627 = True
    with state._heap.frame(state, (local_t2p_l6772_306abe0742_0, local_t2p_l6773_ccdbe55ef7_1, local_t2p_l6774_7ebf8592ae_2, local_t2p_l6775_eb6e064cd6_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l6773_ccdbe55ef7_1.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l6775_eb6e064cd6_3.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l6772_306abe0742_0.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l6775_eb6e064cd6_3.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(0.0)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_12, value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = local_t2p_l6775_eb6e064cd6_3.get()
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(1.0)
                _stmt_stack[-1].append(value_18)
                value_19 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_17, value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = unit_0afbff367454.fn____npm_cache_packages_e149b34141797f1bdf_cf3db65e50(state, value_6, value_8, value_10, value_15, value_20)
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_8eceeb2e7d = False
def fn____npm_cache_packages_e149b34141797f1bdf_8eceeb2e7d(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_8eceeb2e7d"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_8eceeb2e7d, unit_2e7fff15e28b, unit_8bbb157562b1
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_8eceeb2e7d:
        from pcc_npm_zod.units.v4.classic.schemas_9c70400467.functions import part_8 as unit_2e7fff15e28b
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_8eceeb2e7d = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = _Cell("___npm_cache_packages_e149b34141797f1bdf7181e56e30667a353ec3e85b0e7585c78692f24071ee73c11dc3b64aa3dba401bcb276dd83e5ec7b8a5179f47df2182316020c088fd484_package_v4_classic_schemas_js:39467")
                _stmt_stack[-1].append(value_1)
                value_2 = _Cell("nativeEnum")
                _stmt_stack[-1].append(value_2)
                value_3 = _Cell(2.0)
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell("function nativeEnum(entries, params) {\n    return new ZodEnum({\n        type: \"enum\",\n        entries,\n        ...util.normalizeParams(params),\n    });\n}")
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(True)
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(True)
                _stmt_stack[-1].append(value_6)
                def value_7():
                    def invoke(argument0, argument1, argument2, argument3):
                        return unit_2e7fff15e28b.fn____npm_cache_packages_e149b34141797f1bdf_4ba6283ade(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                    def clone():
                        return value_7()
                    return _Function(unit_2e7fff15e28b.fn____npm_cache_packages_e149b34141797f1bdf_4ba6283ade, invoke, clone, state._function_code(unit_2e7fff15e28b.fn____npm_cache_packages_e149b34141797f1bdf_4ba6283ade), (state, ))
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_08fca0082f = False
def fn____npm_cache_packages_e149b34141797f1bdf_08fca0082f(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_08fca0082f"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_08fca0082f, unit_00eb3e0eb282
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_08fca0082f:
        from pcc_npm_zod.units.v4.classic import schemas_9c70400467 as unit_00eb3e0eb282
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_08fca0082f = True
    with state._heap.lock:
        _leaf_result = None
        try:
            value_1 = state.global____npm_cache_packages_e149b34141797f1bdf_713ba262d4.get()
            _leaf_result = value_1
            return _leaf_result
        finally:
            state._heap.poll((state, _leaf_result))

_linked_fn____npm_cache_packages_e149b34141797f1bdf_7288c14b27 = False
def fn____npm_cache_packages_e149b34141797f1bdf_7288c14b27(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_7288c14b27"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_7288c14b27, unit_00eb3e0eb282
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_7288c14b27:
        from pcc_npm_zod.units.v4.classic import schemas_9c70400467 as unit_00eb3e0eb282
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_7288c14b27 = True
    with state._heap.lock:
        _leaf_result = None
        try:
            value_1 = state.global____npm_cache_packages_e149b34141797f1bdf_ef49421e83.get()
            _leaf_result = value_1
            return _leaf_result
        finally:
            state._heap.poll((state, _leaf_result))

_linked_fn____npm_cache_packages_e149b34141797f1bdf_6d1ad26144 = False
def fn____npm_cache_packages_e149b34141797f1bdf_6d1ad26144(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_6d1ad26144"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_6d1ad26144, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_6d1ad26144:
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_6d1ad26144 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = _Cell("_ZodString")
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_88a85b34af = False
def fn____npm_cache_packages_e149b34141797f1bdf_88a85b34af(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_88a85b34af"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_88a85b34af, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_88a85b34af:
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_88a85b34af = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = _Cell("ZodStringFormat")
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_8342125eda = False
def fn____npm_cache_packages_e149b34141797f1bdf_8342125eda(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_8342125eda"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_8342125eda, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_8342125eda:
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_8342125eda = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = _Cell("ZodIBAN")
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
