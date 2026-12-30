# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_npm_zod._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_npm_zod import _values as _storage
_linked_fn____npm_cache_packages_e149b34141797f1bdf_45a6350a62 = False
def fn____npm_cache_packages_e149b34141797f1bdf_45a6350a62(state, local_t2p_l135_096085a258_0, local_t2p_l136_ae846fa7aa_1, local_t2p_l137_81d478ef98_2, local_t2p_l138_ca7e7b6362_3):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_45a6350a62"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_45a6350a62, unit_232313f05355, unit_27fa1200fdb8, unit_5f1acd6a945c, unit_978244ecfe9e, unit_9cf40e83cb9a, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac73ed8aef22, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f3e69b8f1871, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_45a6350a62:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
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
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_45a6350a62 = True
    with state._heap.frame(state, (local_t2p_l135_096085a258_0, local_t2p_l136_ae846fa7aa_1, local_t2p_l137_81d478ef98_2, local_t2p_l138_ca7e7b6362_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = _Cell("val")
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(False)
                _stmt_stack[-1].append(value_6)
                value_7 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_5, value_6)
                _stmt_stack[-1].append(value_7)
                local_t2p_l139_5521bc3a57_7 = value_7
                _roots.scopes[-1].append(local_t2p_l139_5521bc3a57_7)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_9 = local_t2p_l139_5521bc3a57_7
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l138_ca7e7b6362_3.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell("value")
                _stmt_stack[-1].append(value_13)
                value_14 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_12, value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_10, value_15)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                                value_17 = state.global____npm_cache_packages_e149b34141797f1bdf_c2a4b062bd.get()
                                _stmt_stack[-1].append(value_17)
                                value_18 = _Cell(value_17)
                                _stmt_stack[-1].append(value_18)
                                value_19 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleGetName_7e1a8f3bbb(state, value_18)
                                _stmt_stack[-1].append(value_19)
                                local_t2p_l140_e536a2cffc_19 = value_19
                                _roots.scopes[-1].append(local_t2p_l140_e536a2cffc_19)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_21 = local_t2p_l140_e536a2cffc_19
                                value_22 = _Cell(value_21)
                                _stmt_stack[-1].append(value_22)
                                value_23 = "nullish"
                                value_24 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_23,))
                                _stmt_stack[-1].append(value_24)
                                value_25 = _Cell(value_24)
                                _stmt_stack[-1].append(value_25)
                                value_26 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_22, value_25)
                                _stmt_stack[-1].append(value_26)
                                local_t2p_l141_870182163f_26 = value_26
                                _roots.scopes[-1].append(local_t2p_l141_870182163f_26)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_28 = local_t2p_l140_e536a2cffc_19
                                value_29 = _Cell(value_28)
                                _stmt_stack[-1].append(value_29)
                                value_30 = local_t2p_l141_870182163f_26
                                value_31 = _Cell(value_30)
                                _stmt_stack[-1].append(value_31)
                                value_32 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_29, value_31)
                                _stmt_stack[-1].append(value_32)
                                local_t2p_l142_7614050236_32 = value_32
                                _roots.scopes[-1].append(local_t2p_l142_7614050236_32)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_34 = local_t2p_l142_7614050236_32
                            value_35 = _Cell(value_34)
                            _stmt_stack[-1].append(value_35)
                            value_36 = local_t2p_l140_e536a2cffc_19
                            value_37 = _Cell(value_36)
                            _stmt_stack[-1].append(value_37)
                            value_38 = local_t2p_l141_870182163f_26
                            value_39 = _Cell(value_38)
                            _stmt_stack[-1].append(value_39)
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    value_40 = local_t2p_l139_5521bc3a57_7
                                    value_41 = _Cell(value_40)
                                    _stmt_stack[-1].append(value_41)
                                    value_42 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_41)
                                    _stmt_stack[-1].append(value_42)
                                    value_43 = _Cell(value_42)
                                    _stmt_stack[-1].append(value_43)
                                    value_44 = _roots.keep(_Vector([value_43], 1))
                                    local_t2p_l143_6d81c35155_44 = _roots.bind(_Cell(value_44))
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_46 = _roots.keep(local_t2p_l143_6d81c35155_44)
                                value_47 = value_46
                            value_48 = _Cell(value_47)
                            _stmt_stack[-1].append(value_48)
                            value_49 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_35, value_37, value_39, value_48)
                            _stmt_stack[-1].append(value_49)
                            value_50 = value_49
                        value_51 = _Cell(value_50)
                        _stmt_stack[-1].append(value_51)
                        value_52 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_51)
                        value_53 = not (value_52)
                        value_54 = value_53
                        value_55 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_54,))
                        _stmt_stack[-1].append(value_55)
                        local_t2p_l144_afba9a0f90_55 = value_55
                        _roots.scopes[-1].append(local_t2p_l144_afba9a0f90_55)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_57 = local_t2p_l144_afba9a0f90_55
                    value_58 = _Cell(value_57)
                    _stmt_stack[-1].append(value_58)
                    value_59 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_58)
                    if value_59:
                        value_61 = local_t2p_l139_5521bc3a57_7
                        value_62 = _Cell(value_61)
                        _stmt_stack[-1].append(value_62)
                        value_63 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_62)
                        _stmt_stack[-1].append(value_63)
                        value_64 = _Cell(value_63)
                        _stmt_stack[-1].append(value_64)
                        value_65 = _Cell("size")
                        _stmt_stack[-1].append(value_65)
                        value_66 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_64, value_65)
                        _stmt_stack[-1].append(value_66)
                        value_67 = _Cell(value_66)
                        _stmt_stack[-1].append(value_67)
                        value_68 = _Cell("undefined")
                        _stmt_stack[-1].append(value_68)
                        value_69 = _Cell(True)
                        _stmt_stack[-1].append(value_69)
                        value_70 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_68, value_69)
                        _stmt_stack[-1].append(value_70)
                        value_71 = _Cell(value_70)
                        _stmt_stack[-1].append(value_71)
                        value_72 = unit_232313f05355.fn_t2p_rt_core_ts_jsStrictEqual_117061____1e7d8e9286(state, value_67, value_71)
                        value_73 = not (value_72)
                        value_74 = value_73
                        value_75 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_74,))
                        _stmt_stack[-1].append(value_75)
                        value_60 = value_75
                    else:
                        value_76 = local_t2p_l144_afba9a0f90_55
                        value_60 = value_76
                    value_77 = _roots.keep(value_60)
                _roots.operands[0].append(value_77)
                return value_77
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_dc9f9fa7d1 = False
def fn____npm_cache_packages_e149b34141797f1bdf_dc9f9fa7d1(state, local_t2p_l379_bc5cb47596_0, local_t2p_l380_2a14d53fa9_1, local_t2p_l381_1f63369ed3_2, local_t2p_l382_eec980ca0d_3, local_t2p_l383_c3ad26a57c_4, local_t2p_l384_0b8bfe78f7_5, local_t2p_l385_56d5c46ce1_6, local_t2p_l386_24bcf44e94_7):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_dc9f9fa7d1"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_dc9f9fa7d1, unit_232313f05355, unit_3d0c4d3b503e, unit_978244ecfe9e, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac73ed8aef22, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f3e69b8f1871, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_dc9f9fa7d1:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_dc9f9fa7d1 = True
    with state._heap.frame(state, (local_t2p_l379_bc5cb47596_0, local_t2p_l380_2a14d53fa9_1, local_t2p_l381_1f63369ed3_2, local_t2p_l382_eec980ca0d_3, local_t2p_l383_c3ad26a57c_4, local_t2p_l384_0b8bfe78f7_5, local_t2p_l385_56d5c46ce1_6, local_t2p_l386_24bcf44e94_7,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_9 = _Cell("input")
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(False)
                _stmt_stack[-1].append(value_10)
                value_11 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_9, value_10)
                _stmt_stack[-1].append(value_11)
                local_t2p_l387_4172b1a838_11 = value_11
                _roots.scopes[-1].append(local_t2p_l387_4172b1a838_11)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_13 = local_t2p_l387_4172b1a838_11
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = local_t2p_l386_24bcf44e94_7.get()
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell("value")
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
                value_21 = local_t2p_l387_4172b1a838_11
                value_22 = _Cell(value_21)
                _stmt_stack[-1].append(value_22)
                value_23 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_22)
                _stmt_stack[-1].append(value_23)
                value_24 = _Cell(value_23)
                _stmt_stack[-1].append(value_24)
                value_25 = local_t2p_l381_1f63369ed3_2.get()
                _stmt_stack[-1].append(value_25)
                value_26 = _Cell(value_25)
                _stmt_stack[-1].append(value_26)
                value_27 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_26)
                _stmt_stack[-1].append(value_27)
                value_28 = _Cell(value_27)
                _stmt_stack[-1].append(value_28)
                value_29 = _Cell("Lt")
                _stmt_stack[-1].append(value_29)
                value_30 = unit_232313f05355.fn_t2p_rt_core_ts_jsRelational_367694____976b4adf7a(state, value_24, value_28, value_29)
                value_31 = value_30
                value_32 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_31,))
                _stmt_stack[-1].append(value_32)
                value_33 = _Cell(value_32)
                _stmt_stack[-1].append(value_33)
                value_34 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_33)
                if value_34:
                    _stmt_stack.append([])
                    try:
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                value_35 = local_t2p_l386_24bcf44e94_7.get()
                                _stmt_stack[-1].append(value_35)
                                value_36 = _Cell(value_35)
                                _stmt_stack[-1].append(value_36)
                                value_37 = _Cell("issues")
                                _stmt_stack[-1].append(value_37)
                                value_38 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_36, value_37)
                                _stmt_stack[-1].append(value_38)
                                local_t2p_l388_6f31287587_38 = value_38
                                _roots.scopes[-1].append(local_t2p_l388_6f31287587_38)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_40 = local_t2p_l388_6f31287587_38
                                value_41 = _Cell(value_40)
                                _stmt_stack[-1].append(value_41)
                                value_42 = "push"
                                value_43 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_42,))
                                _stmt_stack[-1].append(value_43)
                                value_44 = _Cell(value_43)
                                _stmt_stack[-1].append(value_44)
                                value_45 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_41, value_44)
                                _stmt_stack[-1].append(value_45)
                                local_t2p_l389_3da7494dc8_45 = value_45
                                _roots.scopes[-1].append(local_t2p_l389_3da7494dc8_45)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_47 = local_t2p_l388_6f31287587_38
                                value_48 = _Cell(value_47)
                                _stmt_stack[-1].append(value_48)
                                value_49 = local_t2p_l389_3da7494dc8_45
                                value_50 = _Cell(value_49)
                                _stmt_stack[-1].append(value_50)
                                value_51 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_48, value_50)
                                _stmt_stack[-1].append(value_51)
                                local_t2p_l390_a7b6cdc305_51 = value_51
                                _roots.scopes[-1].append(local_t2p_l390_a7b6cdc305_51)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_53 = local_t2p_l390_a7b6cdc305_51
                            value_54 = _Cell(value_53)
                            _stmt_stack[-1].append(value_54)
                            value_55 = local_t2p_l388_6f31287587_38
                            value_56 = _Cell(value_55)
                            _stmt_stack[-1].append(value_56)
                            value_57 = local_t2p_l389_3da7494dc8_45
                            value_58 = _Cell(value_57)
                            _stmt_stack[-1].append(value_58)
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    with _roots.heap.scope_context:
                                        with _roots.heap.statement_context:
                                            value_59 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsObjectNew_20922____a57459e7b5(state)
                                            _stmt_stack[-1].append(value_59)
                                            local_t2p_l391_0a6d4143c5_59 = value_59
                                            _roots.scopes[-1].append(local_t2p_l391_0a6d4143c5_59)
                                        with _roots.heap.statement_context:
                                            value_61 = local_t2p_l391_0a6d4143c5_59
                                            value_62 = _Cell(value_61)
                                            _stmt_stack[-1].append(value_62)
                                            value_63 = _Cell("origin")
                                            _stmt_stack[-1].append(value_63)
                                            value_64 = "bigint"
                                            value_65 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_64,))
                                            _stmt_stack[-1].append(value_65)
                                            value_66 = _Cell(value_65)
                                            _stmt_stack[-1].append(value_66)
                                            value_67 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_62, value_63, value_66)
                                        with _roots.heap.statement_context:
                                            value_68 = local_t2p_l391_0a6d4143c5_59
                                            value_69 = _Cell(value_68)
                                            _stmt_stack[-1].append(value_69)
                                            value_70 = _Cell("input")
                                            _stmt_stack[-1].append(value_70)
                                            value_71 = local_t2p_l387_4172b1a838_11
                                            value_72 = _Cell(value_71)
                                            _stmt_stack[-1].append(value_72)
                                            value_73 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_72)
                                            _stmt_stack[-1].append(value_73)
                                            value_74 = _Cell(value_73)
                                            _stmt_stack[-1].append(value_74)
                                            value_75 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_69, value_70, value_74)
                                        with _roots.heap.statement_context:
                                            value_76 = local_t2p_l391_0a6d4143c5_59
                                            value_77 = _Cell(value_76)
                                            _stmt_stack[-1].append(value_77)
                                            value_78 = _Cell("code")
                                            _stmt_stack[-1].append(value_78)
                                            value_79 = "too_small"
                                            value_80 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_79,))
                                            _stmt_stack[-1].append(value_80)
                                            value_81 = _Cell(value_80)
                                            _stmt_stack[-1].append(value_81)
                                            value_82 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_77, value_78, value_81)
                                        with _roots.heap.statement_context:
                                            value_83 = local_t2p_l391_0a6d4143c5_59
                                            value_84 = _Cell(value_83)
                                            _stmt_stack[-1].append(value_84)
                                            value_85 = _Cell("minimum")
                                            _stmt_stack[-1].append(value_85)
                                            value_86 = local_t2p_l381_1f63369ed3_2.get()
                                            _stmt_stack[-1].append(value_86)
                                            value_87 = _Cell(value_86)
                                            _stmt_stack[-1].append(value_87)
                                            value_88 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_87)
                                            _stmt_stack[-1].append(value_88)
                                            value_89 = _Cell(value_88)
                                            _stmt_stack[-1].append(value_89)
                                            value_90 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_84, value_85, value_89)
                                        with _roots.heap.statement_context:
                                            value_91 = local_t2p_l391_0a6d4143c5_59
                                            value_92 = _Cell(value_91)
                                            _stmt_stack[-1].append(value_92)
                                            value_93 = _Cell("inclusive")
                                            _stmt_stack[-1].append(value_93)
                                            value_94 = True
                                            value_95 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_94,))
                                            _stmt_stack[-1].append(value_95)
                                            value_96 = _Cell(value_95)
                                            _stmt_stack[-1].append(value_96)
                                            value_97 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_92, value_93, value_96)
                                        with _roots.heap.statement_context:
                                            value_98 = local_t2p_l391_0a6d4143c5_59
                                            value_99 = _Cell(value_98)
                                            _stmt_stack[-1].append(value_99)
                                            value_100 = _Cell("inst")
                                            _stmt_stack[-1].append(value_100)
                                            value_101 = local_t2p_l379_bc5cb47596_0.get()
                                            _stmt_stack[-1].append(value_101)
                                            value_102 = _Cell(value_101)
                                            _stmt_stack[-1].append(value_102)
                                            value_103 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_99, value_100, value_102)
                                        with _roots.heap.statement_context:
                                            value_104 = local_t2p_l391_0a6d4143c5_59
                                            value_105 = _Cell(value_104)
                                            _stmt_stack[-1].append(value_105)
                                            value_106 = _Cell("continue")
                                            _stmt_stack[-1].append(value_106)
                                            value_107 = local_t2p_l380_2a14d53fa9_1.get()
                                            _stmt_stack[-1].append(value_107)
                                            value_108 = _Cell(value_107)
                                            _stmt_stack[-1].append(value_108)
                                            value_109 = _Cell("abort")
                                            _stmt_stack[-1].append(value_109)
                                            value_110 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_108, value_109)
                                            _stmt_stack[-1].append(value_110)
                                            value_111 = _Cell(value_110)
                                            _stmt_stack[-1].append(value_111)
                                            value_112 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_111)
                                            value_113 = not (value_112)
                                            value_114 = value_113
                                            value_115 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_114,))
                                            _stmt_stack[-1].append(value_115)
                                            value_116 = _Cell(value_115)
                                            _stmt_stack[-1].append(value_116)
                                            value_117 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_105, value_106, value_116)
                                        value_118 = local_t2p_l391_0a6d4143c5_59
                                        value_119 = value_118
                                    value_120 = _Cell(value_119)
                                    _stmt_stack[-1].append(value_120)
                                    value_121 = _roots.keep(_Vector([value_120], 1))
                                    local_t2p_l392_0156687b58_121 = _roots.bind(_Cell(value_121))
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_123 = _roots.keep(local_t2p_l392_0156687b58_121)
                                value_124 = value_123
                            value_125 = _Cell(value_124)
                            _stmt_stack[-1].append(value_125)
                            value_126 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_54, value_56, value_58, value_125)
                            _stmt_stack[-1].append(value_126)
                            value_127 = value_126
                    except (_Return, _Thrown) as _stmt_error:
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
                value_128 = local_t2p_l387_4172b1a838_11
                value_129 = _Cell(value_128)
                _stmt_stack[-1].append(value_129)
                value_130 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_129)
                _stmt_stack[-1].append(value_130)
                value_131 = _Cell(value_130)
                _stmt_stack[-1].append(value_131)
                value_132 = local_t2p_l382_eec980ca0d_3.get()
                _stmt_stack[-1].append(value_132)
                value_133 = _Cell(value_132)
                _stmt_stack[-1].append(value_133)
                value_134 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_133)
                _stmt_stack[-1].append(value_134)
                value_135 = _Cell(value_134)
                _stmt_stack[-1].append(value_135)
                value_136 = _Cell("Gt")
                _stmt_stack[-1].append(value_136)
                value_137 = unit_232313f05355.fn_t2p_rt_core_ts_jsRelational_367694____976b4adf7a(state, value_131, value_135, value_136)
                value_138 = value_137
                value_139 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_138,))
                _stmt_stack[-1].append(value_139)
                value_140 = _Cell(value_139)
                _stmt_stack[-1].append(value_140)
                value_141 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_140)
                if value_141:
                    _stmt_stack.append([])
                    try:
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                value_142 = local_t2p_l386_24bcf44e94_7.get()
                                _stmt_stack[-1].append(value_142)
                                value_143 = _Cell(value_142)
                                _stmt_stack[-1].append(value_143)
                                value_144 = _Cell("issues")
                                _stmt_stack[-1].append(value_144)
                                value_145 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_143, value_144)
                                _stmt_stack[-1].append(value_145)
                                local_t2p_l393_684f42a4bb_145 = value_145
                                _roots.scopes[-1].append(local_t2p_l393_684f42a4bb_145)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_147 = local_t2p_l393_684f42a4bb_145
                                value_148 = _Cell(value_147)
                                _stmt_stack[-1].append(value_148)
                                value_149 = "push"
                                value_150 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_149,))
                                _stmt_stack[-1].append(value_150)
                                value_151 = _Cell(value_150)
                                _stmt_stack[-1].append(value_151)
                                value_152 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_148, value_151)
                                _stmt_stack[-1].append(value_152)
                                local_t2p_l394_ee865972b1_152 = value_152
                                _roots.scopes[-1].append(local_t2p_l394_ee865972b1_152)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_154 = local_t2p_l393_684f42a4bb_145
                                value_155 = _Cell(value_154)
                                _stmt_stack[-1].append(value_155)
                                value_156 = local_t2p_l394_ee865972b1_152
                                value_157 = _Cell(value_156)
                                _stmt_stack[-1].append(value_157)
                                value_158 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_155, value_157)
                                _stmt_stack[-1].append(value_158)
                                local_t2p_l395_a63f6b0a08_158 = value_158
                                _roots.scopes[-1].append(local_t2p_l395_a63f6b0a08_158)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_160 = local_t2p_l395_a63f6b0a08_158
                            value_161 = _Cell(value_160)
                            _stmt_stack[-1].append(value_161)
                            value_162 = local_t2p_l393_684f42a4bb_145
                            value_163 = _Cell(value_162)
                            _stmt_stack[-1].append(value_163)
                            value_164 = local_t2p_l394_ee865972b1_152
                            value_165 = _Cell(value_164)
                            _stmt_stack[-1].append(value_165)
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    with _roots.heap.scope_context:
                                        with _roots.heap.statement_context:
                                            value_166 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsObjectNew_20922____a57459e7b5(state)
                                            _stmt_stack[-1].append(value_166)
                                            local_t2p_l396_9ca710b6bd_166 = value_166
                                            _roots.scopes[-1].append(local_t2p_l396_9ca710b6bd_166)
                                        with _roots.heap.statement_context:
                                            value_168 = local_t2p_l396_9ca710b6bd_166
                                            value_169 = _Cell(value_168)
                                            _stmt_stack[-1].append(value_169)
                                            value_170 = _Cell("origin")
                                            _stmt_stack[-1].append(value_170)
                                            value_171 = "bigint"
                                            value_172 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_171,))
                                            _stmt_stack[-1].append(value_172)
                                            value_173 = _Cell(value_172)
                                            _stmt_stack[-1].append(value_173)
                                            value_174 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_169, value_170, value_173)
                                        with _roots.heap.statement_context:
                                            value_175 = local_t2p_l396_9ca710b6bd_166
                                            value_176 = _Cell(value_175)
                                            _stmt_stack[-1].append(value_176)
                                            value_177 = _Cell("input")
                                            _stmt_stack[-1].append(value_177)
                                            value_178 = local_t2p_l387_4172b1a838_11
                                            value_179 = _Cell(value_178)
                                            _stmt_stack[-1].append(value_179)
                                            value_180 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_179)
                                            _stmt_stack[-1].append(value_180)
                                            value_181 = _Cell(value_180)
                                            _stmt_stack[-1].append(value_181)
                                            value_182 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_176, value_177, value_181)
                                        with _roots.heap.statement_context:
                                            value_183 = local_t2p_l396_9ca710b6bd_166
                                            value_184 = _Cell(value_183)
                                            _stmt_stack[-1].append(value_184)
                                            value_185 = _Cell("code")
                                            _stmt_stack[-1].append(value_185)
                                            value_186 = "too_big"
                                            value_187 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_186,))
                                            _stmt_stack[-1].append(value_187)
                                            value_188 = _Cell(value_187)
                                            _stmt_stack[-1].append(value_188)
                                            value_189 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_184, value_185, value_188)
                                        with _roots.heap.statement_context:
                                            value_190 = local_t2p_l396_9ca710b6bd_166
                                            value_191 = _Cell(value_190)
                                            _stmt_stack[-1].append(value_191)
                                            value_192 = _Cell("maximum")
                                            _stmt_stack[-1].append(value_192)
                                            value_193 = local_t2p_l382_eec980ca0d_3.get()
                                            _stmt_stack[-1].append(value_193)
                                            value_194 = _Cell(value_193)
                                            _stmt_stack[-1].append(value_194)
                                            value_195 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_194)
                                            _stmt_stack[-1].append(value_195)
                                            value_196 = _Cell(value_195)
                                            _stmt_stack[-1].append(value_196)
                                            value_197 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_191, value_192, value_196)
                                        with _roots.heap.statement_context:
                                            value_198 = local_t2p_l396_9ca710b6bd_166
                                            value_199 = _Cell(value_198)
                                            _stmt_stack[-1].append(value_199)
                                            value_200 = _Cell("inclusive")
                                            _stmt_stack[-1].append(value_200)
                                            value_201 = True
                                            value_202 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_201,))
                                            _stmt_stack[-1].append(value_202)
                                            value_203 = _Cell(value_202)
                                            _stmt_stack[-1].append(value_203)
                                            value_204 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_199, value_200, value_203)
                                        with _roots.heap.statement_context:
                                            value_205 = local_t2p_l396_9ca710b6bd_166
                                            value_206 = _Cell(value_205)
                                            _stmt_stack[-1].append(value_206)
                                            value_207 = _Cell("inst")
                                            _stmt_stack[-1].append(value_207)
                                            value_208 = local_t2p_l379_bc5cb47596_0.get()
                                            _stmt_stack[-1].append(value_208)
                                            value_209 = _Cell(value_208)
                                            _stmt_stack[-1].append(value_209)
                                            value_210 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_206, value_207, value_209)
                                        with _roots.heap.statement_context:
                                            value_211 = local_t2p_l396_9ca710b6bd_166
                                            value_212 = _Cell(value_211)
                                            _stmt_stack[-1].append(value_212)
                                            value_213 = _Cell("continue")
                                            _stmt_stack[-1].append(value_213)
                                            value_214 = local_t2p_l380_2a14d53fa9_1.get()
                                            _stmt_stack[-1].append(value_214)
                                            value_215 = _Cell(value_214)
                                            _stmt_stack[-1].append(value_215)
                                            value_216 = _Cell("abort")
                                            _stmt_stack[-1].append(value_216)
                                            value_217 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_215, value_216)
                                            _stmt_stack[-1].append(value_217)
                                            value_218 = _Cell(value_217)
                                            _stmt_stack[-1].append(value_218)
                                            value_219 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_218)
                                            value_220 = not (value_219)
                                            value_221 = value_220
                                            value_222 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_221,))
                                            _stmt_stack[-1].append(value_222)
                                            value_223 = _Cell(value_222)
                                            _stmt_stack[-1].append(value_223)
                                            value_224 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_212, value_213, value_223)
                                        value_225 = local_t2p_l396_9ca710b6bd_166
                                        value_226 = value_225
                                    value_227 = _Cell(value_226)
                                    _stmt_stack[-1].append(value_227)
                                    value_228 = _roots.keep(_Vector([value_227], 1))
                                    local_t2p_l397_42544d1d8d_228 = _roots.bind(_Cell(value_228))
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_230 = _roots.keep(local_t2p_l397_42544d1d8d_228)
                                value_231 = value_230
                            value_232 = _Cell(value_231)
                            _stmt_stack[-1].append(value_232)
                            value_233 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_161, value_163, value_165, value_232)
                            _stmt_stack[-1].append(value_233)
                            value_234 = value_233
                    except (_Return, _Thrown) as _stmt_error:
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
                value_235 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _roots.operands[0].append(value_235)
                return value_235
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_3d3a7f6d2d = False
def fn____npm_cache_packages_e149b34141797f1bdf_3d3a7f6d2d(state, local_t2p_l519_8cffd8b1b1_0, local_t2p_l520_24a0ed1c81_1, local_t2p_l521_fb7dbd9e24_2, local_t2p_l522_60f1e343f3_3):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_3d3a7f6d2d"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_3d3a7f6d2d, unit_98aa1c93a33f, unit_c5fed1039dd5
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_3d3a7f6d2d:
        from pcc_npm_zod.units.v4.core.checks_200a5b4b9e.functions import part_6 as unit_98aa1c93a33f
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_3d3a7f6d2d = True
    with state._heap.frame(state, (local_t2p_l519_8cffd8b1b1_0, local_t2p_l520_24a0ed1c81_1, local_t2p_l521_fb7dbd9e24_2, local_t2p_l522_60f1e343f3_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l522_60f1e343f3_3.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l519_8cffd8b1b1_0.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l520_24a0ed1c81_1.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l522_60f1e343f3_3.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(0.0)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_12, value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = local_t2p_l522_60f1e343f3_3.get()
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(1.0)
                _stmt_stack[-1].append(value_18)
                value_19 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_17, value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = unit_98aa1c93a33f.fn____npm_cache_packages_e149b34141797f1bdf_e35963945e(state, value_6, value_8, value_10, value_15, value_20)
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_ee294eb8cb = False
def fn____npm_cache_packages_e149b34141797f1bdf_ee294eb8cb(state, local_t2p_l543_2f6cc98940_0, local_t2p_l544_4bfd037262_1, local_t2p_l545_923cc8f8e1_2, local_t2p_l546_a6850d7b55_3, local_t2p_l547_9596fa1b52_4, local_t2p_l548_ea772ff224_5):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_ee294eb8cb"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_ee294eb8cb, unit_c145ccf070f2, unit_c5fed1039dd5
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_ee294eb8cb:
        from pcc_npm_zod.units.v4.core.checks_200a5b4b9e.functions import part_b as unit_c145ccf070f2
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_ee294eb8cb = True
    with state._heap.frame(state, (local_t2p_l543_2f6cc98940_0, local_t2p_l544_4bfd037262_1, local_t2p_l545_923cc8f8e1_2, local_t2p_l546_a6850d7b55_3, local_t2p_l547_9596fa1b52_4, local_t2p_l548_ea772ff224_5,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_7 = local_t2p_l543_2f6cc98940_0.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l544_4bfd037262_1.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l548_ea772ff224_5.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = local_t2p_l545_923cc8f8e1_2.get()
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = local_t2p_l546_a6850d7b55_3.get()
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = local_t2p_l548_ea772ff224_5.get()
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = _Cell(0.0)
                _stmt_stack[-1].append(value_19)
                value_20 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_18, value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell(value_20)
                _stmt_stack[-1].append(value_21)
                value_22 = unit_c145ccf070f2.fn____npm_cache_packages_e149b34141797f1bdf_2796a7b114(state, value_8, value_10, value_12, value_14, value_16, value_21)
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_a3b8ce4ecc = False
def fn____npm_cache_packages_e149b34141797f1bdf_a3b8ce4ecc(state, local_t2p_l571_1d9b267f7c_0, local_t2p_l572_9c6a68fa26_1, local_t2p_l573_faea95a5e7_2, local_t2p_l574_0796ad2be3_3, local_t2p_l575_47f4bb310b_4, local_t2p_l576_40d0b7954d_5):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_a3b8ce4ecc"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_a3b8ce4ecc, unit_232313f05355, unit_27fa1200fdb8, unit_3d0c4d3b503e, unit_5f1acd6a945c, unit_978244ecfe9e, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac73ed8aef22, unit_c5fed1039dd5, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f3e69b8f1871, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_a3b8ce4ecc:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_npm_zod.units.v4.core import util_ddfb7f8cc2 as unit_27fa1200fdb8
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_a3b8ce4ecc = True
    with state._heap.frame(state, (local_t2p_l571_1d9b267f7c_0, local_t2p_l572_9c6a68fa26_1, local_t2p_l573_faea95a5e7_2, local_t2p_l574_0796ad2be3_3, local_t2p_l575_47f4bb310b_4, local_t2p_l576_40d0b7954d_5,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_7 = _Cell("input")
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(False)
                _stmt_stack[-1].append(value_8)
                value_9 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_7, value_8)
                _stmt_stack[-1].append(value_9)
                local_t2p_l577_ad277bd12b_9 = value_9
                _roots.scopes[-1].append(local_t2p_l577_ad277bd12b_9)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_11 = _Cell("units")
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(False)
                _stmt_stack[-1].append(value_12)
                value_13 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_11, value_12)
                _stmt_stack[-1].append(value_13)
                local_t2p_l578_3cf192e1e4_13 = value_13
                _roots.scopes[-1].append(local_t2p_l578_3cf192e1e4_13)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_15 = _Cell("length")
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(False)
                _stmt_stack[-1].append(value_16)
                value_17 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_15, value_16)
                _stmt_stack[-1].append(value_17)
                local_t2p_l579_5663c96628_17 = value_17
                _roots.scopes[-1].append(local_t2p_l579_5663c96628_17)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_19 = _Cell("origin")
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(False)
                _stmt_stack[-1].append(value_20)
                value_21 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_19, value_20)
                _stmt_stack[-1].append(value_21)
                local_t2p_l580_2e3b90f1e5_21 = value_21
                _roots.scopes[-1].append(local_t2p_l580_2e3b90f1e5_21)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_23 = local_t2p_l577_ad277bd12b_9
                value_24 = _Cell(value_23)
                _stmt_stack[-1].append(value_24)
                value_25 = local_t2p_l576_40d0b7954d_5.get()
                _stmt_stack[-1].append(value_25)
                value_26 = _Cell(value_25)
                _stmt_stack[-1].append(value_26)
                value_27 = _Cell("value")
                _stmt_stack[-1].append(value_27)
                value_28 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_26, value_27)
                _stmt_stack[-1].append(value_28)
                value_29 = _Cell(value_28)
                _stmt_stack[-1].append(value_29)
                value_30 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_24, value_29)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_31 = local_t2p_l578_3cf192e1e4_13
                value_32 = _Cell(value_31)
                _stmt_stack[-1].append(value_32)
                value_33 = local_t2p_l577_ad277bd12b_9
                value_34 = _Cell(value_33)
                _stmt_stack[-1].append(value_34)
                value_35 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_34)
                _stmt_stack[-1].append(value_35)
                value_36 = _Cell(value_35)
                _stmt_stack[-1].append(value_36)
                value_37 = _Cell("length")
                _stmt_stack[-1].append(value_37)
                value_38 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_36, value_37)
                _stmt_stack[-1].append(value_38)
                value_39 = _Cell(value_38)
                _stmt_stack[-1].append(value_39)
                value_40 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_32, value_39)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_41 = local_t2p_l579_5663c96628_17
                value_42 = _Cell(value_41)
                _stmt_stack[-1].append(value_42)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_43 = local_t2p_l577_ad277bd12b_9
                        value_44 = _Cell(value_43)
                        _stmt_stack[-1].append(value_44)
                        value_45 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_44)
                        _stmt_stack[-1].append(value_45)
                        value_46 = _Cell(value_45)
                        _stmt_stack[-1].append(value_46)
                        value_47 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsTypeof_132606____0bac68399c(state, value_46)
                        value_48 = value_47
                        value_49 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_48,))
                        _stmt_stack[-1].append(value_49)
                        value_50 = _Cell(value_49)
                        _stmt_stack[-1].append(value_50)
                        value_51 = "string"
                        value_52 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_51,))
                        _stmt_stack[-1].append(value_52)
                        value_53 = _Cell(value_52)
                        _stmt_stack[-1].append(value_53)
                        value_54 = unit_232313f05355.fn_t2p_rt_core_ts_jsStrictEqual_117061____1e7d8e9286(state, value_50, value_53)
                        value_55 = value_54
                        value_56 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_55,))
                        _stmt_stack[-1].append(value_56)
                        local_t2p_l581_a21ccbd132_56 = value_56
                        _roots.scopes[-1].append(local_t2p_l581_a21ccbd132_56)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_58 = local_t2p_l581_a21ccbd132_56
                    value_59 = _Cell(value_58)
                    _stmt_stack[-1].append(value_59)
                    value_60 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_59)
                    if value_60:
                        value_62 = local_t2p_l578_3cf192e1e4_13
                        value_63 = _Cell(value_62)
                        _stmt_stack[-1].append(value_63)
                        value_64 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_63)
                        _stmt_stack[-1].append(value_64)
                        value_65 = _Cell(value_64)
                        _stmt_stack[-1].append(value_65)
                        value_66 = local_t2p_l572_9c6a68fa26_1.get()
                        _stmt_stack[-1].append(value_66)
                        value_67 = _Cell(value_66)
                        _stmt_stack[-1].append(value_67)
                        value_68 = _Cell("maximum")
                        _stmt_stack[-1].append(value_68)
                        value_69 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_67, value_68)
                        _stmt_stack[-1].append(value_69)
                        value_70 = _Cell(value_69)
                        _stmt_stack[-1].append(value_70)
                        value_71 = _Cell("Gt")
                        _stmt_stack[-1].append(value_71)
                        value_72 = unit_232313f05355.fn_t2p_rt_core_ts_jsRelational_367694____976b4adf7a(state, value_65, value_70, value_71)
                        value_73 = value_72
                        value_74 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_73,))
                        _stmt_stack[-1].append(value_74)
                        value_61 = value_74
                    else:
                        value_75 = local_t2p_l581_a21ccbd132_56
                        value_61 = value_75
                    value_76 = _roots.keep(value_61)
                value_77 = _Cell(value_76)
                _stmt_stack[-1].append(value_77)
                value_78 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_77)
                if value_78:
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_80 = state.global____npm_cache_packages_e149b34141797f1bdf_c2a4b062bd.get()
                            _stmt_stack[-1].append(value_80)
                            value_81 = _Cell(value_80)
                            _stmt_stack[-1].append(value_81)
                            value_82 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleGetName_7e1a8f3bbb(state, value_81)
                            _stmt_stack[-1].append(value_82)
                            local_t2p_l582_9d7e92cd4c_82 = value_82
                            _roots.scopes[-1].append(local_t2p_l582_9d7e92cd4c_82)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_84 = local_t2p_l582_9d7e92cd4c_82
                            value_85 = _Cell(value_84)
                            _stmt_stack[-1].append(value_85)
                            value_86 = "codePointLength"
                            value_87 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_86,))
                            _stmt_stack[-1].append(value_87)
                            value_88 = _Cell(value_87)
                            _stmt_stack[-1].append(value_88)
                            value_89 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_85, value_88)
                            _stmt_stack[-1].append(value_89)
                            local_t2p_l583_86a49d153c_89 = value_89
                            _roots.scopes[-1].append(local_t2p_l583_86a49d153c_89)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_91 = local_t2p_l582_9d7e92cd4c_82
                            value_92 = _Cell(value_91)
                            _stmt_stack[-1].append(value_92)
                            value_93 = local_t2p_l583_86a49d153c_89
                            value_94 = _Cell(value_93)
                            _stmt_stack[-1].append(value_94)
                            value_95 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_92, value_94)
                            _stmt_stack[-1].append(value_95)
                            local_t2p_l584_57f02854f9_95 = value_95
                            _roots.scopes[-1].append(local_t2p_l584_57f02854f9_95)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_97 = local_t2p_l584_57f02854f9_95
                        value_98 = _Cell(value_97)
                        _stmt_stack[-1].append(value_98)
                        value_99 = local_t2p_l582_9d7e92cd4c_82
                        value_100 = _Cell(value_99)
                        _stmt_stack[-1].append(value_100)
                        value_101 = local_t2p_l583_86a49d153c_89
                        value_102 = _Cell(value_101)
                        _stmt_stack[-1].append(value_102)
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                value_103 = local_t2p_l577_ad277bd12b_9
                                value_104 = _Cell(value_103)
                                _stmt_stack[-1].append(value_104)
                                value_105 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_104)
                                _stmt_stack[-1].append(value_105)
                                value_106 = _Cell(value_105)
                                _stmt_stack[-1].append(value_106)
                                value_107 = _roots.keep(_Vector([value_106], 1))
                                local_t2p_l585_ac66cdd81c_107 = _roots.bind(_Cell(value_107))
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_109 = _roots.keep(local_t2p_l585_ac66cdd81c_107)
                            value_110 = value_109
                        value_111 = _Cell(value_110)
                        _stmt_stack[-1].append(value_111)
                        value_112 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_98, value_100, value_102, value_111)
                        _stmt_stack[-1].append(value_112)
                        value_113 = value_112
                    value_79 = value_113
                else:
                    value_114 = local_t2p_l578_3cf192e1e4_13
                    value_115 = _Cell(value_114)
                    _stmt_stack[-1].append(value_115)
                    value_116 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_115)
                    _stmt_stack[-1].append(value_116)
                    value_79 = value_116
                value_117 = _Cell(value_79)
                _stmt_stack[-1].append(value_117)
                value_118 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_42, value_117)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_119 = local_t2p_l579_5663c96628_17
                value_120 = _Cell(value_119)
                _stmt_stack[-1].append(value_120)
                value_121 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_120)
                _stmt_stack[-1].append(value_121)
                value_122 = _Cell(value_121)
                _stmt_stack[-1].append(value_122)
                value_123 = local_t2p_l572_9c6a68fa26_1.get()
                _stmt_stack[-1].append(value_123)
                value_124 = _Cell(value_123)
                _stmt_stack[-1].append(value_124)
                value_125 = _Cell("maximum")
                _stmt_stack[-1].append(value_125)
                value_126 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_124, value_125)
                _stmt_stack[-1].append(value_126)
                value_127 = _Cell(value_126)
                _stmt_stack[-1].append(value_127)
                value_128 = _Cell("Le")
                _stmt_stack[-1].append(value_128)
                value_129 = unit_232313f05355.fn_t2p_rt_core_ts_jsRelational_367694____976b4adf7a(state, value_122, value_127, value_128)
                value_130 = value_129
                value_131 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_130,))
                _stmt_stack[-1].append(value_131)
                value_132 = _Cell(value_131)
                _stmt_stack[-1].append(value_132)
                value_133 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_132)
                if value_133:
                    try:
                        value_134 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                        _roots.operands[0].append(value_134)
                        return value_134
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
                value_135 = local_t2p_l580_2e3b90f1e5_21
                value_136 = _Cell(value_135)
                _stmt_stack[-1].append(value_136)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_137 = state.global____npm_cache_packages_e149b34141797f1bdf_c2a4b062bd.get()
                        _stmt_stack[-1].append(value_137)
                        value_138 = _Cell(value_137)
                        _stmt_stack[-1].append(value_138)
                        value_139 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleGetName_7e1a8f3bbb(state, value_138)
                        _stmt_stack[-1].append(value_139)
                        local_t2p_l586_d888c7611e_139 = value_139
                        _roots.scopes[-1].append(local_t2p_l586_d888c7611e_139)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_141 = local_t2p_l586_d888c7611e_139
                        value_142 = _Cell(value_141)
                        _stmt_stack[-1].append(value_142)
                        value_143 = "getLengthableOrigin"
                        value_144 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_143,))
                        _stmt_stack[-1].append(value_144)
                        value_145 = _Cell(value_144)
                        _stmt_stack[-1].append(value_145)
                        value_146 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_142, value_145)
                        _stmt_stack[-1].append(value_146)
                        local_t2p_l587_ef53ba7415_146 = value_146
                        _roots.scopes[-1].append(local_t2p_l587_ef53ba7415_146)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_148 = local_t2p_l586_d888c7611e_139
                        value_149 = _Cell(value_148)
                        _stmt_stack[-1].append(value_149)
                        value_150 = local_t2p_l587_ef53ba7415_146
                        value_151 = _Cell(value_150)
                        _stmt_stack[-1].append(value_151)
                        value_152 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_149, value_151)
                        _stmt_stack[-1].append(value_152)
                        local_t2p_l588_bc059e6636_152 = value_152
                        _roots.scopes[-1].append(local_t2p_l588_bc059e6636_152)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_154 = local_t2p_l588_bc059e6636_152
                    value_155 = _Cell(value_154)
                    _stmt_stack[-1].append(value_155)
                    value_156 = local_t2p_l586_d888c7611e_139
                    value_157 = _Cell(value_156)
                    _stmt_stack[-1].append(value_157)
                    value_158 = local_t2p_l587_ef53ba7415_146
                    value_159 = _Cell(value_158)
                    _stmt_stack[-1].append(value_159)
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_160 = local_t2p_l577_ad277bd12b_9
                            value_161 = _Cell(value_160)
                            _stmt_stack[-1].append(value_161)
                            value_162 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_161)
                            _stmt_stack[-1].append(value_162)
                            value_163 = _Cell(value_162)
                            _stmt_stack[-1].append(value_163)
                            value_164 = _roots.keep(_Vector([value_163], 1))
                            local_t2p_l589_4a5b73129b_164 = _roots.bind(_Cell(value_164))
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_166 = _roots.keep(local_t2p_l589_4a5b73129b_164)
                        value_167 = value_166
                    value_168 = _Cell(value_167)
                    _stmt_stack[-1].append(value_168)
                    value_169 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_155, value_157, value_159, value_168)
                    _stmt_stack[-1].append(value_169)
                    value_170 = value_169
                value_171 = _Cell(value_170)
                _stmt_stack[-1].append(value_171)
                value_172 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_136, value_171)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                        value_173 = local_t2p_l576_40d0b7954d_5.get()
                        _stmt_stack[-1].append(value_173)
                        value_174 = _Cell(value_173)
                        _stmt_stack[-1].append(value_174)
                        value_175 = _Cell("issues")
                        _stmt_stack[-1].append(value_175)
                        value_176 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_174, value_175)
                        _stmt_stack[-1].append(value_176)
                        local_t2p_l590_c8a82b8591_176 = value_176
                        _roots.scopes[-1].append(local_t2p_l590_c8a82b8591_176)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_178 = local_t2p_l590_c8a82b8591_176
                        value_179 = _Cell(value_178)
                        _stmt_stack[-1].append(value_179)
                        value_180 = "push"
                        value_181 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_180,))
                        _stmt_stack[-1].append(value_181)
                        value_182 = _Cell(value_181)
                        _stmt_stack[-1].append(value_182)
                        value_183 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_179, value_182)
                        _stmt_stack[-1].append(value_183)
                        local_t2p_l591_f4ccb114d8_183 = value_183
                        _roots.scopes[-1].append(local_t2p_l591_f4ccb114d8_183)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_185 = local_t2p_l590_c8a82b8591_176
                        value_186 = _Cell(value_185)
                        _stmt_stack[-1].append(value_186)
                        value_187 = local_t2p_l591_f4ccb114d8_183
                        value_188 = _Cell(value_187)
                        _stmt_stack[-1].append(value_188)
                        value_189 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_186, value_188)
                        _stmt_stack[-1].append(value_189)
                        local_t2p_l592_8741627745_189 = value_189
                        _roots.scopes[-1].append(local_t2p_l592_8741627745_189)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_191 = local_t2p_l592_8741627745_189
                    value_192 = _Cell(value_191)
                    _stmt_stack[-1].append(value_192)
                    value_193 = local_t2p_l590_c8a82b8591_176
                    value_194 = _Cell(value_193)
                    _stmt_stack[-1].append(value_194)
                    value_195 = local_t2p_l591_f4ccb114d8_183
                    value_196 = _Cell(value_195)
                    _stmt_stack[-1].append(value_196)
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    value_197 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsObjectNew_20922____a57459e7b5(state)
                                    _stmt_stack[-1].append(value_197)
                                    local_t2p_l593_49880a0aff_197 = value_197
                                    _roots.scopes[-1].append(local_t2p_l593_49880a0aff_197)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_199 = local_t2p_l593_49880a0aff_197
                                    value_200 = _Cell(value_199)
                                    _stmt_stack[-1].append(value_200)
                                    value_201 = _Cell("origin")
                                    _stmt_stack[-1].append(value_201)
                                    value_202 = local_t2p_l580_2e3b90f1e5_21
                                    value_203 = _Cell(value_202)
                                    _stmt_stack[-1].append(value_203)
                                    value_204 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_203)
                                    _stmt_stack[-1].append(value_204)
                                    value_205 = _Cell(value_204)
                                    _stmt_stack[-1].append(value_205)
                                    value_206 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_200, value_201, value_205)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_207 = local_t2p_l593_49880a0aff_197
                                    value_208 = _Cell(value_207)
                                    _stmt_stack[-1].append(value_208)
                                    value_209 = _Cell("code")
                                    _stmt_stack[-1].append(value_209)
                                    value_210 = "too_big"
                                    value_211 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_210,))
                                    _stmt_stack[-1].append(value_211)
                                    value_212 = _Cell(value_211)
                                    _stmt_stack[-1].append(value_212)
                                    value_213 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_208, value_209, value_212)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_214 = local_t2p_l593_49880a0aff_197
                                    value_215 = _Cell(value_214)
                                    _stmt_stack[-1].append(value_215)
                                    value_216 = _Cell("maximum")
                                    _stmt_stack[-1].append(value_216)
                                    value_217 = local_t2p_l572_9c6a68fa26_1.get()
                                    _stmt_stack[-1].append(value_217)
                                    value_218 = _Cell(value_217)
                                    _stmt_stack[-1].append(value_218)
                                    value_219 = _Cell("maximum")
                                    _stmt_stack[-1].append(value_219)
                                    value_220 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_218, value_219)
                                    _stmt_stack[-1].append(value_220)
                                    value_221 = _Cell(value_220)
                                    _stmt_stack[-1].append(value_221)
                                    value_222 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_215, value_216, value_221)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_223 = local_t2p_l593_49880a0aff_197
                                    value_224 = _Cell(value_223)
                                    _stmt_stack[-1].append(value_224)
                                    value_225 = _Cell("inclusive")
                                    _stmt_stack[-1].append(value_225)
                                    value_226 = True
                                    value_227 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_226,))
                                    _stmt_stack[-1].append(value_227)
                                    value_228 = _Cell(value_227)
                                    _stmt_stack[-1].append(value_228)
                                    value_229 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_224, value_225, value_228)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_230 = local_t2p_l593_49880a0aff_197
                                    value_231 = _Cell(value_230)
                                    _stmt_stack[-1].append(value_231)
                                    value_232 = _Cell("input")
                                    _stmt_stack[-1].append(value_232)
                                    value_233 = local_t2p_l577_ad277bd12b_9
                                    value_234 = _Cell(value_233)
                                    _stmt_stack[-1].append(value_234)
                                    value_235 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_234)
                                    _stmt_stack[-1].append(value_235)
                                    value_236 = _Cell(value_235)
                                    _stmt_stack[-1].append(value_236)
                                    value_237 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_231, value_232, value_236)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_238 = local_t2p_l593_49880a0aff_197
                                    value_239 = _Cell(value_238)
                                    _stmt_stack[-1].append(value_239)
                                    value_240 = _Cell("inst")
                                    _stmt_stack[-1].append(value_240)
                                    value_241 = local_t2p_l571_1d9b267f7c_0.get()
                                    _stmt_stack[-1].append(value_241)
                                    value_242 = _Cell(value_241)
                                    _stmt_stack[-1].append(value_242)
                                    value_243 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_239, value_240, value_242)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_244 = local_t2p_l593_49880a0aff_197
                                    value_245 = _Cell(value_244)
                                    _stmt_stack[-1].append(value_245)
                                    value_246 = _Cell("continue")
                                    _stmt_stack[-1].append(value_246)
                                    value_247 = local_t2p_l572_9c6a68fa26_1.get()
                                    _stmt_stack[-1].append(value_247)
                                    value_248 = _Cell(value_247)
                                    _stmt_stack[-1].append(value_248)
                                    value_249 = _Cell("abort")
                                    _stmt_stack[-1].append(value_249)
                                    value_250 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_248, value_249)
                                    _stmt_stack[-1].append(value_250)
                                    value_251 = _Cell(value_250)
                                    _stmt_stack[-1].append(value_251)
                                    value_252 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_251)
                                    value_253 = not (value_252)
                                    value_254 = value_253
                                    value_255 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_254,))
                                    _stmt_stack[-1].append(value_255)
                                    value_256 = _Cell(value_255)
                                    _stmt_stack[-1].append(value_256)
                                    value_257 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_245, value_246, value_256)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_258 = local_t2p_l593_49880a0aff_197
                                value_259 = value_258
                            value_260 = _Cell(value_259)
                            _stmt_stack[-1].append(value_260)
                            value_261 = _roots.keep(_Vector([value_260], 1))
                            local_t2p_l594_2eb9e74e20_261 = _roots.bind(_Cell(value_261))
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_263 = _roots.keep(local_t2p_l594_2eb9e74e20_261)
                        value_264 = value_263
                    value_265 = _Cell(value_264)
                    _stmt_stack[-1].append(value_265)
                    value_266 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_192, value_194, value_196, value_265)
                    _stmt_stack[-1].append(value_266)
                    value_267 = value_266
            except (_Return, _Thrown) as _stmt_error:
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
                value_268 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _roots.operands[0].append(value_268)
                return value_268
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_67d14847ba = False
def fn____npm_cache_packages_e149b34141797f1bdf_67d14847ba(state, local_t2p_l792_e80decd9ae_0, local_t2p_l793_344a959441_1, local_t2p_l794_27b0d47a26_2, local_t2p_l795_04ea3e215e_3, local_t2p_l796_5bc983b448_4, local_t2p_l797_4bfa0013d6_5):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_67d14847ba"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_67d14847ba, unit_3d0c4d3b503e, unit_7b3fe7ddb961, unit_978244ecfe9e, unit_a3f5c78ce292, unit_ac73ed8aef22, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f3e69b8f1871
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_67d14847ba:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_67d14847ba = True
    with state._heap.frame(state, (local_t2p_l792_e80decd9ae_0, local_t2p_l793_344a959441_1, local_t2p_l794_27b0d47a26_2, local_t2p_l795_04ea3e215e_3, local_t2p_l796_5bc983b448_4, local_t2p_l797_4bfa0013d6_5,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_7 = local_t2p_l793_344a959441_1.get()
                        _stmt_stack[-1].append(value_7)
                        value_8 = _Cell(value_7)
                        _stmt_stack[-1].append(value_8)
                        value_9 = _Cell("pattern")
                        _stmt_stack[-1].append(value_9)
                        value_10 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_8, value_9)
                        _stmt_stack[-1].append(value_10)
                        local_t2p_l798_4cfe301086_10 = value_10
                        _roots.scopes[-1].append(local_t2p_l798_4cfe301086_10)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_12 = "lastIndex"
                        value_13 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_12,))
                        local_t2p_l799_63244c57b8_13 = value_13
                        _roots.scopes[-1].append(local_t2p_l799_63244c57b8_13)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    with _roots.heap.scope_context:
                        try:
                            value_15 = 0.0
                            value_16 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_15,))
                            local_t2p_l800_01416cdfca_16 = value_16
                            _roots.scopes[-1].append(local_t2p_l800_01416cdfca_16)
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_18 = local_t2p_l798_4cfe301086_10
                            value_19 = _Cell(value_18)
                            _stmt_stack[-1].append(value_19)
                            value_20 = local_t2p_l799_63244c57b8_13
                            value_21 = _Cell(value_20)
                            _stmt_stack[-1].append(value_21)
                            value_22 = local_t2p_l800_01416cdfca_16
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
                        value_26 = local_t2p_l800_01416cdfca_16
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
                        value_29 = local_t2p_l793_344a959441_1.get()
                        _stmt_stack[-1].append(value_29)
                        value_30 = _Cell(value_29)
                        _stmt_stack[-1].append(value_30)
                        value_31 = _Cell("pattern")
                        _stmt_stack[-1].append(value_31)
                        value_32 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_30, value_31)
                        _stmt_stack[-1].append(value_32)
                        local_t2p_l801_04995216b3_32 = value_32
                        _roots.scopes[-1].append(local_t2p_l801_04995216b3_32)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_34 = local_t2p_l801_04995216b3_32
                        value_35 = _Cell(value_34)
                        _stmt_stack[-1].append(value_35)
                        value_36 = "test"
                        value_37 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_36,))
                        _stmt_stack[-1].append(value_37)
                        value_38 = _Cell(value_37)
                        _stmt_stack[-1].append(value_38)
                        value_39 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_35, value_38)
                        _stmt_stack[-1].append(value_39)
                        local_t2p_l802_ff0ab0d4d6_39 = value_39
                        _roots.scopes[-1].append(local_t2p_l802_ff0ab0d4d6_39)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_41 = local_t2p_l801_04995216b3_32
                        value_42 = _Cell(value_41)
                        _stmt_stack[-1].append(value_42)
                        value_43 = local_t2p_l802_ff0ab0d4d6_39
                        value_44 = _Cell(value_43)
                        _stmt_stack[-1].append(value_44)
                        value_45 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_42, value_44)
                        _stmt_stack[-1].append(value_45)
                        local_t2p_l803_d977491218_45 = value_45
                        _roots.scopes[-1].append(local_t2p_l803_d977491218_45)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_47 = local_t2p_l803_d977491218_45
                    value_48 = _Cell(value_47)
                    _stmt_stack[-1].append(value_48)
                    value_49 = local_t2p_l801_04995216b3_32
                    value_50 = _Cell(value_49)
                    _stmt_stack[-1].append(value_50)
                    value_51 = local_t2p_l802_ff0ab0d4d6_39
                    value_52 = _Cell(value_51)
                    _stmt_stack[-1].append(value_52)
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_53 = local_t2p_l797_4bfa0013d6_5.get()
                            _stmt_stack[-1].append(value_53)
                            value_54 = _Cell(value_53)
                            _stmt_stack[-1].append(value_54)
                            value_55 = _Cell("value")
                            _stmt_stack[-1].append(value_55)
                            value_56 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_54, value_55)
                            _stmt_stack[-1].append(value_56)
                            value_57 = _Cell(value_56)
                            _stmt_stack[-1].append(value_57)
                            value_58 = _roots.keep(_Vector([value_57], 1))
                            local_t2p_l804_35ac0914a3_58 = _roots.bind(_Cell(value_58))
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_60 = _roots.keep(local_t2p_l804_35ac0914a3_58)
                        value_61 = value_60
                    value_62 = _Cell(value_61)
                    _stmt_stack[-1].append(value_62)
                    value_63 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_48, value_50, value_52, value_62)
                    _stmt_stack[-1].append(value_63)
                    value_64 = value_63
                value_65 = _Cell(value_64)
                _stmt_stack[-1].append(value_65)
                value_66 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_65)
                if value_66:
                    try:
                        value_67 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                        _roots.operands[0].append(value_67)
                        return value_67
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
                        value_68 = local_t2p_l797_4bfa0013d6_5.get()
                        _stmt_stack[-1].append(value_68)
                        value_69 = _Cell(value_68)
                        _stmt_stack[-1].append(value_69)
                        value_70 = _Cell("issues")
                        _stmt_stack[-1].append(value_70)
                        value_71 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_69, value_70)
                        _stmt_stack[-1].append(value_71)
                        local_t2p_l805_7b21692dbc_71 = value_71
                        _roots.scopes[-1].append(local_t2p_l805_7b21692dbc_71)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_73 = local_t2p_l805_7b21692dbc_71
                        value_74 = _Cell(value_73)
                        _stmt_stack[-1].append(value_74)
                        value_75 = "push"
                        value_76 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_75,))
                        _stmt_stack[-1].append(value_76)
                        value_77 = _Cell(value_76)
                        _stmt_stack[-1].append(value_77)
                        value_78 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_74, value_77)
                        _stmt_stack[-1].append(value_78)
                        local_t2p_l806_16615175a1_78 = value_78
                        _roots.scopes[-1].append(local_t2p_l806_16615175a1_78)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_80 = local_t2p_l805_7b21692dbc_71
                        value_81 = _Cell(value_80)
                        _stmt_stack[-1].append(value_81)
                        value_82 = local_t2p_l806_16615175a1_78
                        value_83 = _Cell(value_82)
                        _stmt_stack[-1].append(value_83)
                        value_84 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_81, value_83)
                        _stmt_stack[-1].append(value_84)
                        local_t2p_l807_11a7516021_84 = value_84
                        _roots.scopes[-1].append(local_t2p_l807_11a7516021_84)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_86 = local_t2p_l807_11a7516021_84
                    value_87 = _Cell(value_86)
                    _stmt_stack[-1].append(value_87)
                    value_88 = local_t2p_l805_7b21692dbc_71
                    value_89 = _Cell(value_88)
                    _stmt_stack[-1].append(value_89)
                    value_90 = local_t2p_l806_16615175a1_78
                    value_91 = _Cell(value_90)
                    _stmt_stack[-1].append(value_91)
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    value_92 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsObjectNew_20922____a57459e7b5(state)
                                    _stmt_stack[-1].append(value_92)
                                    local_t2p_l808_fcfd6368a8_92 = value_92
                                    _roots.scopes[-1].append(local_t2p_l808_fcfd6368a8_92)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_94 = local_t2p_l808_fcfd6368a8_92
                                    value_95 = _Cell(value_94)
                                    _stmt_stack[-1].append(value_95)
                                    value_96 = _Cell("origin")
                                    _stmt_stack[-1].append(value_96)
                                    value_97 = "string"
                                    value_98 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_97,))
                                    _stmt_stack[-1].append(value_98)
                                    value_99 = _Cell(value_98)
                                    _stmt_stack[-1].append(value_99)
                                    value_100 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_95, value_96, value_99)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_101 = local_t2p_l808_fcfd6368a8_92
                                    value_102 = _Cell(value_101)
                                    _stmt_stack[-1].append(value_102)
                                    value_103 = _Cell("code")
                                    _stmt_stack[-1].append(value_103)
                                    value_104 = "invalid_format"
                                    value_105 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_104,))
                                    _stmt_stack[-1].append(value_105)
                                    value_106 = _Cell(value_105)
                                    _stmt_stack[-1].append(value_106)
                                    value_107 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_102, value_103, value_106)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_108 = local_t2p_l808_fcfd6368a8_92
                                    value_109 = _Cell(value_108)
                                    _stmt_stack[-1].append(value_109)
                                    value_110 = _Cell("format")
                                    _stmt_stack[-1].append(value_110)
                                    value_111 = "regex"
                                    value_112 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_111,))
                                    _stmt_stack[-1].append(value_112)
                                    value_113 = _Cell(value_112)
                                    _stmt_stack[-1].append(value_113)
                                    value_114 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_109, value_110, value_113)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_115 = local_t2p_l808_fcfd6368a8_92
                                    value_116 = _Cell(value_115)
                                    _stmt_stack[-1].append(value_116)
                                    value_117 = _Cell("input")
                                    _stmt_stack[-1].append(value_117)
                                    value_118 = local_t2p_l797_4bfa0013d6_5.get()
                                    _stmt_stack[-1].append(value_118)
                                    value_119 = _Cell(value_118)
                                    _stmt_stack[-1].append(value_119)
                                    value_120 = _Cell("value")
                                    _stmt_stack[-1].append(value_120)
                                    value_121 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_119, value_120)
                                    _stmt_stack[-1].append(value_121)
                                    value_122 = _Cell(value_121)
                                    _stmt_stack[-1].append(value_122)
                                    value_123 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_116, value_117, value_122)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_124 = local_t2p_l808_fcfd6368a8_92
                                    value_125 = _Cell(value_124)
                                    _stmt_stack[-1].append(value_125)
                                    value_126 = _Cell("pattern")
                                    _stmt_stack[-1].append(value_126)
                                    with _roots.heap.scope_context:
                                        with _roots.heap.statement_context:
                                            value_127 = local_t2p_l793_344a959441_1.get()
                                            _stmt_stack[-1].append(value_127)
                                            value_128 = _Cell(value_127)
                                            _stmt_stack[-1].append(value_128)
                                            value_129 = _Cell("pattern")
                                            _stmt_stack[-1].append(value_129)
                                            value_130 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_128, value_129)
                                            _stmt_stack[-1].append(value_130)
                                            local_t2p_l809_89e6ac0d34_130 = value_130
                                            _roots.scopes[-1].append(local_t2p_l809_89e6ac0d34_130)
                                        with _roots.heap.statement_context:
                                            value_132 = local_t2p_l809_89e6ac0d34_130
                                            value_133 = _Cell(value_132)
                                            _stmt_stack[-1].append(value_133)
                                            value_134 = "toString"
                                            value_135 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_134,))
                                            _stmt_stack[-1].append(value_135)
                                            value_136 = _Cell(value_135)
                                            _stmt_stack[-1].append(value_136)
                                            value_137 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_133, value_136)
                                            _stmt_stack[-1].append(value_137)
                                            local_t2p_l810_81e3dd0f30_137 = value_137
                                            _roots.scopes[-1].append(local_t2p_l810_81e3dd0f30_137)
                                        with _roots.heap.statement_context:
                                            value_139 = local_t2p_l809_89e6ac0d34_130
                                            value_140 = _Cell(value_139)
                                            _stmt_stack[-1].append(value_140)
                                            value_141 = local_t2p_l810_81e3dd0f30_137
                                            value_142 = _Cell(value_141)
                                            _stmt_stack[-1].append(value_142)
                                            value_143 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_140, value_142)
                                            _stmt_stack[-1].append(value_143)
                                            local_t2p_l811_dbc73851c1_143 = value_143
                                            _roots.scopes[-1].append(local_t2p_l811_dbc73851c1_143)
                                        value_145 = local_t2p_l811_dbc73851c1_143
                                        value_146 = _Cell(value_145)
                                        _stmt_stack[-1].append(value_146)
                                        value_147 = local_t2p_l809_89e6ac0d34_130
                                        value_148 = _Cell(value_147)
                                        _stmt_stack[-1].append(value_148)
                                        value_149 = local_t2p_l810_81e3dd0f30_137
                                        value_150 = _Cell(value_149)
                                        _stmt_stack[-1].append(value_150)
                                        def value_151():
                                            with _roots.heap.scope_context:
                                                try:
                                                    value_152 = _Vector([], 0)
                                                    local_t2p_l812_8be75d12a9_152 = _roots.bind(_Cell(value_152))
                                                finally:
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                                value_154 = _roots.keep(local_t2p_l812_8be75d12a9_152)
                                                value_155 = value_154
                                            return value_155
                                        value_156 = _roots.keep(value_151())
                                        value_157 = _Cell(value_156)
                                        _stmt_stack[-1].append(value_157)
                                        value_158 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_146, value_148, value_150, value_157)
                                        _stmt_stack[-1].append(value_158)
                                        value_159 = value_158
                                    value_160 = _Cell(value_159)
                                    _stmt_stack[-1].append(value_160)
                                    value_161 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_125, value_126, value_160)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_162 = local_t2p_l808_fcfd6368a8_92
                                    value_163 = _Cell(value_162)
                                    _stmt_stack[-1].append(value_163)
                                    value_164 = _Cell("inst")
                                    _stmt_stack[-1].append(value_164)
                                    value_165 = local_t2p_l792_e80decd9ae_0.get()
                                    _stmt_stack[-1].append(value_165)
                                    value_166 = _Cell(value_165)
                                    _stmt_stack[-1].append(value_166)
                                    value_167 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_163, value_164, value_166)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_168 = local_t2p_l808_fcfd6368a8_92
                                    value_169 = _Cell(value_168)
                                    _stmt_stack[-1].append(value_169)
                                    value_170 = _Cell("continue")
                                    _stmt_stack[-1].append(value_170)
                                    value_171 = local_t2p_l793_344a959441_1.get()
                                    _stmt_stack[-1].append(value_171)
                                    value_172 = _Cell(value_171)
                                    _stmt_stack[-1].append(value_172)
                                    value_173 = _Cell("abort")
                                    _stmt_stack[-1].append(value_173)
                                    value_174 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_172, value_173)
                                    _stmt_stack[-1].append(value_174)
                                    value_175 = _Cell(value_174)
                                    _stmt_stack[-1].append(value_175)
                                    value_176 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_175)
                                    value_177 = not (value_176)
                                    value_178 = value_177
                                    value_179 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_178,))
                                    _stmt_stack[-1].append(value_179)
                                    value_180 = _Cell(value_179)
                                    _stmt_stack[-1].append(value_180)
                                    value_181 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_169, value_170, value_180)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_182 = local_t2p_l808_fcfd6368a8_92
                                value_183 = value_182
                            value_184 = _Cell(value_183)
                            _stmt_stack[-1].append(value_184)
                            value_185 = _roots.keep(_Vector([value_184], 1))
                            local_t2p_l813_c80be2be52_185 = _roots.bind(_Cell(value_185))
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_187 = _roots.keep(local_t2p_l813_c80be2be52_185)
                        value_188 = value_187
                    value_189 = _Cell(value_188)
                    _stmt_stack[-1].append(value_189)
                    value_190 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_87, value_89, value_91, value_189)
                    _stmt_stack[-1].append(value_190)
                    value_191 = value_190
            except (_Return, _Thrown) as _stmt_error:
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
                value_192 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _roots.operands[0].append(value_192)
                return value_192
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_93ffb8eda4 = False
def fn____npm_cache_packages_e149b34141797f1bdf_93ffb8eda4(state, local_t2p_l1110_fb1984120f_0, local_t2p_l1111_d7942d751b_1, local_t2p_l1112_37cf3d75dc_2, local_t2p_l1113_b2a2107126_3, local_t2p_l1114_b0fac9944d_4, local_t2p_l1115_dbd1b89ee8_5, local_t2p_l1116_2736728410_6):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_93ffb8eda4"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_93ffb8eda4, unit_19a025ef17d0, unit_232313f05355, unit_24be71d3a32a, unit_3d0c4d3b503e, unit_4d89f1d7a209, unit_51fda80c043a, unit_73e301235121, unit_8bbb157562b1, unit_978244ecfe9e, unit_9cf40e83cb9a, unit_a28d0c353178, unit_a3ec58c45c64, unit_a3f5c78ce292, unit_ac73ed8aef22, unit_ac97b36f10d7, unit_c5fed1039dd5, unit_d79bc5f7d0bd, unit_de618a50001c, unit_eb829ee37b31, unit_f27a6b9cd6f7, unit_f3e69b8f1871, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_93ffb8eda4:
        from pcc_npm_zod.units.v4.core.checks_200a5b4b9e.functions import part_d as unit_19a025ef17d0
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_npm_zod.units.v4.core.checks_200a5b4b9e.functions import part_c as unit_24be71d3a32a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_npm_zod.units.v4.core.checks_200a5b4b9e.functions import part_7 as unit_a3ec58c45c64
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_npm_zod.units.v4.core.checks_200a5b4b9e.functions import part_4 as unit_ac97b36f10d7
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_93ffb8eda4 = True
    with state._heap.frame(state, (local_t2p_l1110_fb1984120f_0, local_t2p_l1111_d7942d751b_1, local_t2p_l1112_37cf3d75dc_2, local_t2p_l1113_b2a2107126_3, local_t2p_l1114_b0fac9944d_4, local_t2p_l1115_dbd1b89ee8_5, local_t2p_l1116_2736728410_6,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_8 = _Cell("input")
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(False)
                _stmt_stack[-1].append(value_9)
                value_10 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_8, value_9)
                _stmt_stack[-1].append(value_10)
                local_t2p_l1117_af23be2dfd_10 = _roots.bind(_Cell(value_10))
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_12 = _Cell("proms")
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(True)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_12, value_13)
                _stmt_stack[-1].append(value_14)
                local_t2p_l1118_aebb9bd0d5_14 = _roots.bind(_Cell(value_14))
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_16 = local_t2p_l1116_2736728410_6.get()
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell("value")
                _stmt_stack[-1].append(value_18)
                value_19 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_17, value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_1
                _stmt_stack[-1].append(value_21)
                value_22 = _Cell(value_21)
                _stmt_stack[-1].append(value_22)
                value_23 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsLooseEqual_117412____4d80f3138b(state, value_20, value_22)
                value_24 = value_23
                value_25 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_24,))
                _stmt_stack[-1].append(value_25)
                value_26 = _Cell(value_25)
                _stmt_stack[-1].append(value_26)
                value_27 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_26)
                if value_27:
                    _stmt_stack.append([])
                    try:
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                value_28 = local_t2p_l1116_2736728410_6.get()
                                _stmt_stack[-1].append(value_28)
                                value_29 = _Cell(value_28)
                                _stmt_stack[-1].append(value_29)
                                value_30 = _Cell("issues")
                                _stmt_stack[-1].append(value_30)
                                value_31 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_29, value_30)
                                _stmt_stack[-1].append(value_31)
                                local_t2p_l1119_a7f4635d43_31 = value_31
                                _roots.scopes[-1].append(local_t2p_l1119_a7f4635d43_31)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_33 = local_t2p_l1119_a7f4635d43_31
                                value_34 = _Cell(value_33)
                                _stmt_stack[-1].append(value_34)
                                value_35 = "push"
                                value_36 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_35,))
                                _stmt_stack[-1].append(value_36)
                                value_37 = _Cell(value_36)
                                _stmt_stack[-1].append(value_37)
                                value_38 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_34, value_37)
                                _stmt_stack[-1].append(value_38)
                                local_t2p_l1120_c39107b961_38 = value_38
                                _roots.scopes[-1].append(local_t2p_l1120_c39107b961_38)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_40 = local_t2p_l1119_a7f4635d43_31
                                value_41 = _Cell(value_40)
                                _stmt_stack[-1].append(value_41)
                                value_42 = local_t2p_l1120_c39107b961_38
                                value_43 = _Cell(value_42)
                                _stmt_stack[-1].append(value_43)
                                value_44 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_41, value_43)
                                _stmt_stack[-1].append(value_44)
                                local_t2p_l1121_bb05cbfa67_44 = value_44
                                _roots.scopes[-1].append(local_t2p_l1121_bb05cbfa67_44)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_46 = local_t2p_l1121_bb05cbfa67_44
                            value_47 = _Cell(value_46)
                            _stmt_stack[-1].append(value_47)
                            value_48 = local_t2p_l1119_a7f4635d43_31
                            value_49 = _Cell(value_48)
                            _stmt_stack[-1].append(value_49)
                            value_50 = local_t2p_l1120_c39107b961_38
                            value_51 = _Cell(value_50)
                            _stmt_stack[-1].append(value_51)
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    with _roots.heap.scope_context:
                                        with _roots.heap.statement_context:
                                            value_52 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsObjectNew_20922____a57459e7b5(state)
                                            _stmt_stack[-1].append(value_52)
                                            local_t2p_l1122_b3c1f89f72_52 = value_52
                                            _roots.scopes[-1].append(local_t2p_l1122_b3c1f89f72_52)
                                        with _roots.heap.statement_context:
                                            value_54 = local_t2p_l1122_b3c1f89f72_52
                                            value_55 = _Cell(value_54)
                                            _stmt_stack[-1].append(value_55)
                                            value_56 = _Cell("expected")
                                            _stmt_stack[-1].append(value_56)
                                            value_57 = "object"
                                            value_58 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_57,))
                                            _stmt_stack[-1].append(value_58)
                                            value_59 = _Cell(value_58)
                                            _stmt_stack[-1].append(value_59)
                                            value_60 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_55, value_56, value_59)
                                        with _roots.heap.statement_context:
                                            value_61 = local_t2p_l1122_b3c1f89f72_52
                                            value_62 = _Cell(value_61)
                                            _stmt_stack[-1].append(value_62)
                                            value_63 = _Cell("code")
                                            _stmt_stack[-1].append(value_63)
                                            value_64 = "invalid_type"
                                            value_65 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_64,))
                                            _stmt_stack[-1].append(value_65)
                                            value_66 = _Cell(value_65)
                                            _stmt_stack[-1].append(value_66)
                                            value_67 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_62, value_63, value_66)
                                        with _roots.heap.statement_context:
                                            value_68 = local_t2p_l1122_b3c1f89f72_52
                                            value_69 = _Cell(value_68)
                                            _stmt_stack[-1].append(value_69)
                                            value_70 = _Cell("input")
                                            _stmt_stack[-1].append(value_70)
                                            value_71 = local_t2p_l1116_2736728410_6.get()
                                            _stmt_stack[-1].append(value_71)
                                            value_72 = _Cell(value_71)
                                            _stmt_stack[-1].append(value_72)
                                            value_73 = _Cell("value")
                                            _stmt_stack[-1].append(value_73)
                                            value_74 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_72, value_73)
                                            _stmt_stack[-1].append(value_74)
                                            value_75 = _Cell(value_74)
                                            _stmt_stack[-1].append(value_75)
                                            value_76 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_69, value_70, value_75)
                                        with _roots.heap.statement_context:
                                            value_77 = local_t2p_l1122_b3c1f89f72_52
                                            value_78 = _Cell(value_77)
                                            _stmt_stack[-1].append(value_78)
                                            value_79 = _Cell("inst")
                                            _stmt_stack[-1].append(value_79)
                                            value_80 = local_t2p_l1110_fb1984120f_0.get()
                                            _stmt_stack[-1].append(value_80)
                                            value_81 = _Cell(value_80)
                                            _stmt_stack[-1].append(value_81)
                                            value_82 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_78, value_79, value_81)
                                        value_83 = local_t2p_l1122_b3c1f89f72_52
                                        value_84 = value_83
                                    value_85 = _Cell(value_84)
                                    _stmt_stack[-1].append(value_85)
                                    value_86 = _roots.keep(_Vector([value_85], 1))
                                    local_t2p_l1123_ac5b5e871f_86 = _roots.bind(_Cell(value_86))
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_88 = _roots.keep(local_t2p_l1123_ac5b5e871f_86)
                                value_89 = value_88
                            value_90 = _Cell(value_89)
                            _stmt_stack[-1].append(value_90)
                            value_91 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_47, value_49, value_51, value_90)
                            _stmt_stack[-1].append(value_91)
                            value_92 = value_91
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_93 = _Cell("undefined")
                        _stmt_stack[-1].append(value_93)
                        value_94 = _Cell(True)
                        _stmt_stack[-1].append(value_94)
                        value_95 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_93, value_94)
                        _stmt_stack[-1].append(value_95)
                        raise _Return(value_95)
                    except (_Return, _Thrown) as _stmt_error:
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
                    _stmt_stack.append([])
                    try:
                        value_96 = local_t2p_l1112_37cf3d75dc_2.get()
                        _stmt_stack[-1].append(value_96)
                        value_97 = _Cell(value_96)
                        _stmt_stack[-1].append(value_97)
                        value_98 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_97)
                        _stmt_stack[-1].append(value_98)
                        local_t2p_l1124_23445257a5_98 = value_98
                        _roots.scopes[-1].append(local_t2p_l1124_23445257a5_98)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_100 = local_t2p_l1124_23445257a5_98
                    value_101 = value_100.tag
                    value_102 = value_101 == 0
                    value_103 = value_102
                    if not value_102:
                        value_104 = local_t2p_l1124_23445257a5_98
                        value_105 = value_104.tag
                        value_106 = value_105 == 1
                        value_103 = value_106
                    if value_103:
                        with _roots.heap.scope_context:
                            with _roots.heap.scope_context:
                                with _roots.heap.statement_context:
                                    with _roots.heap.scope_context:
                                        with _roots.heap.statement_context:
                                            def value_108():
                                                with _roots.heap.scope_context:
                                                    with _roots.heap.statement_context:
                                                        value_109 = _Cell("Reflect")
                                                        _stmt_stack[-1].append(value_109)
                                                        value_110 = _Cell(True)
                                                        _stmt_stack[-1].append(value_110)
                                                        value_111 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_109, value_110)
                                                        _stmt_stack[-1].append(value_111)
                                                        local_t2p_l1125_d5b13939e9_111 = value_111
                                                        _roots.scopes[-1].append(local_t2p_l1125_d5b13939e9_111)
                                                    with _roots.heap.statement_context:
                                                        value_113 = local_t2p_l1125_d5b13939e9_111
                                                        value_114 = _Cell(value_113)
                                                        _stmt_stack[-1].append(value_114)
                                                        value_115 = "ownKeys"
                                                        value_116 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_115,))
                                                        _stmt_stack[-1].append(value_116)
                                                        value_117 = _Cell(value_116)
                                                        _stmt_stack[-1].append(value_117)
                                                        value_118 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_114, value_117)
                                                        _stmt_stack[-1].append(value_118)
                                                        local_t2p_l1126_0bb08889cf_118 = value_118
                                                        _roots.scopes[-1].append(local_t2p_l1126_0bb08889cf_118)
                                                    with _roots.heap.statement_context:
                                                        value_120 = local_t2p_l1125_d5b13939e9_111
                                                        value_121 = _Cell(value_120)
                                                        _stmt_stack[-1].append(value_121)
                                                        value_122 = local_t2p_l1126_0bb08889cf_118
                                                        value_123 = _Cell(value_122)
                                                        _stmt_stack[-1].append(value_123)
                                                        value_124 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_121, value_123)
                                                        _stmt_stack[-1].append(value_124)
                                                        local_t2p_l1127_4f25995696_124 = value_124
                                                        _roots.scopes[-1].append(local_t2p_l1127_4f25995696_124)
                                                    value_126 = local_t2p_l1127_4f25995696_124
                                                    value_127 = _Cell(value_126)
                                                    _stmt_stack[-1].append(value_127)
                                                    value_128 = local_t2p_l1125_d5b13939e9_111
                                                    value_129 = _Cell(value_128)
                                                    _stmt_stack[-1].append(value_129)
                                                    value_130 = local_t2p_l1126_0bb08889cf_118
                                                    value_131 = _Cell(value_130)
                                                    _stmt_stack[-1].append(value_131)
                                                    with _roots.heap.scope_context:
                                                        with _roots.heap.statement_context:
                                                            value_132 = local_t2p_l1111_d7942d751b_1.get()
                                                            _stmt_stack[-1].append(value_132)
                                                            value_133 = _Cell(value_132)
                                                            _stmt_stack[-1].append(value_133)
                                                            value_134 = _Cell("shape")
                                                            _stmt_stack[-1].append(value_134)
                                                            value_135 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_133, value_134)
                                                            _stmt_stack[-1].append(value_135)
                                                            value_136 = _Cell(value_135)
                                                            _stmt_stack[-1].append(value_136)
                                                            value_137 = _roots.keep(_Vector([value_136], 1))
                                                            local_t2p_l1128_a1f5f07b7e_137 = _roots.bind(_Cell(value_137))
                                                        value_139 = _roots.keep(local_t2p_l1128_a1f5f07b7e_137)
                                                        value_140 = value_139
                                                    value_141 = _Cell(value_140)
                                                    _stmt_stack[-1].append(value_141)
                                                    value_142 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_127, value_129, value_131, value_141)
                                                    _stmt_stack[-1].append(value_142)
                                                    value_143 = value_142
                                                return value_143
                                            value_144 = _roots.keep(value_108())
                                            local_t2p_l1129_24b8944fa4_144 = value_144
                                            _roots.scopes[-1].append(local_t2p_l1129_24b8944fa4_144)
                                        _stmt_stack.append([])
                                        try:
                                            value_146 = local_t2p_l1129_24b8944fa4_144
                                            value_147 = _Cell(value_146)
                                            _stmt_stack[-1].append(value_147)
                                            value_148 = "map"
                                            value_149 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_148,))
                                            _stmt_stack[-1].append(value_149)
                                            value_150 = _Cell(value_149)
                                            _stmt_stack[-1].append(value_150)
                                            value_151 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_147, value_150)
                                            _stmt_stack[-1].append(value_151)
                                            local_t2p_l1130_1245eab668_151 = value_151
                                            _roots.scopes[-1].append(local_t2p_l1130_1245eab668_151)
                                        except (_Return, _Thrown) as _stmt_error:
                                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                _stmt_stack[-2].append(_stmt_error.value)
                                            raise
                                        finally:
                                            _stmt_stack.pop()
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        _stmt_stack.append([])
                                        try:
                                            value_153 = local_t2p_l1129_24b8944fa4_144
                                            value_154 = _Cell(value_153)
                                            _stmt_stack[-1].append(value_154)
                                            value_155 = local_t2p_l1130_1245eab668_151
                                            value_156 = _Cell(value_155)
                                            _stmt_stack[-1].append(value_156)
                                            value_157 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_154, value_156)
                                            _stmt_stack[-1].append(value_157)
                                            local_t2p_l1131_ecf8788dfa_157 = value_157
                                            _roots.scopes[-1].append(local_t2p_l1131_ecf8788dfa_157)
                                        except (_Return, _Thrown) as _stmt_error:
                                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                _stmt_stack[-2].append(_stmt_error.value)
                                            raise
                                        finally:
                                            _stmt_stack.pop()
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        value_159 = local_t2p_l1131_ecf8788dfa_157
                                        value_160 = _Cell(value_159)
                                        _stmt_stack[-1].append(value_160)
                                        value_161 = local_t2p_l1129_24b8944fa4_144
                                        value_162 = _Cell(value_161)
                                        _stmt_stack[-1].append(value_162)
                                        value_163 = local_t2p_l1130_1245eab668_151
                                        value_164 = _Cell(value_163)
                                        _stmt_stack[-1].append(value_164)
                                        def value_165():
                                            with _roots.heap.scope_context:
                                                with _roots.heap.statement_context:
                                                    value_166 = _Cell("")
                                                    _stmt_stack[-1].append(value_166)
                                                    value_167 = _Cell(1.0)
                                                    _stmt_stack[-1].append(value_167)
                                                    value_168 = _Cell("(key) => [key, def.shape[key]]")
                                                    _stmt_stack[-1].append(value_168)
                                                    value_169 = _Cell(False)
                                                    _stmt_stack[-1].append(value_169)
                                                    value_170 = _Cell(True)
                                                    _stmt_stack[-1].append(value_170)
                                                    value_171 = local_t2p_l1111_d7942d751b_1.get()
                                                    _stmt_stack[-1].append(value_171)
                                                    value_172 = _Cell(value_171)
                                                    _stmt_stack[-1].append(value_172)
                                                    def value_173(capture0):
                                                        def invoke(argument1, argument2, argument3, argument4):
                                                            return unit_24be71d3a32a.fn____npm_cache_packages_e149b34141797f1bdf_b8084961be(state, capture0, _Cell(argument1), _Cell(argument2), _Cell(argument3), _Cell(argument4))
                                                        def clone():
                                                            value_174 = capture0.get()
                                                            value_175 = _storage._copy_e18b50ad06c684(value_174, True)
                                                            value_176 = _Cell(value_175)
                                                            return value_173(value_176)
                                                        return _Function(unit_24be71d3a32a.fn____npm_cache_packages_e149b34141797f1bdf_b8084961be, invoke, clone, state._function_code(unit_24be71d3a32a.fn____npm_cache_packages_e149b34141797f1bdf_b8084961be), (state, capture0,))
                                                    value_177 = _roots.keep(value_173(value_172))
                                                    value_178 = _Cell(value_177)
                                                    _stmt_stack[-1].append(value_178)
                                                    value_179 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSourceCallable_69742____9385e20999(state, value_166, value_167, value_168, value_169, value_170, value_178)
                                                    _stmt_stack[-1].append(value_179)
                                                    value_180 = _Cell(value_179)
                                                    _stmt_stack[-1].append(value_180)
                                                    value_181 = _roots.keep(_Vector([value_180], 1))
                                                    local_t2p_l1132_4570ac54ee_181 = _roots.bind(_Cell(value_181))
                                                value_183 = _roots.keep(local_t2p_l1132_4570ac54ee_181)
                                                value_184 = value_183
                                            return value_184
                                        value_185 = _roots.keep(value_165())
                                        value_186 = _Cell(value_185)
                                        _stmt_stack[-1].append(value_186)
                                        value_187 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_160, value_162, value_164, value_186)
                                        _stmt_stack[-1].append(value_187)
                                        value_188 = value_187
                                    local_t2p_l1133_0ef4a9882e_188 = value_188
                                    _roots.scopes[-1].append(local_t2p_l1133_0ef4a9882e_188)
                                _stmt_stack.append([])
                                try:
                                    value_190 = local_t2p_l1112_37cf3d75dc_2.get()
                                    _stmt_stack[-1].append(value_190)
                                    value_191 = _Cell(value_190)
                                    _stmt_stack[-1].append(value_191)
                                    value_192 = local_t2p_l1133_0ef4a9882e_188
                                    value_193 = _Cell(value_192)
                                    _stmt_stack[-1].append(value_193)
                                    value_194 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_191, value_193)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_195 = local_t2p_l1133_0ef4a9882e_188
                                value_196 = value_195
                            value_197 = _roots.keep(value_196)
                        value_107 = value_197
                    else:
                        value_198 = local_t2p_l1124_23445257a5_98
                        value_107 = value_198
                    value_199 = _roots.keep(value_107)
            _stmt_stack.append([])
            try:
                value_200 = local_t2p_l1117_af23be2dfd_10.get()
                _stmt_stack[-1].append(value_200)
                value_201 = _Cell(value_200)
                _stmt_stack[-1].append(value_201)
                value_202 = local_t2p_l1116_2736728410_6.get()
                _stmt_stack[-1].append(value_202)
                value_203 = _Cell(value_202)
                _stmt_stack[-1].append(value_203)
                value_204 = _Cell("value")
                _stmt_stack[-1].append(value_204)
                value_205 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_203, value_204)
                _stmt_stack[-1].append(value_205)
                value_206 = _Cell(value_205)
                _stmt_stack[-1].append(value_206)
                value_207 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_201, value_206)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_208 = local_t2p_l1118_aebb9bd0d5_14.get()
                _stmt_stack[-1].append(value_208)
                value_209 = _Cell(value_208)
                _stmt_stack[-1].append(value_209)
                value_210 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_210)
                value_211 = _Cell(value_210)
                _stmt_stack[-1].append(value_211)
                value_212 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_209, value_211)
            except (_Return, _Thrown) as _stmt_error:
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
                        value_213 = local_t2p_l1112_37cf3d75dc_2.get()
                        _stmt_stack[-1].append(value_213)
                        value_214 = _Cell(value_213)
                        _stmt_stack[-1].append(value_214)
                        value_215 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_214)
                        _stmt_stack[-1].append(value_215)
                        value_216 = _Cell(value_215)
                        _stmt_stack[-1].append(value_216)
                        value_217 = unit_de618a50001c.fn_t2p_rt_core_ts_jsForOfStart_282654____0e673d8674(state, value_216)
                        _stmt_stack[-1].append(value_217)
                        local_t2p_l1134_0760a10d62_217 = _roots.bind(_Cell(value_217))
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_219 = local_t2p_l1134_0760a10d62_217.get()
                        _stmt_stack[-1].append(value_219)
                        value_220 = _Cell(value_219)
                        _stmt_stack[-1].append(value_220)
                        value_221 = _Cell(0.0)
                        _stmt_stack[-1].append(value_221)
                        value_222 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsForOfNext_285968____797d5c4ddc(state, value_220, value_221)
                        local_t2p_l1135_2adecf0759_222 = value_222
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_224 = None
                        try:
                            try:
                                with _roots.heap.statement_context:
                                    while True:
                                        try:
                                            value_226 = local_t2p_l1135_2adecf0759_222
                                            value_227 = value_226 >= 0.0
                                            value_228 = value_227
                                        finally:
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        if not value_228:
                                            break
                                        try:
                                            def value_229():
                                                nonlocal local_t2p_l1135_2adecf0759_222
                                                with _roots.heap.scope_context:
                                                    with _roots.heap.statement_context:
                                                        value_230 = local_t2p_l1134_0760a10d62_217.get()
                                                        _stmt_stack[-1].append(value_230)
                                                        value_231 = _Cell(value_230)
                                                        _stmt_stack[-1].append(value_231)
                                                        value_232 = local_t2p_l1135_2adecf0759_222
                                                        value_233 = _Cell(value_232)
                                                        _stmt_stack[-1].append(value_233)
                                                        value_234 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsForOfAt_287495____d78341d09b(state, value_231, value_233)
                                                        _stmt_stack[-1].append(value_234)
                                                        value_235 = _Cell(value_234)
                                                        _stmt_stack[-1].append(value_235)
                                                        value_236 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArrayOf_397482____28538d40eb(state, value_235)
                                                        _stmt_stack[-1].append(value_236)
                                                        local_t2p_l1136_47c7ec5d96_236 = _roots.bind(_Cell(value_236))
                                                    with _roots.heap.statement_context:
                                                        with _roots.heap.scope_context:
                                                            try:
                                                                local_t2p_l1137_12b0df9f81_237 = _roots.bind(_Cell(None, False))
                                                            finally:
                                                                if _stmt_heap.tables:
                                                                    _stmt_heap.work += 1
                                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                        _stmt_heap.collect()
                                                            with _roots.heap.statement_context:
                                                                value_239 = None
                                                                try:
                                                                    try:
                                                                        with _roots.heap.statement_context:
                                                                            value_241 = local_t2p_l1136_47c7ec5d96_236.get()
                                                                            _stmt_stack[-1].append(value_241)
                                                                            value_242 = _Cell(value_241)
                                                                            _stmt_stack[-1].append(value_242)
                                                                            value_243 = _Cell(0.0)
                                                                            _stmt_stack[-1].append(value_243)
                                                                            value_244 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsDestructureGet_398312___519dd5382c(state, value_242, value_243)
                                                                            _stmt_stack[-1].append(value_244)
                                                                            local_t2p_l1137_12b0df9f81_237.value = value_244
                                                                    except _Thrown as value_240:
                                                                        if value_240.type_key == "_exception_e18b50ad06c684":
                                                                            with _roots.heap.scope_context:
                                                                                local_t2p_l1138_803c20f5a9_244 = _roots.bind(_Cell(value_240.value))
                                                                                with _roots.heap.statement_context:
                                                                                    value_246 = None
                                                                                    try:
                                                                                        try:
                                                                                            def value_248():
                                                                                                nonlocal local_t2p_l1135_2adecf0759_222
                                                                                                with _roots.heap.statement_context:
                                                                                                    value_249 = None
                                                                                                    try:
                                                                                                        try:
                                                                                                            with _roots.heap.statement_context:
                                                                                                                value_251 = local_t2p_l1136_47c7ec5d96_236.get()
                                                                                                                _stmt_stack[-1].append(value_251)
                                                                                                                value_252 = _Cell(value_251)
                                                                                                                _stmt_stack[-1].append(value_252)
                                                                                                                value_253 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsDestructureClose_399571_2cfc2a0c8b(state, value_252)
                                                                                                        except _Thrown as value_250:
                                                                                                            if value_250.type_key == "_exception_e18b50ad06c684":
                                                                                                                with _roots.heap.scope_context:
                                                                                                                    local_t2p_l1139_adc0719576_253 = _roots.bind(_Cell(value_250.value))
                                                                                                            else:
                                                                                                                raise
                                                                                                    except BaseException as value_250:
                                                                                                        value_249 = value_250
                                                                                                    if not isinstance(value_249, (_Exit, _Abort)):
                                                                                                        try:
                                                                                                            with _Unwinding(state, value_249):
                                                                                                                pass
                                                                                                        except BaseException as value_250:
                                                                                                            value_249 = value_250
                                                                                                    if value_249 is not None:
                                                                                                        raise value_249
                                                                                            value_248()
                                                                                        except _Thrown as value_247:
                                                                                            if value_247.type_key == "_exception_e18b50ad06c684":
                                                                                                with _roots.heap.scope_context:
                                                                                                    local_t2p_l1140_d1dba124eb_254 = _roots.bind(_Cell(value_247.value))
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
                                                                                with _roots.heap.statement_context:
                                                                                    value_256 = local_t2p_l1138_803c20f5a9_244.get()
                                                                                    _stmt_stack[-1].append(value_256)
                                                                                    raise _Thrown("_exception_e18b50ad06c684", value_256, True)
                                                                        else:
                                                                            raise
                                                                except BaseException as value_240:
                                                                    value_239 = value_240
                                                                if not isinstance(value_239, (_Exit, _Abort)):
                                                                    try:
                                                                        with _Unwinding(state, value_239):
                                                                            pass
                                                                    except BaseException as value_240:
                                                                        value_239 = value_240
                                                                if value_239 is not None:
                                                                    raise value_239
                                                            value_257 = local_t2p_l1137_12b0df9f81_237.get()
                                                            _stmt_stack[-1].append(value_257)
                                                            value_258 = value_257
                                                        local_t2p_l1141_7fa8b14fcb_258 = value_258
                                                        _roots.scopes[-1].append(local_t2p_l1141_7fa8b14fcb_258)
                                                    with _roots.heap.statement_context:
                                                        with _roots.heap.scope_context:
                                                            try:
                                                                local_t2p_l1142_1894439895_259 = _roots.bind(_Cell(None, False))
                                                            finally:
                                                                if _stmt_heap.tables:
                                                                    _stmt_heap.work += 1
                                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                        _stmt_heap.collect()
                                                            with _roots.heap.statement_context:
                                                                value_261 = None
                                                                try:
                                                                    try:
                                                                        with _roots.heap.statement_context:
                                                                            value_263 = local_t2p_l1136_47c7ec5d96_236.get()
                                                                            _stmt_stack[-1].append(value_263)
                                                                            value_264 = _Cell(value_263)
                                                                            _stmt_stack[-1].append(value_264)
                                                                            value_265 = _Cell(1.0)
                                                                            _stmt_stack[-1].append(value_265)
                                                                            value_266 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsDestructureGet_398312___519dd5382c(state, value_264, value_265)
                                                                            _stmt_stack[-1].append(value_266)
                                                                            local_t2p_l1142_1894439895_259.value = value_266
                                                                    except _Thrown as value_262:
                                                                        if value_262.type_key == "_exception_e18b50ad06c684":
                                                                            with _roots.heap.scope_context:
                                                                                local_t2p_l1143_8eebfb4069_266 = _roots.bind(_Cell(value_262.value))
                                                                                with _roots.heap.statement_context:
                                                                                    value_268 = None
                                                                                    try:
                                                                                        try:
                                                                                            def value_270():
                                                                                                nonlocal local_t2p_l1135_2adecf0759_222
                                                                                                with _roots.heap.statement_context:
                                                                                                    value_271 = None
                                                                                                    try:
                                                                                                        try:
                                                                                                            with _roots.heap.statement_context:
                                                                                                                value_273 = local_t2p_l1136_47c7ec5d96_236.get()
                                                                                                                _stmt_stack[-1].append(value_273)
                                                                                                                value_274 = _Cell(value_273)
                                                                                                                _stmt_stack[-1].append(value_274)
                                                                                                                value_275 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsDestructureClose_399571_2cfc2a0c8b(state, value_274)
                                                                                                        except _Thrown as value_272:
                                                                                                            if value_272.type_key == "_exception_e18b50ad06c684":
                                                                                                                with _roots.heap.scope_context:
                                                                                                                    local_t2p_l1144_c87b11c899_275 = _roots.bind(_Cell(value_272.value))
                                                                                                            else:
                                                                                                                raise
                                                                                                    except BaseException as value_272:
                                                                                                        value_271 = value_272
                                                                                                    if not isinstance(value_271, (_Exit, _Abort)):
                                                                                                        try:
                                                                                                            with _Unwinding(state, value_271):
                                                                                                                pass
                                                                                                        except BaseException as value_272:
                                                                                                            value_271 = value_272
                                                                                                    if value_271 is not None:
                                                                                                        raise value_271
                                                                                            value_270()
                                                                                        except _Thrown as value_269:
                                                                                            if value_269.type_key == "_exception_e18b50ad06c684":
                                                                                                with _roots.heap.scope_context:
                                                                                                    local_t2p_l1145_410750a4d8_276 = _roots.bind(_Cell(value_269.value))
                                                                                            else:
                                                                                                raise
                                                                                    except BaseException as value_269:
                                                                                        value_268 = value_269
                                                                                    if not isinstance(value_268, (_Exit, _Abort)):
                                                                                        try:
                                                                                            with _Unwinding(state, value_268):
                                                                                                pass
                                                                                        except BaseException as value_269:
                                                                                            value_268 = value_269
                                                                                    if value_268 is not None:
                                                                                        raise value_268
                                                                                with _roots.heap.statement_context:
                                                                                    value_278 = local_t2p_l1143_8eebfb4069_266.get()
                                                                                    _stmt_stack[-1].append(value_278)
                                                                                    raise _Thrown("_exception_e18b50ad06c684", value_278, True)
                                                                        else:
                                                                            raise
                                                                except BaseException as value_262:
                                                                    value_261 = value_262
                                                                if not isinstance(value_261, (_Exit, _Abort)):
                                                                    try:
                                                                        with _Unwinding(state, value_261):
                                                                            pass
                                                                    except BaseException as value_262:
                                                                        value_261 = value_262
                                                                if value_261 is not None:
                                                                    raise value_261
                                                            value_279 = local_t2p_l1142_1894439895_259.get()
                                                            _stmt_stack[-1].append(value_279)
                                                            value_280 = value_279
                                                        local_t2p_l1146_cfff42b6f7_280 = value_280
                                                        _roots.scopes[-1].append(local_t2p_l1146_cfff42b6f7_280)
                                                    with _roots.heap.statement_context:
                                                        value_282 = local_t2p_l1136_47c7ec5d96_236.get()
                                                        _stmt_stack[-1].append(value_282)
                                                        value_283 = _Cell(value_282)
                                                        _stmt_stack[-1].append(value_283)
                                                        value_284 = _Cell(2.0)
                                                        _stmt_stack[-1].append(value_284)
                                                        value_285 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDestructureFinish_39923_6ae9ec326d(state, value_283, value_284)
                                                    with _roots.heap.statement_context:
                                                        value_286 = _Cell("result")
                                                        _stmt_stack[-1].append(value_286)
                                                        value_287 = _Cell(False)
                                                        _stmt_stack[-1].append(value_287)
                                                        value_288 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_286, value_287)
                                                        _stmt_stack[-1].append(value_288)
                                                        local_t2p_l1147_0f0441cc3f_288 = value_288
                                                        _roots.scopes[-1].append(local_t2p_l1147_0f0441cc3f_288)
                                                    with _roots.heap.statement_context:
                                                        value_290 = local_t2p_l1147_0f0441cc3f_288
                                                        value_291 = _Cell(value_290)
                                                        _stmt_stack[-1].append(value_291)
                                                        with _roots.heap.scope_context:
                                                            with _roots.heap.statement_context:
                                                                value_292 = local_t2p_l1146_cfff42b6f7_280
                                                                value_293 = _Cell(value_292)
                                                                _stmt_stack[-1].append(value_293)
                                                                value_294 = _Cell("_zod")
                                                                _stmt_stack[-1].append(value_294)
                                                                value_295 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_293, value_294)
                                                                _stmt_stack[-1].append(value_295)
                                                                local_t2p_l1148_47a2de92d5_295 = value_295
                                                                _roots.scopes[-1].append(local_t2p_l1148_47a2de92d5_295)
                                                            with _roots.heap.statement_context:
                                                                value_297 = local_t2p_l1148_47a2de92d5_295
                                                                value_298 = _Cell(value_297)
                                                                _stmt_stack[-1].append(value_298)
                                                                value_299 = "run"
                                                                value_300 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_299,))
                                                                _stmt_stack[-1].append(value_300)
                                                                value_301 = _Cell(value_300)
                                                                _stmt_stack[-1].append(value_301)
                                                                value_302 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_298, value_301)
                                                                _stmt_stack[-1].append(value_302)
                                                                local_t2p_l1149_9821e3a5c3_302 = value_302
                                                                _roots.scopes[-1].append(local_t2p_l1149_9821e3a5c3_302)
                                                            with _roots.heap.statement_context:
                                                                value_304 = local_t2p_l1148_47a2de92d5_295
                                                                value_305 = _Cell(value_304)
                                                                _stmt_stack[-1].append(value_305)
                                                                value_306 = local_t2p_l1149_9821e3a5c3_302
                                                                value_307 = _Cell(value_306)
                                                                _stmt_stack[-1].append(value_307)
                                                                value_308 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_305, value_307)
                                                                _stmt_stack[-1].append(value_308)
                                                                local_t2p_l1150_5c304d2740_308 = value_308
                                                                _roots.scopes[-1].append(local_t2p_l1150_5c304d2740_308)
                                                            value_310 = local_t2p_l1150_5c304d2740_308
                                                            value_311 = _Cell(value_310)
                                                            _stmt_stack[-1].append(value_311)
                                                            value_312 = local_t2p_l1148_47a2de92d5_295
                                                            value_313 = _Cell(value_312)
                                                            _stmt_stack[-1].append(value_313)
                                                            value_314 = local_t2p_l1149_9821e3a5c3_302
                                                            value_315 = _Cell(value_314)
                                                            _stmt_stack[-1].append(value_315)
                                                            with _roots.heap.scope_context:
                                                                with _roots.heap.statement_context:
                                                                    with _roots.heap.scope_context:
                                                                        with _roots.heap.statement_context:
                                                                            value_316 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsObjectNew_20922____a57459e7b5(state)
                                                                            _stmt_stack[-1].append(value_316)
                                                                            local_t2p_l1151_df4acaaa09_316 = value_316
                                                                            _roots.scopes[-1].append(local_t2p_l1151_df4acaaa09_316)
                                                                        with _roots.heap.statement_context:
                                                                            value_318 = local_t2p_l1151_df4acaaa09_316
                                                                            value_319 = _Cell(value_318)
                                                                            _stmt_stack[-1].append(value_319)
                                                                            value_320 = _Cell("value")
                                                                            _stmt_stack[-1].append(value_320)
                                                                            value_321 = local_t2p_l1117_af23be2dfd_10.get()
                                                                            _stmt_stack[-1].append(value_321)
                                                                            value_322 = _Cell(value_321)
                                                                            _stmt_stack[-1].append(value_322)
                                                                            value_323 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_322)
                                                                            _stmt_stack[-1].append(value_323)
                                                                            value_324 = _Cell(value_323)
                                                                            _stmt_stack[-1].append(value_324)
                                                                            value_325 = local_t2p_l1141_7fa8b14fcb_258
                                                                            value_326 = _Cell(value_325)
                                                                            _stmt_stack[-1].append(value_326)
                                                                            value_327 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGetKey_355090____bdef24c7ca(state, value_324, value_326)
                                                                            _stmt_stack[-1].append(value_327)
                                                                            value_328 = _Cell(value_327)
                                                                            _stmt_stack[-1].append(value_328)
                                                                            value_329 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_319, value_320, value_328)
                                                                        with _roots.heap.statement_context:
                                                                            value_330 = local_t2p_l1151_df4acaaa09_316
                                                                            value_331 = _Cell(value_330)
                                                                            _stmt_stack[-1].append(value_331)
                                                                            value_332 = _Cell("issues")
                                                                            _stmt_stack[-1].append(value_332)
                                                                            with _roots.heap.scope_context:
                                                                                try:
                                                                                    value_333 = _Vector([], 0)
                                                                                    local_t2p_l1152_98e9b8f484_333 = _roots.bind(_Cell(value_333))
                                                                                finally:
                                                                                    if _stmt_heap.tables:
                                                                                        _stmt_heap.work += 1
                                                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                            _stmt_heap.collect()
                                                                                value_335 = _roots.keep(local_t2p_l1152_98e9b8f484_333)
                                                                                value_336 = value_335
                                                                            value_337 = _Cell(value_336)
                                                                            _stmt_stack[-1].append(value_337)
                                                                            value_338 = unit_73e301235121.fn_t2p_rt_core_ts_jsArrayNew_64458____3abe00c775(state, value_337)
                                                                            _stmt_stack[-1].append(value_338)
                                                                            value_339 = _Cell(value_338)
                                                                            _stmt_stack[-1].append(value_339)
                                                                            value_340 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_331, value_332, value_339)
                                                                        value_341 = local_t2p_l1151_df4acaaa09_316
                                                                        value_342 = value_341
                                                                    value_343 = _Cell(value_342)
                                                                    _stmt_stack[-1].append(value_343)
                                                                    with _roots.heap.scope_context:
                                                                        with _roots.heap.statement_context:
                                                                            value_344 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsObjectNew_20922____a57459e7b5(state)
                                                                            _stmt_stack[-1].append(value_344)
                                                                            local_t2p_l1153_6cd3bb7472_344 = value_344
                                                                            _roots.scopes[-1].append(local_t2p_l1153_6cd3bb7472_344)
                                                                        value_346 = local_t2p_l1153_6cd3bb7472_344
                                                                        value_347 = value_346
                                                                    value_348 = _Cell(value_347)
                                                                    _stmt_stack[-1].append(value_348)
                                                                    value_349 = _roots.keep(_Vector([value_343, value_348], 2))
                                                                    local_t2p_l1154_e0e91b4285_349 = _roots.bind(_Cell(value_349))
                                                                value_351 = _roots.keep(local_t2p_l1154_e0e91b4285_349)
                                                                value_352 = value_351
                                                            value_353 = _Cell(value_352)
                                                            _stmt_stack[-1].append(value_353)
                                                            value_354 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_311, value_313, value_315, value_353)
                                                            _stmt_stack[-1].append(value_354)
                                                            value_355 = value_354
                                                        value_356 = _Cell(value_355)
                                                        _stmt_stack[-1].append(value_356)
                                                        value_357 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_291, value_356)
                                                    with _roots.heap.statement_context:
                                                        value_358 = local_t2p_l1147_0f0441cc3f_288
                                                        value_359 = _Cell(value_358)
                                                        _stmt_stack[-1].append(value_359)
                                                        value_360 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_359)
                                                        _stmt_stack[-1].append(value_360)
                                                        value_361 = _Cell(value_360)
                                                        _stmt_stack[-1].append(value_361)
                                                        value_362 = _Cell("Promise")
                                                        _stmt_stack[-1].append(value_362)
                                                        value_363 = _Cell(True)
                                                        _stmt_stack[-1].append(value_363)
                                                        value_364 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_362, value_363)
                                                        _stmt_stack[-1].append(value_364)
                                                        value_365 = _Cell(value_364)
                                                        _stmt_stack[-1].append(value_365)
                                                        value_366 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsInstanceOf_100539____275a957317(state, value_361, value_365)
                                                        value_367 = value_366
                                                        value_368 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_367,))
                                                        _stmt_stack[-1].append(value_368)
                                                        value_369 = _Cell(value_368)
                                                        _stmt_stack[-1].append(value_369)
                                                        value_370 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_369)
                                                        if value_370:
                                                            with _roots.heap.statement_context:
                                                                with _roots.heap.scope_context:
                                                                    with _roots.heap.statement_context:
                                                                        value_371 = local_t2p_l1118_aebb9bd0d5_14.get()
                                                                        _stmt_stack[-1].append(value_371)
                                                                        value_372 = _Cell(value_371)
                                                                        _stmt_stack[-1].append(value_372)
                                                                        value_373 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_372)
                                                                        _stmt_stack[-1].append(value_373)
                                                                        local_t2p_l1155_4e1c5f6b6a_373 = value_373
                                                                        _roots.scopes[-1].append(local_t2p_l1155_4e1c5f6b6a_373)
                                                                    value_375 = local_t2p_l1155_4e1c5f6b6a_373
                                                                    value_376 = value_375.tag
                                                                    value_377 = value_376 == 0
                                                                    value_378 = value_377
                                                                    if not value_377:
                                                                        value_379 = local_t2p_l1155_4e1c5f6b6a_373
                                                                        value_380 = value_379.tag
                                                                        value_381 = value_380 == 1
                                                                        value_378 = value_381
                                                                    if value_378:
                                                                        with _roots.heap.scope_context:
                                                                            with _roots.heap.scope_context:
                                                                                with _roots.heap.statement_context:
                                                                                    with _roots.heap.scope_context:
                                                                                        try:
                                                                                            value_383 = _Vector([], 0)
                                                                                            local_t2p_l1156_b2736ff5fa_383 = _roots.bind(_Cell(value_383))
                                                                                        finally:
                                                                                            if _stmt_heap.tables:
                                                                                                _stmt_heap.work += 1
                                                                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                                    _stmt_heap.collect()
                                                                                        value_385 = _roots.keep(local_t2p_l1156_b2736ff5fa_383)
                                                                                        value_386 = value_385
                                                                                    value_387 = _Cell(value_386)
                                                                                    _stmt_stack[-1].append(value_387)
                                                                                    value_388 = unit_73e301235121.fn_t2p_rt_core_ts_jsArrayNew_64458____3abe00c775(state, value_387)
                                                                                    _stmt_stack[-1].append(value_388)
                                                                                    local_t2p_l1157_6c11c070c5_388 = value_388
                                                                                    _roots.scopes[-1].append(local_t2p_l1157_6c11c070c5_388)
                                                                                with _roots.heap.statement_context:
                                                                                    value_390 = local_t2p_l1118_aebb9bd0d5_14.get()
                                                                                    _stmt_stack[-1].append(value_390)
                                                                                    value_391 = _Cell(value_390)
                                                                                    _stmt_stack[-1].append(value_391)
                                                                                    value_392 = local_t2p_l1157_6c11c070c5_388
                                                                                    value_393 = _Cell(value_392)
                                                                                    _stmt_stack[-1].append(value_393)
                                                                                    value_394 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_391, value_393)
                                                                                value_395 = local_t2p_l1157_6c11c070c5_388
                                                                                value_396 = value_395
                                                                            value_397 = _roots.keep(value_396)
                                                                        value_382 = value_397
                                                                    else:
                                                                        value_398 = local_t2p_l1155_4e1c5f6b6a_373
                                                                        value_382 = value_398
                                                                    value_399 = _roots.keep(value_382)
                                                            with _roots.heap.statement_context:
                                                                with _roots.heap.scope_context:
                                                                    with _roots.heap.statement_context:
                                                                        value_400 = local_t2p_l1118_aebb9bd0d5_14.get()
                                                                        _stmt_stack[-1].append(value_400)
                                                                        value_401 = _Cell(value_400)
                                                                        _stmt_stack[-1].append(value_401)
                                                                        value_402 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_401)
                                                                        _stmt_stack[-1].append(value_402)
                                                                        local_t2p_l1158_8d21511e14_402 = value_402
                                                                        _roots.scopes[-1].append(local_t2p_l1158_8d21511e14_402)
                                                                    with _roots.heap.statement_context:
                                                                        value_404 = local_t2p_l1158_8d21511e14_402
                                                                        value_405 = _Cell(value_404)
                                                                        _stmt_stack[-1].append(value_405)
                                                                        value_406 = "push"
                                                                        value_407 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_406,))
                                                                        _stmt_stack[-1].append(value_407)
                                                                        value_408 = _Cell(value_407)
                                                                        _stmt_stack[-1].append(value_408)
                                                                        value_409 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_405, value_408)
                                                                        _stmt_stack[-1].append(value_409)
                                                                        local_t2p_l1159_12f04476ea_409 = value_409
                                                                        _roots.scopes[-1].append(local_t2p_l1159_12f04476ea_409)
                                                                    with _roots.heap.statement_context:
                                                                        value_411 = local_t2p_l1158_8d21511e14_402
                                                                        value_412 = _Cell(value_411)
                                                                        _stmt_stack[-1].append(value_412)
                                                                        value_413 = local_t2p_l1159_12f04476ea_409
                                                                        value_414 = _Cell(value_413)
                                                                        _stmt_stack[-1].append(value_414)
                                                                        value_415 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_412, value_414)
                                                                        _stmt_stack[-1].append(value_415)
                                                                        local_t2p_l1160_6c8c034605_415 = value_415
                                                                        _roots.scopes[-1].append(local_t2p_l1160_6c8c034605_415)
                                                                    value_417 = local_t2p_l1160_6c8c034605_415
                                                                    value_418 = _Cell(value_417)
                                                                    _stmt_stack[-1].append(value_418)
                                                                    value_419 = local_t2p_l1158_8d21511e14_402
                                                                    value_420 = _Cell(value_419)
                                                                    _stmt_stack[-1].append(value_420)
                                                                    value_421 = local_t2p_l1159_12f04476ea_409
                                                                    value_422 = _Cell(value_421)
                                                                    _stmt_stack[-1].append(value_422)
                                                                    with _roots.heap.scope_context:
                                                                        with _roots.heap.statement_context:
                                                                            with _roots.heap.scope_context:
                                                                                with _roots.heap.statement_context:
                                                                                    value_423 = local_t2p_l1147_0f0441cc3f_288
                                                                                    value_424 = _Cell(value_423)
                                                                                    _stmt_stack[-1].append(value_424)
                                                                                    value_425 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_424)
                                                                                    _stmt_stack[-1].append(value_425)
                                                                                    local_t2p_l1161_eed74e8b28_425 = value_425
                                                                                    _roots.scopes[-1].append(local_t2p_l1161_eed74e8b28_425)
                                                                                with _roots.heap.statement_context:
                                                                                    value_427 = local_t2p_l1161_eed74e8b28_425
                                                                                    value_428 = _Cell(value_427)
                                                                                    _stmt_stack[-1].append(value_428)
                                                                                    value_429 = "then"
                                                                                    value_430 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_429,))
                                                                                    _stmt_stack[-1].append(value_430)
                                                                                    value_431 = _Cell(value_430)
                                                                                    _stmt_stack[-1].append(value_431)
                                                                                    value_432 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_428, value_431)
                                                                                    _stmt_stack[-1].append(value_432)
                                                                                    local_t2p_l1162_e6a8369cc0_432 = value_432
                                                                                    _roots.scopes[-1].append(local_t2p_l1162_e6a8369cc0_432)
                                                                                with _roots.heap.statement_context:
                                                                                    value_434 = local_t2p_l1161_eed74e8b28_425
                                                                                    value_435 = _Cell(value_434)
                                                                                    _stmt_stack[-1].append(value_435)
                                                                                    value_436 = local_t2p_l1162_e6a8369cc0_432
                                                                                    value_437 = _Cell(value_436)
                                                                                    _stmt_stack[-1].append(value_437)
                                                                                    value_438 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_435, value_437)
                                                                                    _stmt_stack[-1].append(value_438)
                                                                                    local_t2p_l1163_0385e4fdb4_438 = value_438
                                                                                    _roots.scopes[-1].append(local_t2p_l1163_0385e4fdb4_438)
                                                                                value_440 = local_t2p_l1163_0385e4fdb4_438
                                                                                value_441 = _Cell(value_440)
                                                                                _stmt_stack[-1].append(value_441)
                                                                                value_442 = local_t2p_l1161_eed74e8b28_425
                                                                                value_443 = _Cell(value_442)
                                                                                _stmt_stack[-1].append(value_443)
                                                                                value_444 = local_t2p_l1162_e6a8369cc0_432
                                                                                value_445 = _Cell(value_444)
                                                                                _stmt_stack[-1].append(value_445)
                                                                                with _roots.heap.scope_context:
                                                                                    with _roots.heap.statement_context:
                                                                                        value_446 = _Cell("")
                                                                                        _stmt_stack[-1].append(value_446)
                                                                                        value_447 = _Cell(1.0)
                                                                                        _stmt_stack[-1].append(value_447)
                                                                                        value_448 = _Cell("(result) => handleCheckPropertyResult(result, payload, key)")
                                                                                        _stmt_stack[-1].append(value_448)
                                                                                        value_449 = _Cell(False)
                                                                                        _stmt_stack[-1].append(value_449)
                                                                                        value_450 = _Cell(True)
                                                                                        _stmt_stack[-1].append(value_450)
                                                                                        value_451 = local_t2p_l1116_2736728410_6.get()
                                                                                        _stmt_stack[-1].append(value_451)
                                                                                        value_452 = _Cell(value_451)
                                                                                        _stmt_stack[-1].append(value_452)
                                                                                        value_453 = local_t2p_l1141_7fa8b14fcb_258
                                                                                        value_454 = _Cell(value_453)
                                                                                        _stmt_stack[-1].append(value_454)
                                                                                        def value_455(capture0, capture1):
                                                                                            def invoke(argument2, argument3, argument4, argument5):
                                                                                                return unit_a3ec58c45c64.fn____npm_cache_packages_e149b34141797f1bdf_20bc08f370(state, capture0, capture1, _Cell(argument2), _Cell(argument3), _Cell(argument4), _Cell(argument5))
                                                                                            def clone():
                                                                                                value_456 = capture0.get()
                                                                                                value_457 = _storage._copy_e18b50ad06c684(value_456, True)
                                                                                                value_458 = _Cell(value_457)
                                                                                                value_459 = capture1.get()
                                                                                                value_460 = _storage._copy_e18b50ad06c684(value_459, True)
                                                                                                value_461 = _Cell(value_460)
                                                                                                return value_455(value_458, value_461)
                                                                                            return _Function(unit_a3ec58c45c64.fn____npm_cache_packages_e149b34141797f1bdf_20bc08f370, invoke, clone, state._function_code(unit_a3ec58c45c64.fn____npm_cache_packages_e149b34141797f1bdf_20bc08f370), (state, capture0, capture1,))
                                                                                        value_462 = _roots.keep(value_455(value_452, value_454))
                                                                                        value_463 = _Cell(value_462)
                                                                                        _stmt_stack[-1].append(value_463)
                                                                                        value_464 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSourceCallable_69742____9385e20999(state, value_446, value_447, value_448, value_449, value_450, value_463)
                                                                                        _stmt_stack[-1].append(value_464)
                                                                                        value_465 = _Cell(value_464)
                                                                                        _stmt_stack[-1].append(value_465)
                                                                                        value_466 = _roots.keep(_Vector([value_465], 1))
                                                                                        local_t2p_l1164_4b9bf41520_466 = _roots.bind(_Cell(value_466))
                                                                                    value_468 = _roots.keep(local_t2p_l1164_4b9bf41520_466)
                                                                                    value_469 = value_468
                                                                                value_470 = _Cell(value_469)
                                                                                _stmt_stack[-1].append(value_470)
                                                                                value_471 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_441, value_443, value_445, value_470)
                                                                                _stmt_stack[-1].append(value_471)
                                                                                value_472 = value_471
                                                                            value_473 = _Cell(value_472)
                                                                            _stmt_stack[-1].append(value_473)
                                                                            value_474 = _roots.keep(_Vector([value_473], 1))
                                                                            local_t2p_l1165_8bd52573a1_474 = _roots.bind(_Cell(value_474))
                                                                        value_476 = _roots.keep(local_t2p_l1165_8bd52573a1_474)
                                                                        value_477 = value_476
                                                                    value_478 = _Cell(value_477)
                                                                    _stmt_stack[-1].append(value_478)
                                                                    value_479 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_418, value_420, value_422, value_478)
                                                                    _stmt_stack[-1].append(value_479)
                                                                    value_480 = value_479
                                                        else:
                                                            with _roots.heap.statement_context:
                                                                value_481 = _Cell("___npm_cache_packages_e149b34141797f1bdf7181e56e30667a353ec3e85b0e7585c78692f24071ee73c11dc3b64aa3dba401bcb276dd83e5ec7b8a5179f47df2182316020c088fd484_package_v4_core_checks_js:16546")
                                                                _stmt_stack[-1].append(value_481)
                                                                value_482 = _Cell("handleCheckPropertyResult")
                                                                _stmt_stack[-1].append(value_482)
                                                                value_483 = _Cell(3.0)
                                                                _stmt_stack[-1].append(value_483)
                                                                value_484 = _Cell("function handleCheckPropertyResult(result, payload, property) {\n    if (result.issues.length) {\n        payload.issues.push(...util.prefixIssues(property, result.issues));\n    }\n}")
                                                                _stmt_stack[-1].append(value_484)
                                                                value_485 = _Cell(True)
                                                                _stmt_stack[-1].append(value_485)
                                                                value_486 = _Cell(True)
                                                                _stmt_stack[-1].append(value_486)
                                                                def value_487():
                                                                    def invoke(argument0, argument1, argument2, argument3):
                                                                        return unit_19a025ef17d0.fn____npm_cache_packages_e149b34141797f1bdf_b2ed4a8946(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                                                                    def clone():
                                                                        return value_487()
                                                                    return _Function(unit_19a025ef17d0.fn____npm_cache_packages_e149b34141797f1bdf_b2ed4a8946, invoke, clone, state._function_code(unit_19a025ef17d0.fn____npm_cache_packages_e149b34141797f1bdf_b2ed4a8946), (state, ))
                                                                value_488 = _roots.keep(value_487())
                                                                value_489 = _Cell(value_488)
                                                                _stmt_stack[-1].append(value_489)
                                                                value_490 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_a11e3bfdc4(state, value_481, value_482, value_483, value_484, value_485, value_486, value_489)
                                                                _stmt_stack[-1].append(value_490)
                                                                value_491 = _Cell(value_490)
                                                                _stmt_stack[-1].append(value_491)
                                                                value_492 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                                                _stmt_stack[-1].append(value_492)
                                                                value_493 = _Cell(value_492)
                                                                _stmt_stack[-1].append(value_493)
                                                                with _roots.heap.scope_context:
                                                                    with _roots.heap.statement_context:
                                                                        value_494 = local_t2p_l1147_0f0441cc3f_288
                                                                        value_495 = _Cell(value_494)
                                                                        _stmt_stack[-1].append(value_495)
                                                                        value_496 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_495)
                                                                        _stmt_stack[-1].append(value_496)
                                                                        value_497 = _Cell(value_496)
                                                                        _stmt_stack[-1].append(value_497)
                                                                        value_498 = local_t2p_l1116_2736728410_6.get()
                                                                        _stmt_stack[-1].append(value_498)
                                                                        value_499 = _Cell(value_498)
                                                                        _stmt_stack[-1].append(value_499)
                                                                        value_500 = local_t2p_l1141_7fa8b14fcb_258
                                                                        value_501 = _Cell(value_500)
                                                                        _stmt_stack[-1].append(value_501)
                                                                        value_502 = _roots.keep(_Vector([value_497, value_499, value_501], 3))
                                                                        local_t2p_l1166_b1b476dc6f_502 = _roots.bind(_Cell(value_502))
                                                                    value_504 = _roots.keep(local_t2p_l1166_b1b476dc6f_502)
                                                                    value_505 = value_504
                                                                value_506 = _Cell(value_505)
                                                                _stmt_stack[-1].append(value_506)
                                                                value_507 = _Cell("handleCheckPropertyResult")
                                                                _stmt_stack[-1].append(value_507)
                                                                value_508 = _Cell(True)
                                                                _stmt_stack[-1].append(value_508)
                                                                value_509 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_491, value_493, value_506, value_507, value_508)
                                                                _stmt_stack[-1].append(value_509)
                                            value_229()
                                        except _Continue:
                                            pass
                                        except _Break:
                                            break
                                        try:
                                            def value_510():
                                                nonlocal local_t2p_l1135_2adecf0759_222
                                                _stmt_stack.append([])
                                                try:
                                                    value_511 = local_t2p_l1134_0760a10d62_217.get()
                                                    _stmt_stack[-1].append(value_511)
                                                    value_512 = _Cell(value_511)
                                                    _stmt_stack[-1].append(value_512)
                                                    value_513 = local_t2p_l1135_2adecf0759_222
                                                    value_514 = value_513 + 1.0
                                                    value_515 = _Cell(value_514)
                                                    _stmt_stack[-1].append(value_515)
                                                    value_516 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsForOfNext_285968____797d5c4ddc(state, value_512, value_515)
                                                    local_t2p_l1135_2adecf0759_222 = value_516
                                                except (_Return, _Thrown) as _stmt_error:
                                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                        _stmt_stack[-2].append(_stmt_error.value)
                                                    raise
                                                finally:
                                                    _stmt_stack.pop()
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                            value_510()
                                        except _Continue:
                                            continue
                                        except _Break:
                                            break
                            except _Thrown as value_225:
                                if value_225.type_key == "_exception_e18b50ad06c684":
                                    with _roots.heap.scope_context:
                                        local_t2p_l1167_fd2efa5cf4_516 = _roots.bind(_Cell(value_225.value))
                                        with _roots.heap.statement_context:
                                            value_518 = None
                                            try:
                                                try:
                                                    def value_520():
                                                        nonlocal local_t2p_l1135_2adecf0759_222
                                                        with _roots.heap.statement_context:
                                                            value_521 = local_t2p_l1134_0760a10d62_217.get()
                                                            _stmt_stack[-1].append(value_521)
                                                            value_522 = _Cell(value_521)
                                                            _stmt_stack[-1].append(value_522)
                                                            value_523 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsForOfClose_285116____88fcd48c70(state, value_522)
                                                    value_520()
                                                except _Thrown as value_519:
                                                    if value_519.type_key == "_exception_e18b50ad06c684":
                                                        with _roots.heap.scope_context:
                                                            local_t2p_l1168_3f78e27409_523 = _roots.bind(_Cell(value_519.value))
                                                    else:
                                                        raise
                                            except BaseException as value_519:
                                                value_518 = value_519
                                            if not isinstance(value_518, (_Exit, _Abort)):
                                                try:
                                                    with _Unwinding(state, value_518):
                                                        pass
                                                except BaseException as value_519:
                                                    value_518 = value_519
                                            if value_518 is not None:
                                                raise value_518
                                        _stmt_stack.append([])
                                        try:
                                            value_525 = local_t2p_l1167_fd2efa5cf4_516.get()
                                            _stmt_stack[-1].append(value_525)
                                            raise _Thrown("_exception_e18b50ad06c684", value_525, True)
                                        except (_Return, _Thrown) as _stmt_error:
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
                        except BaseException as value_225:
                            value_224 = value_225
                        if not isinstance(value_224, (_Exit, _Abort)):
                            try:
                                with _Unwinding(state, value_224):
                                    _stmt_stack.append([])
                                    try:
                                        value_526 = local_t2p_l1134_0760a10d62_217.get()
                                        _stmt_stack[-1].append(value_526)
                                        value_527 = _Cell(value_526)
                                        _stmt_stack[-1].append(value_527)
                                        value_528 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsForOfClose_285116____88fcd48c70(state, value_527)
                                    except (_Return, _Thrown) as _stmt_error:
                                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                            _stmt_stack[-2].append(_stmt_error.value)
                                        raise
                                    finally:
                                        _stmt_stack.pop()
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                            except BaseException as value_225:
                                value_224 = value_225
                        if value_224 is not None:
                            raise value_224
            _stmt_stack.append([])
            try:
                value_529 = local_t2p_l1118_aebb9bd0d5_14.get()
                _stmt_stack[-1].append(value_529)
                value_530 = _Cell(value_529)
                _stmt_stack[-1].append(value_530)
                value_531 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_530)
                _stmt_stack[-1].append(value_531)
                value_532 = _Cell(value_531)
                _stmt_stack[-1].append(value_532)
                value_533 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_532)
                if value_533:
                    _stmt_stack.append([])
                    try:
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                with _roots.heap.scope_context:
                                    with _roots.heap.statement_context:
                                        value_534 = _Cell("Promise")
                                        _stmt_stack[-1].append(value_534)
                                        value_535 = _Cell(True)
                                        _stmt_stack[-1].append(value_535)
                                        value_536 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_534, value_535)
                                        _stmt_stack[-1].append(value_536)
                                        local_t2p_l1169_09211bbcc4_536 = value_536
                                        _roots.scopes[-1].append(local_t2p_l1169_09211bbcc4_536)
                                    with _roots.heap.statement_context:
                                        value_538 = local_t2p_l1169_09211bbcc4_536
                                        value_539 = _Cell(value_538)
                                        _stmt_stack[-1].append(value_539)
                                        value_540 = "all"
                                        value_541 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_540,))
                                        _stmt_stack[-1].append(value_541)
                                        value_542 = _Cell(value_541)
                                        _stmt_stack[-1].append(value_542)
                                        value_543 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_539, value_542)
                                        _stmt_stack[-1].append(value_543)
                                        local_t2p_l1170_35fe6f9258_543 = value_543
                                        _roots.scopes[-1].append(local_t2p_l1170_35fe6f9258_543)
                                    with _roots.heap.statement_context:
                                        value_545 = local_t2p_l1169_09211bbcc4_536
                                        value_546 = _Cell(value_545)
                                        _stmt_stack[-1].append(value_546)
                                        value_547 = local_t2p_l1170_35fe6f9258_543
                                        value_548 = _Cell(value_547)
                                        _stmt_stack[-1].append(value_548)
                                        value_549 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_546, value_548)
                                        _stmt_stack[-1].append(value_549)
                                        local_t2p_l1171_ea6239606a_549 = value_549
                                        _roots.scopes[-1].append(local_t2p_l1171_ea6239606a_549)
                                    value_551 = local_t2p_l1171_ea6239606a_549
                                    value_552 = _Cell(value_551)
                                    _stmt_stack[-1].append(value_552)
                                    value_553 = local_t2p_l1169_09211bbcc4_536
                                    value_554 = _Cell(value_553)
                                    _stmt_stack[-1].append(value_554)
                                    value_555 = local_t2p_l1170_35fe6f9258_543
                                    value_556 = _Cell(value_555)
                                    _stmt_stack[-1].append(value_556)
                                    with _roots.heap.scope_context:
                                        with _roots.heap.statement_context:
                                            value_557 = local_t2p_l1118_aebb9bd0d5_14.get()
                                            _stmt_stack[-1].append(value_557)
                                            value_558 = _Cell(value_557)
                                            _stmt_stack[-1].append(value_558)
                                            value_559 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_558)
                                            _stmt_stack[-1].append(value_559)
                                            value_560 = _Cell(value_559)
                                            _stmt_stack[-1].append(value_560)
                                            value_561 = _roots.keep(_Vector([value_560], 1))
                                            local_t2p_l1172_1d2f792765_561 = _roots.bind(_Cell(value_561))
                                        value_563 = _roots.keep(local_t2p_l1172_1d2f792765_561)
                                        value_564 = value_563
                                    value_565 = _Cell(value_564)
                                    _stmt_stack[-1].append(value_565)
                                    value_566 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_552, value_554, value_556, value_565)
                                    _stmt_stack[-1].append(value_566)
                                    value_567 = value_566
                                local_t2p_l1173_1088a66643_567 = value_567
                                _roots.scopes[-1].append(local_t2p_l1173_1088a66643_567)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_569 = local_t2p_l1173_1088a66643_567
                                value_570 = _Cell(value_569)
                                _stmt_stack[-1].append(value_570)
                                value_571 = "then"
                                value_572 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_571,))
                                _stmt_stack[-1].append(value_572)
                                value_573 = _Cell(value_572)
                                _stmt_stack[-1].append(value_573)
                                value_574 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_570, value_573)
                                _stmt_stack[-1].append(value_574)
                                local_t2p_l1174_300cd6e339_574 = value_574
                                _roots.scopes[-1].append(local_t2p_l1174_300cd6e339_574)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_576 = local_t2p_l1173_1088a66643_567
                                value_577 = _Cell(value_576)
                                _stmt_stack[-1].append(value_577)
                                value_578 = local_t2p_l1174_300cd6e339_574
                                value_579 = _Cell(value_578)
                                _stmt_stack[-1].append(value_579)
                                value_580 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_577, value_579)
                                _stmt_stack[-1].append(value_580)
                                local_t2p_l1175_28e549dce9_580 = value_580
                                _roots.scopes[-1].append(local_t2p_l1175_28e549dce9_580)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_582 = local_t2p_l1175_28e549dce9_580
                            value_583 = _Cell(value_582)
                            _stmt_stack[-1].append(value_583)
                            value_584 = local_t2p_l1173_1088a66643_567
                            value_585 = _Cell(value_584)
                            _stmt_stack[-1].append(value_585)
                            value_586 = local_t2p_l1174_300cd6e339_574
                            value_587 = _Cell(value_586)
                            _stmt_stack[-1].append(value_587)
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    value_588 = _Cell("")
                                    _stmt_stack[-1].append(value_588)
                                    value_589 = _Cell(0.0)
                                    _stmt_stack[-1].append(value_589)
                                    value_590 = _Cell("() => undefined")
                                    _stmt_stack[-1].append(value_590)
                                    value_591 = _Cell(False)
                                    _stmt_stack[-1].append(value_591)
                                    value_592 = _Cell(True)
                                    _stmt_stack[-1].append(value_592)
                                    def value_593():
                                        def invoke(argument0, argument1, argument2, argument3):
                                            return unit_ac97b36f10d7.fn____npm_cache_packages_e149b34141797f1bdf_e65604abb0(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                                        def clone():
                                            return value_593()
                                        return _Function(unit_ac97b36f10d7.fn____npm_cache_packages_e149b34141797f1bdf_e65604abb0, invoke, clone, state._function_code(unit_ac97b36f10d7.fn____npm_cache_packages_e149b34141797f1bdf_e65604abb0), (state, ))
                                    value_594 = _roots.keep(value_593())
                                    value_595 = _Cell(value_594)
                                    _stmt_stack[-1].append(value_595)
                                    value_596 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSourceCallable_69742____9385e20999(state, value_588, value_589, value_590, value_591, value_592, value_595)
                                    _stmt_stack[-1].append(value_596)
                                    value_597 = _Cell(value_596)
                                    _stmt_stack[-1].append(value_597)
                                    value_598 = _roots.keep(_Vector([value_597], 1))
                                    local_t2p_l1176_0132ea759c_598 = _roots.bind(_Cell(value_598))
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_600 = _roots.keep(local_t2p_l1176_0132ea759c_598)
                                value_601 = value_600
                            value_602 = _Cell(value_601)
                            _stmt_stack[-1].append(value_602)
                            value_603 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_583, value_585, value_587, value_602)
                            _stmt_stack[-1].append(value_603)
                            value_604 = value_603
                        raise _Return(value_604)
                    except (_Return, _Thrown) as _stmt_error:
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
                value_605 = _Cell("undefined")
                _stmt_stack[-1].append(value_605)
                value_606 = _Cell(True)
                _stmt_stack[-1].append(value_606)
                value_607 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_605, value_606)
                _stmt_stack[-1].append(value_607)
                raise _Return(value_607)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_608 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_608)
                raise _Return(value_608)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_4147dc75d5 = False
