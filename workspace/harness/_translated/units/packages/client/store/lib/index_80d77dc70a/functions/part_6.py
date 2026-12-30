# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from harness._translated._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from harness._translated import _values as _storage
_linked_fn_packages_client_store_lib_index_js_t2p_f_f854efb356 = False
def fn_packages_client_store_lib_index_js_t2p_f_f854efb356(state, local_t2p_l320_011cf9de93_0, local_t2p_l321_fbd27d887b_1, local_t2p_l322_de35ee4485_2, local_t2p_l323_ed570822ba_3, local_t2p_l324_b4cf9a5979_4):
    "Generated function: fn_packages_client_store_lib_index_js_t2p_f_f854efb356"
    global _linked_fn_packages_client_store_lib_index_js_t2p_f_f854efb356, unit_a28d0c353178, unit_a3f5c78ce292, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f3e69b8f1871
    if not _linked_fn_packages_client_store_lib_index_js_t2p_f_f854efb356:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_packages_client_store_lib_index_js_t2p_f_f854efb356 = True
    with state._heap.frame(state, (local_t2p_l320_011cf9de93_0, local_t2p_l321_fbd27d887b_1, local_t2p_l322_de35ee4485_2, local_t2p_l323_ed570822ba_3, local_t2p_l324_b4cf9a5979_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_6 = local_t2p_l320_011cf9de93_0.get()
                        _stmt_stack[-1].append(value_6)
                        value_7 = _Cell(value_6)
                        _stmt_stack[-1].append(value_7)
                        value_8 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_7)
                        _stmt_stack[-1].append(value_8)
                        local_t2p_l325_70cef00322_8 = value_8
                        _roots.scopes[-1].append(local_t2p_l325_70cef00322_8)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_10 = local_t2p_l325_70cef00322_8
                        value_11 = _Cell(value_10)
                        _stmt_stack[-1].append(value_11)
                        value_12 = "delete"
                        value_13 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_12,))
                        _stmt_stack[-1].append(value_13)
                        value_14 = _Cell(value_13)
                        _stmt_stack[-1].append(value_14)
                        value_15 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_11, value_14)
                        _stmt_stack[-1].append(value_15)
                        local_t2p_l326_c078a6d1d4_15 = value_15
                        _roots.scopes[-1].append(local_t2p_l326_c078a6d1d4_15)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_17 = local_t2p_l325_70cef00322_8
                        value_18 = _Cell(value_17)
                        _stmt_stack[-1].append(value_18)
                        value_19 = local_t2p_l326_c078a6d1d4_15
                        value_20 = _Cell(value_19)
                        _stmt_stack[-1].append(value_20)
                        value_21 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_18, value_20)
                        _stmt_stack[-1].append(value_21)
                        local_t2p_l327_e6eb69a503_21 = value_21
                        _roots.scopes[-1].append(local_t2p_l327_e6eb69a503_21)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_23 = local_t2p_l327_e6eb69a503_21
                    value_24 = _Cell(value_23)
                    _stmt_stack[-1].append(value_24)
                    value_25 = local_t2p_l325_70cef00322_8
                    value_26 = _Cell(value_25)
                    _stmt_stack[-1].append(value_26)
                    value_27 = local_t2p_l326_c078a6d1d4_15
                    value_28 = _Cell(value_27)
                    _stmt_stack[-1].append(value_28)
                    with _roots.heap.scope_context:
                        try:
                            value_29 = local_t2p_l321_fbd27d887b_1.get()
                            value_30 = _Cell(value_29)
                            value_31 = _Vector([value_30], 1)
                            local_t2p_l328_670452ffce_31 = _roots.bind(_Cell(value_31))
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_33 = _roots.keep(local_t2p_l328_670452ffce_31)
                        value_34 = value_33
                    value_35 = _Cell(value_34)
                    _stmt_stack[-1].append(value_35)
                    value_36 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_24, value_26, value_28, value_35)
                    _stmt_stack[-1].append(value_36)
                    value_37 = value_36
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_packages_client_store_lib_index_js_t2p_c_52f3edef52 = False
def fn_packages_client_store_lib_index_js_t2p_c_52f3edef52(state, local_t2p_l357_942e417ea2_0, local_t2p_l358_0a0b7adb78_1, local_t2p_l359_4d42653e51_2, local_t2p_l360_0fb3d2e78f_3, local_t2p_l361_5f6d7b4964_4):
    "Generated function: fn_packages_client_store_lib_index_js_t2p_c_52f3edef52"
    global _linked_fn_packages_client_store_lib_index_js_t2p_c_52f3edef52, unit_f6e44bf2cef1
    if not _linked_fn_packages_client_store_lib_index_js_t2p_c_52f3edef52:
        from harness._translated.units.packages.client.store.lib.index_80d77dc70a.functions import part_8 as unit_f6e44bf2cef1
        _linked_fn_packages_client_store_lib_index_js_t2p_c_52f3edef52 = True
    with state._heap.frame(state, (local_t2p_l357_942e417ea2_0, local_t2p_l358_0a0b7adb78_1, local_t2p_l359_4d42653e51_2, local_t2p_l360_0fb3d2e78f_3, local_t2p_l361_5f6d7b4964_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_6 = local_t2p_l357_942e417ea2_0.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = local_t2p_l361_5f6d7b4964_4.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = local_t2p_l358_0a0b7adb78_1.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = local_t2p_l359_4d42653e51_2.get()
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_f6e44bf2cef1.fn_packages_client_store_lib_index_js_t2p_f_be88e0ca3c(state, value_7, value_9, value_11, value_13)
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

_linked_fn_packages_client_store_lib_index_js_t2p_f_7c03a887f0 = False
def fn_packages_client_store_lib_index_js_t2p_f_7c03a887f0(state, local_t2p_l384_0b8bfe78f7_0, local_t2p_l385_56d5c46ce1_1, local_t2p_l386_24bcf44e94_2, local_t2p_l387_4172b1a838_3, local_t2p_l388_6f31287587_4):
    "Generated function: fn_packages_client_store_lib_index_js_t2p_f_7c03a887f0"
    global _linked_fn_packages_client_store_lib_index_js_t2p_f_7c03a887f0, unit_014911dcc996, unit_232313f05355, unit_4d89f1d7a209, unit_59687d4ca41b, unit_5f1acd6a945c, unit_a28d0c353178, unit_a3f5c78ce292, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f3e69b8f1871
    if not _linked_fn_packages_client_store_lib_index_js_t2p_f_7c03a887f0:
        from pcc_npm_immer.units.dist import immer_de4d652390 as unit_014911dcc996
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from harness._translated.units.packages.client.store.lib.index_80d77dc70a.functions import part_0 as unit_59687d4ca41b
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_packages_client_store_lib_index_js_t2p_f_7c03a887f0 = True
    with state._heap.frame(state, (local_t2p_l384_0b8bfe78f7_0, local_t2p_l385_56d5c46ce1_1, local_t2p_l386_24bcf44e94_2, local_t2p_l387_4172b1a838_3, local_t2p_l388_6f31287587_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_6 = local_t2p_l384_0b8bfe78f7_0.get()
                        _stmt_stack[-1].append(value_6)
                        value_7 = _Cell(value_6)
                        _stmt_stack[-1].append(value_7)
                        value_8 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_7)
                        _stmt_stack[-1].append(value_8)
                        local_t2p_l389_3da7494dc8_8 = value_8
                        _roots.scopes[-1].append(local_t2p_l389_3da7494dc8_8)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_10 = local_t2p_l389_3da7494dc8_8
                        value_11 = _Cell(value_10)
                        _stmt_stack[-1].append(value_11)
                        value_12 = "setState"
                        value_13 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_12,))
                        _stmt_stack[-1].append(value_13)
                        value_14 = _Cell(value_13)
                        _stmt_stack[-1].append(value_14)
                        value_15 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_11, value_14)
                        _stmt_stack[-1].append(value_15)
                        local_t2p_l390_a7b6cdc305_15 = value_15
                        _roots.scopes[-1].append(local_t2p_l390_a7b6cdc305_15)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_17 = local_t2p_l389_3da7494dc8_8
                        value_18 = _Cell(value_17)
                        _stmt_stack[-1].append(value_18)
                        value_19 = local_t2p_l390_a7b6cdc305_15
                        value_20 = _Cell(value_19)
                        _stmt_stack[-1].append(value_20)
                        value_21 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_18, value_20)
                        _stmt_stack[-1].append(value_21)
                        local_t2p_l391_0a6d4143c5_21 = value_21
                        _roots.scopes[-1].append(local_t2p_l391_0a6d4143c5_21)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_23 = local_t2p_l391_0a6d4143c5_21
                    value_24 = _Cell(value_23)
                    _stmt_stack[-1].append(value_24)
                    value_25 = local_t2p_l389_3da7494dc8_8
                    value_26 = _Cell(value_25)
                    _stmt_stack[-1].append(value_26)
                    value_27 = local_t2p_l390_a7b6cdc305_15
                    value_28 = _Cell(value_27)
                    _stmt_stack[-1].append(value_28)
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_29 = state.global____npm_cache_packages_77ff974cddf37ce0f2_7ecbc2fbd6.get()
                            _stmt_stack[-1].append(value_29)
                            value_30 = _Cell(value_29)
                            _stmt_stack[-1].append(value_30)
                            value_31 = _Cell("produce")
                            _stmt_stack[-1].append(value_31)
                            value_32 = _Cell("produce")
                            _stmt_stack[-1].append(value_32)
                            value_33 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleReadImp_0de124bd2a(state, value_30, value_31, value_32)
                            _stmt_stack[-1].append(value_33)
                            value_34 = _Cell(value_33)
                            _stmt_stack[-1].append(value_34)
                            value_35 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                            _stmt_stack[-1].append(value_35)
                            value_36 = _Cell(value_35)
                            _stmt_stack[-1].append(value_36)
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    with _roots.heap.scope_context:
                                        with _roots.heap.statement_context:
                                            value_37 = local_t2p_l384_0b8bfe78f7_0.get()
                                            _stmt_stack[-1].append(value_37)
                                            value_38 = _Cell(value_37)
                                            _stmt_stack[-1].append(value_38)
                                            value_39 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_38)
                                            _stmt_stack[-1].append(value_39)
                                            local_t2p_l392_0156687b58_39 = value_39
                                            _roots.scopes[-1].append(local_t2p_l392_0156687b58_39)
                                        with _roots.heap.statement_context:
                                            value_41 = local_t2p_l392_0156687b58_39
                                            value_42 = _Cell(value_41)
                                            _stmt_stack[-1].append(value_42)
                                            value_43 = "getState"
                                            value_44 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_43,))
                                            _stmt_stack[-1].append(value_44)
                                            value_45 = _Cell(value_44)
                                            _stmt_stack[-1].append(value_45)
                                            value_46 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_42, value_45)
                                            _stmt_stack[-1].append(value_46)
                                            local_t2p_l393_684f42a4bb_46 = value_46
                                            _roots.scopes[-1].append(local_t2p_l393_684f42a4bb_46)
                                        with _roots.heap.statement_context:
                                            value_48 = local_t2p_l392_0156687b58_39
                                            value_49 = _Cell(value_48)
                                            _stmt_stack[-1].append(value_49)
                                            value_50 = local_t2p_l393_684f42a4bb_46
                                            value_51 = _Cell(value_50)
                                            _stmt_stack[-1].append(value_51)
                                            value_52 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_49, value_51)
                                            _stmt_stack[-1].append(value_52)
                                            local_t2p_l394_ee865972b1_52 = value_52
                                            _roots.scopes[-1].append(local_t2p_l394_ee865972b1_52)
                                        value_54 = local_t2p_l394_ee865972b1_52
                                        value_55 = _Cell(value_54)
                                        _stmt_stack[-1].append(value_55)
                                        value_56 = local_t2p_l392_0156687b58_39
                                        value_57 = _Cell(value_56)
                                        _stmt_stack[-1].append(value_57)
                                        value_58 = local_t2p_l393_684f42a4bb_46
                                        value_59 = _Cell(value_58)
                                        _stmt_stack[-1].append(value_59)
                                        def value_60():
                                            with _roots.heap.scope_context:
                                                try:
                                                    value_61 = _Vector([], 0)
                                                    local_t2p_l395_a63f6b0a08_61 = _roots.bind(_Cell(value_61))
                                                finally:
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                                value_63 = _roots.keep(local_t2p_l395_a63f6b0a08_61)
                                                value_64 = value_63
                                            return value_64
                                        value_65 = _roots.keep(value_60())
                                        value_66 = _Cell(value_65)
                                        _stmt_stack[-1].append(value_66)
                                        value_67 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_55, value_57, value_59, value_66)
                                        _stmt_stack[-1].append(value_67)
                                        value_68 = value_67
                                    value_69 = _Cell(value_68)
                                    _stmt_stack[-1].append(value_69)
                                    value_70 = _Cell("")
                                    _stmt_stack[-1].append(value_70)
                                    value_71 = _Cell(1.0)
                                    _stmt_stack[-1].append(value_71)
                                    value_72 = _Cell("(draft) => {\n\t\t\t\tmutator(draft);\n\t\t\t}")
                                    _stmt_stack[-1].append(value_72)
                                    value_73 = _Cell(False)
                                    _stmt_stack[-1].append(value_73)
                                    value_74 = _Cell(True)
                                    _stmt_stack[-1].append(value_74)
                                    value_75 = local_t2p_l388_6f31287587_4.get()
                                    _stmt_stack[-1].append(value_75)
                                    value_76 = _Cell(value_75)
                                    _stmt_stack[-1].append(value_76)
                                    def value_77(capture0):
                                        def invoke(argument1, argument2, argument3, argument4):
                                            return unit_59687d4ca41b.fn_packages_client_store_lib_index_js_t2p_c_f6c8de40b8(state, capture0, _Cell(argument1), _Cell(argument2), _Cell(argument3), _Cell(argument4))
                                        def clone():
                                            value_78 = capture0.get()
                                            value_79 = _storage._copy_e18b50ad06c684(value_78, True)
                                            value_80 = _Cell(value_79)
                                            return value_77(value_80)
                                        return _Function(unit_59687d4ca41b.fn_packages_client_store_lib_index_js_t2p_c_f6c8de40b8, invoke, clone, state._function_code(unit_59687d4ca41b.fn_packages_client_store_lib_index_js_t2p_c_f6c8de40b8), (state, capture0,))
                                    value_81 = _roots.keep(value_77(value_76))
                                    value_82 = _Cell(value_81)
                                    _stmt_stack[-1].append(value_82)
                                    value_83 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSourceCallable_69742____9385e20999(state, value_70, value_71, value_72, value_73, value_74, value_82)
                                    _stmt_stack[-1].append(value_83)
                                    value_84 = _Cell(value_83)
                                    _stmt_stack[-1].append(value_84)
                                    value_85 = _roots.keep(_Vector([value_69, value_84], 2))
                                    local_t2p_l396_9ca710b6bd_85 = _roots.bind(_Cell(value_85))
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_87 = _roots.keep(local_t2p_l396_9ca710b6bd_85)
                                value_88 = value_87
                            value_89 = _Cell(value_88)
                            _stmt_stack[-1].append(value_89)
                            value_90 = _Cell("produce")
                            _stmt_stack[-1].append(value_90)
                            value_91 = _Cell(True)
                            _stmt_stack[-1].append(value_91)
                            value_92 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_34, value_36, value_89, value_90, value_91)
                            _stmt_stack[-1].append(value_92)
                            value_93 = _Cell(value_92)
                            _stmt_stack[-1].append(value_93)
                            value_94 = True
                            value_95 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_94,))
                            _stmt_stack[-1].append(value_95)
                            value_96 = _Cell(value_95)
                            _stmt_stack[-1].append(value_96)
                            value_97 = _roots.keep(_Vector([value_93, value_96], 2))
                            local_t2p_l397_42544d1d8d_97 = _roots.bind(_Cell(value_97))
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_99 = _roots.keep(local_t2p_l397_42544d1d8d_97)
                        value_100 = value_99
                    value_101 = _Cell(value_100)
                    _stmt_stack[-1].append(value_101)
                    value_102 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_24, value_26, value_28, value_101)
                    _stmt_stack[-1].append(value_102)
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
            try:
                value_104 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _roots.operands[0].append(value_104)
                return value_104
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_packages_client_store_lib_index_js_t2p_c_1a2d69fb7c = False
def fn_packages_client_store_lib_index_js_t2p_c_1a2d69fb7c(state, local_t2p_l398_6356d2a8f4_0, local_t2p_l399_3667e9a70a_1, local_t2p_l400_502dc902b0_2, local_t2p_l401_708029a851_3, local_t2p_l402_f15f260e94_4):
    "Generated function: fn_packages_client_store_lib_index_js_t2p_c_1a2d69fb7c"
    global _linked_fn_packages_client_store_lib_index_js_t2p_c_1a2d69fb7c, unit_c5fed1039dd5
    if not _linked_fn_packages_client_store_lib_index_js_t2p_c_1a2d69fb7c:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_packages_client_store_lib_index_js_t2p_c_1a2d69fb7c = True
    with state._heap.frame(state, (local_t2p_l398_6356d2a8f4_0, local_t2p_l399_3667e9a70a_1, local_t2p_l400_502dc902b0_2, local_t2p_l401_708029a851_3, local_t2p_l402_f15f260e94_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_6 = local_t2p_l398_6356d2a8f4_0.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = local_t2p_l402_f15f260e94_4.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = local_t2p_l399_3667e9a70a_1.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = local_t2p_l400_502dc902b0_2.get()
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = local_t2p_l402_f15f260e94_4.get()
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(0.0)
                _stmt_stack[-1].append(value_16)
                value_17 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_15, value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = fn_packages_client_store_lib_index_js_t2p_f_7c03a887f0(state, value_7, value_9, value_11, value_13, value_18)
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

_linked_fn_packages_client_store_lib_index_js_t2p_c_93aac8f7f0 = False
def fn_packages_client_store_lib_index_js_t2p_c_93aac8f7f0(state, local_t2p_l551_4aa9d21e64_0, local_t2p_l552_26016538c9_1, local_t2p_l553_2a47907632_2, local_t2p_l554_0f472eb6b2_3, local_t2p_l555_dfdcbc3755_4):
    "Generated function: fn_packages_client_store_lib_index_js_t2p_c_93aac8f7f0"
    global _linked_fn_packages_client_store_lib_index_js_t2p_c_93aac8f7f0, unit_c5fed1039dd5, unit_fef7d2b06412
    if not _linked_fn_packages_client_store_lib_index_js_t2p_c_93aac8f7f0:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from harness._translated.units.packages.client.store.lib.index_80d77dc70a.functions import part_2 as unit_fef7d2b06412
        _linked_fn_packages_client_store_lib_index_js_t2p_c_93aac8f7f0 = True
    with state._heap.frame(state, (local_t2p_l551_4aa9d21e64_0, local_t2p_l552_26016538c9_1, local_t2p_l553_2a47907632_2, local_t2p_l554_0f472eb6b2_3, local_t2p_l555_dfdcbc3755_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_6 = local_t2p_l551_4aa9d21e64_0.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = local_t2p_l555_dfdcbc3755_4.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = local_t2p_l552_26016538c9_1.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = local_t2p_l553_2a47907632_2.get()
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = local_t2p_l554_0f472eb6b2_3.get()
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = local_t2p_l555_dfdcbc3755_4.get()
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(0.0)
                _stmt_stack[-1].append(value_18)
                value_19 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_17, value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = unit_fef7d2b06412.fn_packages_client_store_lib_index_js_t2p_f_92fcba791f(state, value_7, value_9, value_11, value_13, value_15, value_20)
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
