# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_npm_zod._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_npm_zod import _values as _storage
_linked_fn____npm_cache_packages_e149b34141797f1bdf_6d94ddd4a0 = False
def fn____npm_cache_packages_e149b34141797f1bdf_6d94ddd4a0(state, local_t2p_l163_2b47db7f96_0, local_t2p_l164_eedf7b2887_1, local_t2p_l165_e9f40e69ab_2, local_t2p_l166_17780fbaaa_3):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_6d94ddd4a0"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_6d94ddd4a0, unit_7b3fe7ddb961, unit_8bbb157562b1, unit_a28d0c353178, unit_d79bc5f7d0bd
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_6d94ddd4a0:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_6d94ddd4a0 = True
    with state._heap.frame(state, (local_t2p_l163_2b47db7f96_0, local_t2p_l164_eedf7b2887_1, local_t2p_l165_e9f40e69ab_2, local_t2p_l166_17780fbaaa_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l165_e9f40e69ab_2.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l164_eedf7b2887_1.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                with _roots.heap.scope_context:
                    try:
                        value_9 = "Cannot parse a reference cycle that closes through a transform"
                        value_10 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_9,))
                        value_11 = _Cell(value_10)
                        value_12 = _Vector([value_11], 1)
                        local_t2p_l167_539316a31d_12 = _roots.bind(_Cell(value_12))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_14 = _roots.keep(local_t2p_l167_539316a31d_12)
                    value_15 = value_14
                value_16 = _Cell(value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = local_t2p_l163_2b47db7f96_0.get()
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = local_t2p_l166_17780fbaaa_3.get()
                _stmt_stack[-1].append(value_21)
                value_22 = _Cell(value_21)
                _stmt_stack[-1].append(value_22)
                value_23 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsSuperConstructValueAt_9_2b37688e2b(state, value_6, value_8, value_16, value_20, value_22)
                _stmt_stack[-1].append(value_23)
                local_t2p_l164_eedf7b2887_1.value = value_23
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                        value_24 = local_t2p_l164_eedf7b2887_1.get()
                        local_t2p_l168_b0cb593167_24 = value_24
                        _roots.scopes[-1].append(local_t2p_l168_b0cb593167_24)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    try:
                        value_26 = "name"
                        value_27 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_26,))
                        local_t2p_l169_cfb1510321_27 = value_27
                        _roots.scopes[-1].append(local_t2p_l169_cfb1510321_27)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    with _roots.heap.scope_context:
                        try:
                            value_29 = "ZodCyclicError"
                            value_30 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_29,))
                            local_t2p_l170_ee05324780_30 = value_30
                            _roots.scopes[-1].append(local_t2p_l170_ee05324780_30)
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_32 = local_t2p_l168_b0cb593167_24
                            value_33 = _Cell(value_32)
                            _stmt_stack[-1].append(value_33)
                            value_34 = local_t2p_l169_cfb1510321_27
                            value_35 = _Cell(value_34)
                            _stmt_stack[-1].append(value_35)
                            value_36 = local_t2p_l170_ee05324780_30
                            value_37 = _Cell(value_36)
                            _stmt_stack[-1].append(value_37)
                            value_38 = _Cell(True)
                            _stmt_stack[-1].append(value_38)
                            value_39 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsSetKeyMode_350822____ffe83925bb(state, value_33, value_35, value_37, value_38)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_40 = local_t2p_l170_ee05324780_30
                        value_41 = value_40
                    value_42 = _roots.keep(value_41)
            except (_Return, _Thrown) as _stmt_error:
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
                value_43 = local_t2p_l164_eedf7b2887_1.get()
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_67cdcb1e6c = False
def fn____npm_cache_packages_e149b34141797f1bdf_67cdcb1e6c(state, local_t2p_l213_82c75efeee_0, local_t2p_l214_0cab2ba1c0_1, local_t2p_l215_d22d0faa12_2, local_t2p_l216_8c17a7d239_3, local_t2p_l217_b4ca42f6f8_4, local_t2p_l218_d0778f7314_5, local_t2p_l219_02df5149c4_6):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_67cdcb1e6c"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_67cdcb1e6c, unit_232313f05355, unit_2b68c174cbd6, unit_8b34cb6ffd73, unit_8bbb157562b1, unit_978244ecfe9e, unit_9cf40e83cb9a, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac73ed8aef22, unit_d79bc5f7d0bd, unit_de618a50001c, unit_eb829ee37b31, unit_f27a6b9cd6f7, unit_f3e69b8f1871, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_67cdcb1e6c:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_npm_zod.units.v4.core.memoizer_1af7200af7.functions import part_7 as unit_2b68c174cbd6
        from pcc_npm_zod.units.v4.core import memoizer_1af7200af7 as unit_8b34cb6ffd73
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_67cdcb1e6c = True
    with state._heap.frame(state, (local_t2p_l213_82c75efeee_0, local_t2p_l214_0cab2ba1c0_1, local_t2p_l215_d22d0faa12_2, local_t2p_l216_8c17a7d239_3, local_t2p_l217_b4ca42f6f8_4, local_t2p_l218_d0778f7314_5, local_t2p_l219_02df5149c4_6,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_8 = _Cell("answer")
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(True)
                _stmt_stack[-1].append(value_9)
                value_10 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_8, value_9)
                _stmt_stack[-1].append(value_10)
                local_t2p_l220_e44eb8cb0e_10 = _roots.bind(_Cell(value_10))
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_12 = local_t2p_l220_e44eb8cb0e_10.get()
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = state.global____npm_cache_packages_e149b34141797f1bdf_39a64324ee.get()
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell("NONE")
                _stmt_stack[-1].append(value_16)
                value_17 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_15, value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_13, value_18)
            except (_Return, _Thrown) as _stmt_error:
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
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                value_20 = _Cell("Reflect")
                                _stmt_stack[-1].append(value_20)
                                value_21 = _Cell(True)
                                _stmt_stack[-1].append(value_21)
                                value_22 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_20, value_21)
                                _stmt_stack[-1].append(value_22)
                                local_t2p_l221_d6c300ab65_22 = value_22
                                _roots.scopes[-1].append(local_t2p_l221_d6c300ab65_22)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_24 = local_t2p_l221_d6c300ab65_22
                                value_25 = _Cell(value_24)
                                _stmt_stack[-1].append(value_25)
                                value_26 = "ownKeys"
                                value_27 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_26,))
                                _stmt_stack[-1].append(value_27)
                                value_28 = _Cell(value_27)
                                _stmt_stack[-1].append(value_28)
                                value_29 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_25, value_28)
                                _stmt_stack[-1].append(value_29)
                                local_t2p_l222_6f0d581dde_29 = value_29
                                _roots.scopes[-1].append(local_t2p_l222_6f0d581dde_29)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_31 = local_t2p_l221_d6c300ab65_22
                                value_32 = _Cell(value_31)
                                _stmt_stack[-1].append(value_32)
                                value_33 = local_t2p_l222_6f0d581dde_29
                                value_34 = _Cell(value_33)
                                _stmt_stack[-1].append(value_34)
                                value_35 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_32, value_34)
                                _stmt_stack[-1].append(value_35)
                                local_t2p_l223_5ab93ccfa9_35 = value_35
                                _roots.scopes[-1].append(local_t2p_l223_5ab93ccfa9_35)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_37 = local_t2p_l223_5ab93ccfa9_35
                            value_38 = _Cell(value_37)
                            _stmt_stack[-1].append(value_38)
                            value_39 = local_t2p_l221_d6c300ab65_22
                            value_40 = _Cell(value_39)
                            _stmt_stack[-1].append(value_40)
                            value_41 = local_t2p_l222_6f0d581dde_29
                            value_42 = _Cell(value_41)
                            _stmt_stack[-1].append(value_42)
                            with _roots.heap.scope_context:
                                try:
                                    value_43 = local_t2p_l218_d0778f7314_5.get()
                                    value_44 = _Cell(value_43)
                                    value_45 = _Vector([value_44], 1)
                                    local_t2p_l224_cf6aece5de_45 = _roots.bind(_Cell(value_45))
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_47 = _roots.keep(local_t2p_l224_cf6aece5de_45)
                                value_48 = value_47
                            value_49 = _Cell(value_48)
                            _stmt_stack[-1].append(value_49)
                            value_50 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_38, value_40, value_42, value_49)
                            _stmt_stack[-1].append(value_50)
                            value_51 = value_50
                        value_52 = _Cell(value_51)
                        _stmt_stack[-1].append(value_52)
                        value_53 = unit_de618a50001c.fn_t2p_rt_core_ts_jsForOfStart_282654____0e673d8674(state, value_52)
                        _stmt_stack[-1].append(value_53)
                        local_t2p_l225_a8efe57cb0_53 = _roots.bind(_Cell(value_53))
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_55 = local_t2p_l225_a8efe57cb0_53.get()
                        _stmt_stack[-1].append(value_55)
                        value_56 = _Cell(value_55)
                        _stmt_stack[-1].append(value_56)
                        value_57 = _Cell(0.0)
                        _stmt_stack[-1].append(value_57)
                        value_58 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsForOfNext_285968____797d5c4ddc(state, value_56, value_57)
                        local_t2p_l226_6c9e9c148d_58 = value_58
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_60 = None
                        try:
                            try:
                                with _roots.heap.statement_context:
                                    while True:
                                        try:
                                            value_62 = local_t2p_l226_6c9e9c148d_58
                                            value_63 = value_62 >= 0.0
                                            value_64 = value_63
                                        finally:
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        if not value_64:
                                            break
                                        try:
                                            def value_65():
                                                nonlocal local_t2p_l226_6c9e9c148d_58
                                                with _roots.heap.scope_context:
                                                    with _roots.heap.statement_context:
                                                        value_66 = local_t2p_l225_a8efe57cb0_53.get()
                                                        _stmt_stack[-1].append(value_66)
                                                        value_67 = _Cell(value_66)
                                                        _stmt_stack[-1].append(value_67)
                                                        value_68 = local_t2p_l226_6c9e9c148d_58
                                                        value_69 = _Cell(value_68)
                                                        _stmt_stack[-1].append(value_69)
                                                        value_70 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsForOfAt_287495____d78341d09b(state, value_67, value_69)
                                                        _stmt_stack[-1].append(value_70)
                                                        local_t2p_l227_2d4d13c241_70 = value_70
                                                        _roots.scopes[-1].append(local_t2p_l227_2d4d13c241_70)
                                                    with _roots.heap.statement_context:
                                                        value_72 = _Cell("desc")
                                                        _stmt_stack[-1].append(value_72)
                                                        value_73 = _Cell(False)
                                                        _stmt_stack[-1].append(value_73)
                                                        value_74 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_72, value_73)
                                                        _stmt_stack[-1].append(value_74)
                                                        local_t2p_l228_6a7fb1bc94_74 = value_74
                                                        _roots.scopes[-1].append(local_t2p_l228_6a7fb1bc94_74)
                                                    with _roots.heap.statement_context:
                                                        value_76 = _Cell("child")
                                                        _stmt_stack[-1].append(value_76)
                                                        value_77 = _Cell(False)
                                                        _stmt_stack[-1].append(value_77)
                                                        value_78 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_76, value_77)
                                                        _stmt_stack[-1].append(value_78)
                                                        local_t2p_l229_5aaa784563_78 = value_78
                                                        _roots.scopes[-1].append(local_t2p_l229_5aaa784563_78)
                                                    with _roots.heap.statement_context:
                                                        value_80 = local_t2p_l228_6a7fb1bc94_74
                                                        value_81 = _Cell(value_80)
                                                        _stmt_stack[-1].append(value_81)
                                                        with _roots.heap.scope_context:
                                                            with _roots.heap.statement_context:
                                                                value_82 = _Cell("Object")
                                                                _stmt_stack[-1].append(value_82)
                                                                value_83 = _Cell(True)
                                                                _stmt_stack[-1].append(value_83)
                                                                value_84 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_82, value_83)
                                                                _stmt_stack[-1].append(value_84)
                                                                local_t2p_l230_8e22a7c75d_84 = value_84
                                                                _roots.scopes[-1].append(local_t2p_l230_8e22a7c75d_84)
                                                            with _roots.heap.statement_context:
                                                                value_86 = local_t2p_l230_8e22a7c75d_84
                                                                value_87 = _Cell(value_86)
                                                                _stmt_stack[-1].append(value_87)
                                                                value_88 = "getOwnPropertyDescriptor"
                                                                value_89 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_88,))
                                                                _stmt_stack[-1].append(value_89)
                                                                value_90 = _Cell(value_89)
                                                                _stmt_stack[-1].append(value_90)
                                                                value_91 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_87, value_90)
                                                                _stmt_stack[-1].append(value_91)
                                                                local_t2p_l231_a364d5672e_91 = value_91
                                                                _roots.scopes[-1].append(local_t2p_l231_a364d5672e_91)
                                                            with _roots.heap.statement_context:
                                                                value_93 = local_t2p_l230_8e22a7c75d_84
                                                                value_94 = _Cell(value_93)
                                                                _stmt_stack[-1].append(value_94)
                                                                value_95 = local_t2p_l231_a364d5672e_91
                                                                value_96 = _Cell(value_95)
                                                                _stmt_stack[-1].append(value_96)
                                                                value_97 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_94, value_96)
                                                                _stmt_stack[-1].append(value_97)
                                                                local_t2p_l232_30d45adcf1_97 = value_97
                                                                _roots.scopes[-1].append(local_t2p_l232_30d45adcf1_97)
                                                            value_99 = local_t2p_l232_30d45adcf1_97
                                                            value_100 = _Cell(value_99)
                                                            _stmt_stack[-1].append(value_100)
                                                            value_101 = local_t2p_l230_8e22a7c75d_84
                                                            value_102 = _Cell(value_101)
                                                            _stmt_stack[-1].append(value_102)
                                                            value_103 = local_t2p_l231_a364d5672e_91
                                                            value_104 = _Cell(value_103)
                                                            _stmt_stack[-1].append(value_104)
                                                            with _roots.heap.scope_context:
                                                                try:
                                                                    value_105 = local_t2p_l218_d0778f7314_5.get()
                                                                    value_106 = _Cell(value_105)
                                                                    value_107 = local_t2p_l227_2d4d13c241_70
                                                                    value_108 = _Cell(value_107)
                                                                    value_109 = _Vector([value_106, value_108], 2)
                                                                    local_t2p_l233_e0ea624ee3_109 = _roots.bind(_Cell(value_109))
                                                                finally:
                                                                    if _stmt_heap.tables:
                                                                        _stmt_heap.work += 1
                                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                            _stmt_heap.collect()
                                                                value_111 = _roots.keep(local_t2p_l233_e0ea624ee3_109)
                                                                value_112 = value_111
                                                            value_113 = _Cell(value_112)
                                                            _stmt_stack[-1].append(value_113)
                                                            value_114 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_100, value_102, value_104, value_113)
                                                            _stmt_stack[-1].append(value_114)
                                                            value_115 = value_114
                                                        value_116 = _Cell(value_115)
                                                        _stmt_stack[-1].append(value_116)
                                                        value_117 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_81, value_116)
                                                    with _roots.heap.statement_context:
                                                        with _roots.heap.scope_context:
                                                            try:
                                                                value_118 = local_t2p_l219_02df5149c4_6.get()
                                                                local_t2p_l234_99f8724dff_118 = value_118
                                                                _roots.scopes[-1].append(local_t2p_l234_99f8724dff_118)
                                                            finally:
                                                                if _stmt_heap.tables:
                                                                    _stmt_heap.work += 1
                                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                        _stmt_heap.collect()
                                                            value_120 = local_t2p_l234_99f8724dff_118
                                                            value_121 = _Cell(value_120)
                                                            _stmt_stack[-1].append(value_121)
                                                            value_122 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_121)
                                                            if value_122:
                                                                value_124 = local_t2p_l228_6a7fb1bc94_74
                                                                value_125 = _Cell(value_124)
                                                                _stmt_stack[-1].append(value_125)
                                                                value_126 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_125)
                                                                _stmt_stack[-1].append(value_126)
                                                                value_127 = _Cell(value_126)
                                                                _stmt_stack[-1].append(value_127)
                                                                value_128 = _Cell("enumerable")
                                                                _stmt_stack[-1].append(value_128)
                                                                value_129 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_127, value_128)
                                                                _stmt_stack[-1].append(value_129)
                                                                value_130 = _Cell(value_129)
                                                                _stmt_stack[-1].append(value_130)
                                                                value_131 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_130)
                                                                value_132 = not (value_131)
                                                                value_133 = value_132
                                                                value_134 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_133,))
                                                                _stmt_stack[-1].append(value_134)
                                                                value_123 = value_134
                                                            else:
                                                                value_135 = local_t2p_l234_99f8724dff_118
                                                                value_123 = value_135
                                                            value_136 = _roots.keep(value_123)
                                                        value_137 = _Cell(value_136)
                                                        _stmt_stack[-1].append(value_137)
                                                        value_138 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_137)
                                                        if value_138:
                                                            with _roots.heap.statement_context:
                                                                raise _Continue()
                                                        else:
                                                            pass
                                                    with _roots.heap.statement_context:
                                                        value_139 = local_t2p_l229_5aaa784563_78
                                                        value_140 = _Cell(value_139)
                                                        _stmt_stack[-1].append(value_140)
                                                        value_141 = local_t2p_l228_6a7fb1bc94_74
                                                        value_142 = _Cell(value_141)
                                                        _stmt_stack[-1].append(value_142)
                                                        value_143 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_142)
                                                        _stmt_stack[-1].append(value_143)
                                                        value_144 = _Cell(value_143)
                                                        _stmt_stack[-1].append(value_144)
                                                        value_145 = _Cell("get")
                                                        _stmt_stack[-1].append(value_145)
                                                        value_146 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_144, value_145)
                                                        _stmt_stack[-1].append(value_146)
                                                        value_147 = _Cell(value_146)
                                                        _stmt_stack[-1].append(value_147)
                                                        value_148 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_147)
                                                        if value_148:
                                                            value_150 = state.global____npm_cache_packages_e149b34141797f1bdf_c90c5a8e6d.get()
                                                            _stmt_stack[-1].append(value_150)
                                                            value_151 = _Cell(value_150)
                                                            _stmt_stack[-1].append(value_151)
                                                            value_152 = _Cell("ASSUMED")
                                                            _stmt_stack[-1].append(value_152)
                                                            value_153 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_151, value_152)
                                                            _stmt_stack[-1].append(value_153)
                                                            value_149 = value_153
                                                        else:
                                                            with _roots.heap.scope_context:
                                                                with _roots.heap.statement_context:
                                                                    value_154 = local_t2p_l228_6a7fb1bc94_74
                                                                    value_155 = _Cell(value_154)
                                                                    _stmt_stack[-1].append(value_155)
                                                                    value_156 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_155)
                                                                    _stmt_stack[-1].append(value_156)
                                                                    value_157 = _Cell(value_156)
                                                                    _stmt_stack[-1].append(value_157)
                                                                    value_158 = _Cell("value")
                                                                    _stmt_stack[-1].append(value_158)
                                                                    value_159 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_157, value_158)
                                                                    _stmt_stack[-1].append(value_159)
                                                                    local_t2p_l235_26c22d455c_159 = value_159
                                                                    _roots.scopes[-1].append(local_t2p_l235_26c22d455c_159)
                                                                value_161 = local_t2p_l235_26c22d455c_159
                                                                value_162 = value_161.tag
                                                                value_163 = value_162 == 0
                                                                value_164 = value_163
                                                                if not value_163:
                                                                    value_165 = local_t2p_l235_26c22d455c_159
                                                                    value_166 = value_165.tag
                                                                    value_167 = value_166 == 1
                                                                    value_164 = value_167
                                                                if value_164:
                                                                    value_169 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                                                    _stmt_stack[-1].append(value_169)
                                                                    value_168 = value_169
                                                                else:
                                                                    value_170 = local_t2p_l235_26c22d455c_159
                                                                    value_171 = _Cell(value_170)
                                                                    _stmt_stack[-1].append(value_171)
                                                                    value_172 = _Cell("_zod")
                                                                    _stmt_stack[-1].append(value_172)
                                                                    value_173 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_171, value_172)
                                                                    _stmt_stack[-1].append(value_173)
                                                                    value_168 = value_173
                                                                value_174 = _roots.keep(value_168)
                                                            value_175 = _Cell(value_174)
                                                            _stmt_stack[-1].append(value_175)
                                                            value_176 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_175)
                                                            if value_176:
                                                                value_178 = _Cell("___npm_cache_packages_e149b34141797f1bdf7181e56e30667a353ec3e85b0e7585c78692f24071ee73c11dc3b64aa3dba401bcb276dd83e5ec7b8a5179f47df2182316020c088fd484_package_v4_core_memoizer_js:996")
                                                                _stmt_stack[-1].append(value_178)
                                                                value_179 = _Cell("isRecursive")
                                                                _stmt_stack[-1].append(value_179)
                                                                value_180 = _Cell(3.0)
                                                                _stmt_stack[-1].append(value_180)
                                                                value_181 = _Cell("function isRecursive(inst, stack, resolve) {\n    const cached = recursive.get(inst);\n    if (cached !== undefined)\n        return cached ? PROVEN : NONE;\n    // Relative to the walk in progress, so not cached.\n    if (stack.has(inst))\n        return PROVEN;\n    stack.add(inst);\n    let result = NONE;\n    const check = (child) => {\n        if (result !== PROVEN && child?._zod) {\n            const answer = isRecursive(child, stack, resolve);\n            if (answer > result)\n                result = answer;\n        }\n    };\n    // `Reflect.ownKeys` rather than `Object.keys`, so a cycle through a declared symbol key is still seen\n    const shape = (sh, spread) => {\n        let answer = NONE;\n        for (const key of Reflect.ownKeys(sh)) {\n            const desc = Object.getOwnPropertyDescriptor(sh, key);\n            // an object resolves its shape by spread, so a key it does not enumerate is never parsed; `z.properties` reads every own key and so keeps them all\n            if (spread && !desc.enumerable)\n                continue;\n            // resolving runs user code, and a factory mints a fresh subtree per read, so an edge the walk can't follow counts as a cycle\n            const child = desc.get ? ASSUMED : desc.value?._zod ? isRecursive(desc.value, stack, resolve) : NONE;\n            if (child > answer)\n                answer = child;\n        }\n        return answer;\n    };\n    const merge = (answer) => {\n        if (answer > result)\n            result = answer;\n    };\n    const def = inst._zod.def;\n    const kind = def.type;\n    switch (kind) {\n        case \"object\": {\n            const raw = util.rawShape(def);\n            // a def with no raw shape answers `shape` from an accessor of its own, and running that can mint a whole fresh subtree\n            merge(raw ? shape(raw, true) : ASSUMED);\n            check(def.catchall);\n            break;\n        }\n        case \"array\":\n            check(def.element);\n            break;\n        case \"tuple\":\n            for (const el of def.items)\n                check(el);\n            check(def.rest);\n            break;\n        case \"record\":\n        case \"map\":\n            check(def.keyType);\n            check(def.valueType);\n            break;\n        case \"set\":\n            check(def.valueType);\n            break;\n        case \"union\":\n            for (const el of def.options)\n                check(el);\n            break;\n        case \"intersection\":\n            check(def.left);\n            check(def.right);\n            break;\n        case \"optional\":\n        case \"nullable\":\n        case \"default\":\n        case \"prefault\":\n        case \"catch\":\n        case \"readonly\":\n        case \"nonoptional\":\n        case \"promise\":\n        case \"success\":\n            check(def.innerType);\n            break;\n        case \"pipe\":\n            check(def.in);\n            check(def.out);\n            break;\n        case \"function\":\n            check(def.input);\n            check(def.output);\n            break;\n        // `$ZodLazy` caches its inner on the def, so a resolved edge is followed exactly\n        case \"lazy\": {\n            const inner = def._cachedInner ?? (resolve ? inst._zod.innerType : undefined);\n            // walked with resolution off: one hop sees past the deferral, and a lazy that yields only another unresolved lazy is generative, so it stops there\n            merge(inner ? isRecursive(inner, stack, false) : ASSUMED);\n            break;\n        }\n        // a leaf by choice: `parts` are regex fragments, not data positions\n        case \"template_literal\":\n        // leaves\n        case \"string\":\n        case \"number\":\n        case \"int\":\n        case \"boolean\":\n        case \"bigint\":\n        case \"symbol\":\n        case \"undefined\":\n        case \"null\":\n        case \"void\":\n        case \"never\":\n        case \"any\":\n        case \"unknown\":\n        case \"date\":\n        case \"nan\":\n        case \"enum\":\n        case \"literal\":\n        case \"file\":\n        case \"transform\":\n        case \"custom\":\n            break;\n        default: {\n            // a new built-in kind becomes a compile error here\n            kind;\n            // a user-defined kind can still hold children, and only its author knows where, so fall back to scanning the def — skipping accessors, since reading one can run user code\n            for (const key in def) {\n                const desc = Object.getOwnPropertyDescriptor(def, key);\n                if (!desc || desc.get)\n                    continue;\n                const value = desc.value;\n                if (!value || typeof value !== \"object\")\n                    continue;\n                if (value._zod)\n                    check(value);\n                else if (Array.isArray(value))\n                    for (const el of value)\n                        check(el);\n            }\n        }\n    }\n    stack.delete(inst);\n    return settle(inst, result);\n}")
                                                                _stmt_stack[-1].append(value_181)
                                                                value_182 = _Cell(True)
                                                                _stmt_stack[-1].append(value_182)
                                                                value_183 = _Cell(True)
                                                                _stmt_stack[-1].append(value_183)
                                                                def value_184():
                                                                    def invoke(argument0, argument1, argument2, argument3):
                                                                        return unit_2b68c174cbd6.fn____npm_cache_packages_e149b34141797f1bdf_f463f8a4a7(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                                                                    def clone():
                                                                        return value_184()
                                                                    return _Function(unit_2b68c174cbd6.fn____npm_cache_packages_e149b34141797f1bdf_f463f8a4a7, invoke, clone, state._function_code(unit_2b68c174cbd6.fn____npm_cache_packages_e149b34141797f1bdf_f463f8a4a7), (state, ))
                                                                value_185 = _roots.keep(value_184())
                                                                value_186 = _Cell(value_185)
                                                                _stmt_stack[-1].append(value_186)
                                                                value_187 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_a11e3bfdc4(state, value_178, value_179, value_180, value_181, value_182, value_183, value_186)
                                                                _stmt_stack[-1].append(value_187)
                                                                value_188 = _Cell(value_187)
                                                                _stmt_stack[-1].append(value_188)
                                                                value_189 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                                                _stmt_stack[-1].append(value_189)
                                                                value_190 = _Cell(value_189)
                                                                _stmt_stack[-1].append(value_190)
                                                                with _roots.heap.scope_context:
                                                                    with _roots.heap.statement_context:
                                                                        value_191 = local_t2p_l228_6a7fb1bc94_74
                                                                        value_192 = _Cell(value_191)
                                                                        _stmt_stack[-1].append(value_192)
                                                                        value_193 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_192)
                                                                        _stmt_stack[-1].append(value_193)
                                                                        value_194 = _Cell(value_193)
                                                                        _stmt_stack[-1].append(value_194)
                                                                        value_195 = _Cell("value")
                                                                        _stmt_stack[-1].append(value_195)
                                                                        value_196 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_194, value_195)
                                                                        _stmt_stack[-1].append(value_196)
                                                                        value_197 = _Cell(value_196)
                                                                        _stmt_stack[-1].append(value_197)
                                                                        value_198 = local_t2p_l213_82c75efeee_0.get()
                                                                        _stmt_stack[-1].append(value_198)
                                                                        value_199 = _Cell(value_198)
                                                                        _stmt_stack[-1].append(value_199)
                                                                        value_200 = local_t2p_l214_0cab2ba1c0_1.get()
                                                                        _stmt_stack[-1].append(value_200)
                                                                        value_201 = _Cell(value_200)
                                                                        _stmt_stack[-1].append(value_201)
                                                                        value_202 = _roots.keep(_Vector([value_197, value_199, value_201], 3))
                                                                        local_t2p_l236_fe30b3e5b5_202 = _roots.bind(_Cell(value_202))
                                                                    value_204 = _roots.keep(local_t2p_l236_fe30b3e5b5_202)
                                                                    value_205 = value_204
                                                                value_206 = _Cell(value_205)
                                                                _stmt_stack[-1].append(value_206)
                                                                value_207 = _Cell("isRecursive")
                                                                _stmt_stack[-1].append(value_207)
                                                                value_208 = _Cell(True)
                                                                _stmt_stack[-1].append(value_208)
                                                                value_209 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_188, value_190, value_206, value_207, value_208)
                                                                _stmt_stack[-1].append(value_209)
                                                                value_177 = value_209
                                                            else:
                                                                value_210 = state.global____npm_cache_packages_e149b34141797f1bdf_39a64324ee.get()
                                                                _stmt_stack[-1].append(value_210)
                                                                value_211 = _Cell(value_210)
                                                                _stmt_stack[-1].append(value_211)
                                                                value_212 = _Cell("NONE")
                                                                _stmt_stack[-1].append(value_212)
                                                                value_213 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_211, value_212)
                                                                _stmt_stack[-1].append(value_213)
                                                                value_177 = value_213
                                                            value_149 = value_177
                                                        value_214 = _Cell(value_149)
                                                        _stmt_stack[-1].append(value_214)
                                                        value_215 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_140, value_214)
                                                    with _roots.heap.statement_context:
                                                        value_216 = local_t2p_l229_5aaa784563_78
                                                        value_217 = _Cell(value_216)
                                                        _stmt_stack[-1].append(value_217)
                                                        value_218 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_217)
                                                        _stmt_stack[-1].append(value_218)
                                                        value_219 = _Cell(value_218)
                                                        _stmt_stack[-1].append(value_219)
                                                        value_220 = local_t2p_l220_e44eb8cb0e_10.get()
                                                        _stmt_stack[-1].append(value_220)
                                                        value_221 = _Cell(value_220)
                                                        _stmt_stack[-1].append(value_221)
                                                        value_222 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_221)
                                                        _stmt_stack[-1].append(value_222)
                                                        value_223 = _Cell(value_222)
                                                        _stmt_stack[-1].append(value_223)
                                                        value_224 = _Cell("Gt")
                                                        _stmt_stack[-1].append(value_224)
                                                        value_225 = unit_232313f05355.fn_t2p_rt_core_ts_jsRelational_367694____976b4adf7a(state, value_219, value_223, value_224)
                                                        value_226 = value_225
                                                        value_227 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_226,))
                                                        _stmt_stack[-1].append(value_227)
                                                        value_228 = _Cell(value_227)
                                                        _stmt_stack[-1].append(value_228)
                                                        value_229 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_228)
                                                        if value_229:
                                                            with _roots.heap.statement_context:
                                                                with _roots.heap.scope_context:
                                                                    with _roots.heap.scope_context:
                                                                        with _roots.heap.statement_context:
                                                                            value_230 = local_t2p_l229_5aaa784563_78
                                                                            value_231 = _Cell(value_230)
                                                                            _stmt_stack[-1].append(value_231)
                                                                            value_232 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_231)
                                                                            _stmt_stack[-1].append(value_232)
                                                                            local_t2p_l237_c486ecb3d7_232 = value_232
                                                                            _roots.scopes[-1].append(local_t2p_l237_c486ecb3d7_232)
                                                                        with _roots.heap.statement_context:
                                                                            value_234 = local_t2p_l220_e44eb8cb0e_10.get()
                                                                            _stmt_stack[-1].append(value_234)
                                                                            value_235 = _Cell(value_234)
                                                                            _stmt_stack[-1].append(value_235)
                                                                            value_236 = local_t2p_l237_c486ecb3d7_232
                                                                            value_237 = _Cell(value_236)
                                                                            _stmt_stack[-1].append(value_237)
                                                                            value_238 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_235, value_237)
                                                                        value_239 = local_t2p_l237_c486ecb3d7_232
                                                                        value_240 = value_239
                                                                    value_241 = _roots.keep(value_240)
                                                        else:
                                                            pass
                                            value_65()
                                        except _Continue:
                                            pass
                                        except _Break:
                                            break
                                        try:
                                            def value_242():
                                                nonlocal local_t2p_l226_6c9e9c148d_58
                                                _stmt_stack.append([])
                                                try:
                                                    value_243 = local_t2p_l225_a8efe57cb0_53.get()
                                                    _stmt_stack[-1].append(value_243)
                                                    value_244 = _Cell(value_243)
                                                    _stmt_stack[-1].append(value_244)
                                                    value_245 = local_t2p_l226_6c9e9c148d_58
                                                    value_246 = value_245 + 1.0
                                                    value_247 = _Cell(value_246)
                                                    _stmt_stack[-1].append(value_247)
                                                    value_248 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsForOfNext_285968____797d5c4ddc(state, value_244, value_247)
                                                    local_t2p_l226_6c9e9c148d_58 = value_248
                                                except (_Return, _Thrown) as _stmt_error:
                                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                        _stmt_stack[-2].append(_stmt_error.value)
                                                    raise
                                                finally:
                                                    _stmt_stack.pop()
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                            value_242()
                                        except _Continue:
                                            continue
                                        except _Break:
                                            break
                            except _Thrown as value_61:
                                if value_61.type_key == "_exception_e18b50ad06c684":
                                    with _roots.heap.scope_context:
                                        local_t2p_l238_82cc8a8f4f_248 = _roots.bind(_Cell(value_61.value))
                                        with _roots.heap.statement_context:
                                            value_250 = None
                                            try:
                                                try:
                                                    def value_252():
                                                        nonlocal local_t2p_l226_6c9e9c148d_58
                                                        with _roots.heap.statement_context:
                                                            value_253 = local_t2p_l225_a8efe57cb0_53.get()
                                                            _stmt_stack[-1].append(value_253)
                                                            value_254 = _Cell(value_253)
                                                            _stmt_stack[-1].append(value_254)
                                                            value_255 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsForOfClose_285116____88fcd48c70(state, value_254)
                                                    value_252()
                                                except _Thrown as value_251:
                                                    if value_251.type_key == "_exception_e18b50ad06c684":
                                                        with _roots.heap.scope_context:
                                                            local_t2p_l239_4a1fc9c484_255 = _roots.bind(_Cell(value_251.value))
                                                    else:
                                                        raise
                                            except BaseException as value_251:
                                                value_250 = value_251
                                            if not isinstance(value_250, (_Exit, _Abort)):
                                                try:
                                                    with _Unwinding(state, value_250):
                                                        pass
                                                except BaseException as value_251:
                                                    value_250 = value_251
                                            if value_250 is not None:
                                                raise value_250
                                        _stmt_stack.append([])
                                        try:
                                            value_257 = local_t2p_l238_82cc8a8f4f_248.get()
                                            _stmt_stack[-1].append(value_257)
                                            raise _Thrown("_exception_e18b50ad06c684", value_257, True)
                                        except (_Return, _Thrown) as _stmt_error:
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
                        except BaseException as value_61:
                            value_60 = value_61
                        if not isinstance(value_60, (_Exit, _Abort)):
                            try:
                                with _Unwinding(state, value_60):
                                    _stmt_stack.append([])
                                    try:
                                        value_258 = local_t2p_l225_a8efe57cb0_53.get()
                                        _stmt_stack[-1].append(value_258)
                                        value_259 = _Cell(value_258)
                                        _stmt_stack[-1].append(value_259)
                                        value_260 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsForOfClose_285116____88fcd48c70(state, value_259)
                                    except (_Return, _Thrown) as _stmt_error:
                                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                            _stmt_stack[-2].append(_stmt_error.value)
                                        raise
                                    finally:
                                        _stmt_stack.pop()
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                            except BaseException as value_61:
                                value_60 = value_61
                        if value_60 is not None:
                            raise value_60
            _stmt_stack.append([])
            try:
                value_261 = local_t2p_l220_e44eb8cb0e_10.get()
                _stmt_stack[-1].append(value_261)
                value_262 = _Cell(value_261)
                _stmt_stack[-1].append(value_262)
                value_263 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_262)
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
            _stmt_stack.append([])
            try:
                value_264 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_264)
                raise _Return(value_264)
            except (_Return, _Thrown) as _stmt_error:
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