def fn____npm_cache_packages_e149b34141797f1bdf_4147dc75d5(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_4147dc75d5"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_4147dc75d5, unit_cf0af30de88f
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_4147dc75d5:
        from pcc_npm_zod.units.v4.core import checks_200a5b4b9e as unit_cf0af30de88f
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_4147dc75d5 = True
    with state._heap.lock:
        _leaf_result = None
        try:
            value_1 = state.global____npm_cache_packages_e149b34141797f1bdf_266bb858a8.get()
            _leaf_result = value_1
            return _leaf_result
        finally:
            state._heap.poll((state, _leaf_result))

_linked_fn____npm_cache_packages_e149b34141797f1bdf_32d4b4f676 = False
def fn____npm_cache_packages_e149b34141797f1bdf_32d4b4f676(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_32d4b4f676"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_32d4b4f676, unit_cf0af30de88f
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_32d4b4f676:
        from pcc_npm_zod.units.v4.core import checks_200a5b4b9e as unit_cf0af30de88f
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_32d4b4f676 = True
    with state._heap.lock:
        _leaf_result = None
        try:
            value_1 = state.global____npm_cache_packages_e149b34141797f1bdf_1c72db3c2f.get()
            _leaf_result = value_1
            return _leaf_result
        finally:
            state._heap.poll((state, _leaf_result))
