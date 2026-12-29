# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from harness._translated._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from harness._translated import _values as _storage
_linked_fn_vendor_loader_src_config_entry_ts_t2p_ca_70a890e9d7 = False
def fn_vendor_loader_src_config_entry_ts_t2p_ca_70a890e9d7(state, local_t2p_l125_dfc203f750_0, local_t2p_l126_a538c967b7_1, local_t2p_l127_ca7e0756c7_2):
    "Generated function: fn_vendor_loader_src_config_entry_ts_t2p_ca_70a890e9d7"
    global _linked_fn_vendor_loader_src_config_entry_ts_t2p_ca_70a890e9d7, unit_73fb79184e9a
    if not _linked_fn_vendor_loader_src_config_entry_ts_t2p_ca_70a890e9d7:
        from harness._translated.units.vendor.loader.src.config.entry_b2658ad0dc.functions import part_9 as unit_73fb79184e9a
        _linked_fn_vendor_loader_src_config_entry_ts_t2p_ca_70a890e9d7 = True
    with state._heap.frame(state, (local_t2p_l125_dfc203f750_0, local_t2p_l126_a538c967b7_1, local_t2p_l127_ca7e0756c7_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_4 = local_t2p_l125_dfc203f750_0.get()
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = local_t2p_l126_a538c967b7_1.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = unit_73fb79184e9a.fn_vendor_loader_src_config_entry_ts_t2p_me_d78dd7a9cf(state, value_5, value_7)
                _stmt_stack[-1].append(value_8)
                _roots.operands[0].append(value_8)
                return value_8
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_vendor_loader_src_config_entry_ts_t2p_me_e1424a08f9 = False
def fn_vendor_loader_src_config_entry_ts_t2p_me_e1424a08f9(state, local_t2p_l135_096085a258_0, local_t2p_l136_ae846fa7aa_1):
    "Generated function: fn_vendor_loader_src_config_entry_ts_t2p_me_e1424a08f9"
    global _linked_fn_vendor_loader_src_config_entry_ts_t2p_me_e1424a08f9, unit_978244ecfe9e, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac73ed8aef22, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f3e69b8f1871, unit_fa6768f26563
    if not _linked_fn_vendor_loader_src_config_entry_ts_t2p_me_e1424a08f9:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_vendor_loader_src_config_entry_ts_t2p_me_e1424a08f9 = True
    with state._heap.frame(state, (local_t2p_l135_096085a258_0, local_t2p_l136_ae846fa7aa_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = _Cell("entry")
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell(True)
                _stmt_stack[-1].append(value_4)
                value_5 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_3, value_4)
                _stmt_stack[-1].append(value_5)
                local_t2p_l137_81d478ef98_5 = value_5
                _roots.scopes[-1].append(local_t2p_l137_81d478ef98_5)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_7 = local_t2p_l136_ae846fa7aa_1.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell("options")
                _stmt_stack[-1].append(value_9)
                value_10 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_8, value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell("group")
                _stmt_stack[-1].append(value_12)
                value_13 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_11, value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_14)
                if value_15:
                    try:
                        value_16 = False
                        value_17 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_16,))
                        _roots.operands[0].append(value_17)
                        return value_17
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
                value_18 = local_t2p_l137_81d478ef98_5
                value_19 = _Cell(value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = local_t2p_l136_ae846fa7aa_1.get()
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell(value_20)
                _stmt_stack[-1].append(value_21)
                value_22 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_19, value_21)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                try:
                    local_t2p_l138_ca7e7b6362_22 = True
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                _stmt_stack.append([])
                try:
                    while True:
                        _stmt_stack.append([])
                        try:
                            value_24 = local_t2p_l138_ca7e7b6362_22
                            value_25 = value_24
                            if not value_24:
                                value_26 = local_t2p_l137_81d478ef98_5
                                value_27 = _Cell(value_26)
                                _stmt_stack[-1].append(value_27)
                                value_28 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_27)
                                _stmt_stack[-1].append(value_28)
                                value_29 = _Cell(value_28)
                                _stmt_stack[-1].append(value_29)
                                value_30 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_29)
                                value_25 = value_30
                            value_31 = value_25
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        if not value_31:
                            break
                        try:
                            try:
                                local_t2p_l138_ca7e7b6362_22 = False
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                with _roots.heap.scope_context:
                                    try:
                                        value_32 = local_t2p_l136_ae846fa7aa_1.get()
                                        local_t2p_l139_5521bc3a57_32 = value_32
                                        _roots.scopes[-1].append(local_t2p_l139_5521bc3a57_32)
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    with _roots.heap.statement_context:
                                        value_34 = local_t2p_l139_5521bc3a57_32
                                        value_35 = _Cell(value_34)
                                        _stmt_stack[-1].append(value_35)
                                        value_36 = "_resolveDisabled"
                                        value_37 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_36,))
                                        _stmt_stack[-1].append(value_37)
                                        value_38 = _Cell(value_37)
                                        _stmt_stack[-1].append(value_38)
                                        value_39 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_35, value_38)
                                        _stmt_stack[-1].append(value_39)
                                        local_t2p_l140_e536a2cffc_39 = value_39
                                        _roots.scopes[-1].append(local_t2p_l140_e536a2cffc_39)
                                    with _roots.heap.statement_context:
                                        value_41 = local_t2p_l139_5521bc3a57_32
                                        value_42 = _Cell(value_41)
                                        _stmt_stack[-1].append(value_42)
                                        value_43 = local_t2p_l140_e536a2cffc_39
                                        value_44 = _Cell(value_43)
                                        _stmt_stack[-1].append(value_44)
                                        value_45 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_42, value_44)
                                        _stmt_stack[-1].append(value_45)
                                        local_t2p_l141_870182163f_45 = value_45
                                        _roots.scopes[-1].append(local_t2p_l141_870182163f_45)
                                    value_47 = local_t2p_l141_870182163f_45
                                    value_48 = _Cell(value_47)
                                    _stmt_stack[-1].append(value_48)
                                    value_49 = local_t2p_l139_5521bc3a57_32
                                    value_50 = _Cell(value_49)
                                    _stmt_stack[-1].append(value_50)
                                    value_51 = local_t2p_l140_e536a2cffc_39
                                    value_52 = _Cell(value_51)
                                    _stmt_stack[-1].append(value_52)
                                    with _roots.heap.scope_context:
                                        with _roots.heap.statement_context:
                                            value_53 = local_t2p_l137_81d478ef98_5
                                            value_54 = _Cell(value_53)
                                            _stmt_stack[-1].append(value_54)
                                            value_55 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_54)
                                            _stmt_stack[-1].append(value_55)
                                            value_56 = _Cell(value_55)
                                            _stmt_stack[-1].append(value_56)
                                            value_57 = _Cell("options")
                                            _stmt_stack[-1].append(value_57)
                                            value_58 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_56, value_57)
                                            _stmt_stack[-1].append(value_58)
                                            value_59 = _Cell(value_58)
                                            _stmt_stack[-1].append(value_59)
                                            value_60 = _roots.keep(_Vector([value_59], 1))
                                            local_t2p_l142_7614050236_60 = _roots.bind(_Cell(value_60))
                                        value_62 = _roots.keep(local_t2p_l142_7614050236_60)
                                        value_63 = value_62
                                    value_64 = _Cell(value_63)
                                    _stmt_stack[-1].append(value_64)
                                    value_65 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_48, value_50, value_52, value_64)
                                    _stmt_stack[-1].append(value_65)
                                    value_66 = value_65
                                value_67 = _Cell(value_66)
                                _stmt_stack[-1].append(value_67)
                                value_68 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_67)
                                if value_68:
                                    try:
                                        value_69 = True
                                        value_70 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_69,))
                                        _roots.operands[0].append(value_70)
                                        return value_70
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
                                        with _roots.heap.statement_context:
                                            value_71 = local_t2p_l137_81d478ef98_5
                                            value_72 = _Cell(value_71)
                                            _stmt_stack[-1].append(value_72)
                                            value_73 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_72)
                                            _stmt_stack[-1].append(value_73)
                                            value_74 = _Cell(value_73)
                                            _stmt_stack[-1].append(value_74)
                                            value_75 = _Cell("parent")
                                            _stmt_stack[-1].append(value_75)
                                            value_76 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_74, value_75)
                                            _stmt_stack[-1].append(value_76)
                                            value_77 = _Cell(value_76)
                                            _stmt_stack[-1].append(value_77)
                                            value_78 = _Cell("ctx")
                                            _stmt_stack[-1].append(value_78)
                                            value_79 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_77, value_78)
                                            _stmt_stack[-1].append(value_79)
                                            value_80 = _Cell(value_79)
                                            _stmt_stack[-1].append(value_80)
                                            value_81 = _Cell("fiber")
                                            _stmt_stack[-1].append(value_81)
                                            value_82 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_80, value_81)
                                            _stmt_stack[-1].append(value_82)
                                            value_83 = _Cell(value_82)
                                            _stmt_stack[-1].append(value_83)
                                            value_84 = _Cell("entry")
                                            _stmt_stack[-1].append(value_84)
                                            value_85 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_83, value_84)
                                            _stmt_stack[-1].append(value_85)
                                            local_t2p_l143_6d81c35155_85 = value_85
                                            _roots.scopes[-1].append(local_t2p_l143_6d81c35155_85)
                                        with _roots.heap.statement_context:
                                            value_87 = local_t2p_l137_81d478ef98_5
                                            value_88 = _Cell(value_87)
                                            _stmt_stack[-1].append(value_88)
                                            value_89 = local_t2p_l143_6d81c35155_85
                                            value_90 = _Cell(value_89)
                                            _stmt_stack[-1].append(value_90)
                                            value_91 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_88, value_90)
                                        value_92 = local_t2p_l143_6d81c35155_85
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
            except (_Return, _Thrown) as _stmt_error:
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
                value_95 = False
                value_96 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_95,))
                _roots.operands[0].append(value_96)
                return value_96
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                value_97 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _roots.operands[0].append(value_97)
                return value_97
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_vendor_loader_src_config_entry_ts_t2p_as_97858d6e8a = False
def fn_vendor_loader_src_config_entry_ts_t2p_as_97858d6e8a(state, local_t2p_l235_26c22d455c_0, local_t2p_l236_fe30b3e5b5_1, local_t2p_l237_c486ecb3d7_2, local_t2p_l238_82cc8a8f4f_3) -> None:
    "Generated function: fn_vendor_loader_src_config_entry_ts_t2p_as_97858d6e8a"
    global _linked_fn_vendor_loader_src_config_entry_ts_t2p_as_97858d6e8a, unit_40369aa6799f, unit_978244ecfe9e, unit_a28d0c353178, unit_cccee44d9889
    if not _linked_fn_vendor_loader_src_config_entry_ts_t2p_as_97858d6e8a:
        from harness._translated.units.vendor.loader.src.config.entry_b2658ad0dc.functions import part_f as unit_40369aa6799f
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from harness._translated.units.vendor.loader.src.config.entry_b2658ad0dc.functions import part_5 as unit_cccee44d9889
        _linked_fn_vendor_loader_src_config_entry_ts_t2p_as_97858d6e8a = True
    with state._heap.frame(state, (local_t2p_l235_26c22d455c_0, local_t2p_l236_fe30b3e5b5_1, local_t2p_l237_c486ecb3d7_2, local_t2p_l238_82cc8a8f4f_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l238_82cc8a8f4f_3.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncValue_8697____add93f7c70(state, value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_8)
                if value_9:
                    _stmt_stack.append([])
                    try:
                        value_10 = local_t2p_l238_82cc8a8f4f_3.get()
                        _stmt_stack[-1].append(value_10)
                        value_11 = _Cell(value_10)
                        _stmt_stack[-1].append(value_11)
                        value_12 = local_t2p_l235_26c22d455c_0.get()
                        _stmt_stack[-1].append(value_12)
                        value_13 = _Cell(value_12)
                        _stmt_stack[-1].append(value_13)
                        value_14 = local_t2p_l236_fe30b3e5b5_1.get()
                        _stmt_stack[-1].append(value_14)
                        value_15 = _Cell(value_14)
                        _stmt_stack[-1].append(value_15)
                        value_16 = local_t2p_l237_c486ecb3d7_2.get()
                        _stmt_stack[-1].append(value_16)
                        value_17 = _Cell(value_16)
                        _stmt_stack[-1].append(value_17)
                        def value_18(capture0, capture1, capture2):
                            def invoke(argument3):
                                return unit_cccee44d9889.fn_vendor_loader_src_config_entry_ts_t2p_as_1326cf2fc8(state, capture0, capture1, capture2, _Cell(argument3))
                            def clone():
                                value_19 = capture0.get()
                                value_20 = _storage._copy_e18b50ad06c684(value_19, True)
                                value_21 = _Cell(value_20)
                                value_22 = capture1.get()
                                value_23 = _Cell(value_22)
                                value_24 = capture2.get()
                                value_25 = _Cell(value_24)
                                return value_18(value_21, value_23, value_25)
                            return _Function(unit_cccee44d9889.fn_vendor_loader_src_config_entry_ts_t2p_as_1326cf2fc8, invoke, clone, state._function_code(unit_cccee44d9889.fn_vendor_loader_src_config_entry_ts_t2p_as_1326cf2fc8), (state, capture0, capture1, capture2,))
                        value_26 = _roots.keep(value_18(value_13, value_15, value_17))
                        value_27 = _Cell(value_26)
                        _stmt_stack[-1].append(value_27)
                        value_28 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_11, value_27)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_29 = local_t2p_l238_82cc8a8f4f_3.get()
                        _stmt_stack[-1].append(value_29)
                        value_30 = _Cell(value_29)
                        _stmt_stack[-1].append(value_30)
                        value_31 = local_t2p_l235_26c22d455c_0.get()
                        _stmt_stack[-1].append(value_31)
                        value_32 = _Cell(value_31)
                        _stmt_stack[-1].append(value_32)
                        value_33 = local_t2p_l236_fe30b3e5b5_1.get()
                        _stmt_stack[-1].append(value_33)
                        value_34 = _Cell(value_33)
                        _stmt_stack[-1].append(value_34)
                        value_35 = local_t2p_l237_c486ecb3d7_2.get()
                        _stmt_stack[-1].append(value_35)
                        value_36 = _Cell(value_35)
                        _stmt_stack[-1].append(value_36)
                        def value_37(capture0, capture1, capture2):
                            def invoke(argument3):
                                return unit_40369aa6799f.fn_vendor_loader_src_config_entry_ts_t2p_as_7fb12f491c(state, capture0, capture1, capture2, _Cell(argument3))
                            def clone():
                                value_38 = capture0.get()
                                value_39 = _storage._copy_e18b50ad06c684(value_38, True)
                                value_40 = _Cell(value_39)
                                value_41 = capture1.get()
                                value_42 = _Cell(value_41)
                                value_43 = capture2.get()
                                value_44 = _Cell(value_43)
                                return value_37(value_40, value_42, value_44)
                            return _Function(unit_40369aa6799f.fn_vendor_loader_src_config_entry_ts_t2p_as_7fb12f491c, invoke, clone, state._function_code(unit_40369aa6799f.fn_vendor_loader_src_config_entry_ts_t2p_as_7fb12f491c), (state, capture0, capture1, capture2,))
                        value_45 = _roots.keep(value_37(value_32, value_34, value_36))
                        value_46 = _Cell(value_45)
                        _stmt_stack[-1].append(value_46)
                        value_47 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_30, value_46)
                    except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_vendor_loader_src_config_entry_ts_t2p_as_937c85cdd8 = False
def fn_vendor_loader_src_config_entry_ts_t2p_as_937c85cdd8(state, local_t2p_l296_e9b6d1fa5b_0, local_t2p_l297_2848b409cc_1) -> None:
    "Generated function: fn_vendor_loader_src_config_entry_ts_t2p_as_937c85cdd8"
    global _linked_fn_vendor_loader_src_config_entry_ts_t2p_as_937c85cdd8, unit_a28d0c353178, unit_d79bc5f7d0bd
    if not _linked_fn_vendor_loader_src_config_entry_ts_t2p_as_937c85cdd8:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_vendor_loader_src_config_entry_ts_t2p_as_937c85cdd8 = True
    with state._heap.frame(state, (local_t2p_l296_e9b6d1fa5b_0, local_t2p_l297_2848b409cc_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l297_2848b409cc_1.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell(value_3)
                _stmt_stack[-1].append(value_4)
                value_5 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReturn_13797____5118ba0995(state, value_4, value_6)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_vendor_loader_src_config_entry_ts_t2p_as_a2a473f52b = False
def fn_vendor_loader_src_config_entry_ts_t2p_as_a2a473f52b(state, local_t2p_l368_362cc58a57_0, local_t2p_l369_94f30f14f9_1) -> None:
    "Generated function: fn_vendor_loader_src_config_entry_ts_t2p_as_a2a473f52b"
    global _linked_fn_vendor_loader_src_config_entry_ts_t2p_as_a2a473f52b, unit_8f2114b967b5, unit_a28d0c353178
    if not _linked_fn_vendor_loader_src_config_entry_ts_t2p_as_a2a473f52b:
        from harness._translated.units.vendor.loader.src.config.entry_b2658ad0dc.functions import part_3 as unit_8f2114b967b5
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_vendor_loader_src_config_entry_ts_t2p_as_a2a473f52b = True
    with state._heap.frame(state, (local_t2p_l368_362cc58a57_0, local_t2p_l369_94f30f14f9_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l369_94f30f14f9_1.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell(value_3)
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell("changes_5015")
                _stmt_stack[-1].append(value_5)
                value_6 = local_t2p_l369_94f30f14f9_1.get()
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
                value_11 = local_t2p_l369_94f30f14f9_1.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = local_t2p_l368_362cc58a57_0.get()
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                def value_15(capture0):
                    def invoke(argument1):
                        return unit_8f2114b967b5.fn_vendor_loader_src_config_entry_ts_t2p_as_abf2b77127(state, capture0, _Cell(argument1))
                    def clone():
                        value_16 = capture0.get()
                        value_17 = _Cell(value_16)
                        return value_15(value_17)
                    return _Function(unit_8f2114b967b5.fn_vendor_loader_src_config_entry_ts_t2p_as_abf2b77127, invoke, clone, state._function_code(unit_8f2114b967b5.fn_vendor_loader_src_config_entry_ts_t2p_as_abf2b77127), (state, capture0,))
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

_linked_fn_vendor_loader_src_config_entry_ts_t2p_as_7c08d8d731 = False
def fn_vendor_loader_src_config_entry_ts_t2p_as_7c08d8d731(state, local_t2p_l385_56d5c46ce1_0, local_t2p_l386_24bcf44e94_1) -> None:
    "Generated function: fn_vendor_loader_src_config_entry_ts_t2p_as_7c08d8d731"
    global _linked_fn_vendor_loader_src_config_entry_ts_t2p_as_7c08d8d731, unit_3d0c4d3b503e, unit_4d89f1d7a209, unit_9cf40e83cb9a, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac73ed8aef22, unit_c5fed1039dd5, unit_d79bc5f7d0bd, unit_de9cf03b56cf, unit_eb829ee37b31, unit_f3e69b8f1871
    if not _linked_fn_vendor_loader_src_config_entry_ts_t2p_as_7c08d8d731:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from harness._translated.units.vendor.loader.src.config.entry_b2658ad0dc.functions import part_d as unit_de9cf03b56cf
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_vendor_loader_src_config_entry_ts_t2p_as_7c08d8d731 = True
    with state._heap.frame(state, (local_t2p_l385_56d5c46ce1_0, local_t2p_l386_24bcf44e94_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l386_24bcf44e94_1.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell(value_3)
                _stmt_stack[-1].append(value_4)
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
                                local_t2p_l387_4172b1a838_7 = value_7
                                _roots.scopes[-1].append(local_t2p_l387_4172b1a838_7)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_9 = local_t2p_l387_4172b1a838_7
                                value_10 = _Cell(value_9)
                                _stmt_stack[-1].append(value_10)
                                value_11 = "keys"
                                value_12 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_11,))
                                _stmt_stack[-1].append(value_12)
                                value_13 = _Cell(value_12)
                                _stmt_stack[-1].append(value_13)
                                value_14 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_10, value_13)
                                _stmt_stack[-1].append(value_14)
                                local_t2p_l388_6f31287587_14 = value_14
                                _roots.scopes[-1].append(local_t2p_l388_6f31287587_14)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_16 = local_t2p_l387_4172b1a838_7
                                value_17 = _Cell(value_16)
                                _stmt_stack[-1].append(value_17)
                                value_18 = local_t2p_l388_6f31287587_14
                                value_19 = _Cell(value_18)
                                _stmt_stack[-1].append(value_19)
                                value_20 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_17, value_19)
                                _stmt_stack[-1].append(value_20)
                                local_t2p_l389_3da7494dc8_20 = value_20
                                _roots.scopes[-1].append(local_t2p_l389_3da7494dc8_20)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_22 = local_t2p_l389_3da7494dc8_20
                            value_23 = _Cell(value_22)
                            _stmt_stack[-1].append(value_23)
                            value_24 = local_t2p_l387_4172b1a838_7
                            value_25 = _Cell(value_24)
                            _stmt_stack[-1].append(value_25)
                            value_26 = local_t2p_l388_6f31287587_14
                            value_27 = _Cell(value_26)
                            _stmt_stack[-1].append(value_27)
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    with _roots.heap.scope_context:
                                        with _roots.heap.statement_context:
                                            value_28 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsObjectNew_20922____a57459e7b5(state)
                                            _stmt_stack[-1].append(value_28)
                                            local_t2p_l390_a7b6cdc305_28 = value_28
                                            _roots.scopes[-1].append(local_t2p_l390_a7b6cdc305_28)
                                        with _roots.heap.statement_context:
                                            value_30 = local_t2p_l390_a7b6cdc305_28
                                            value_31 = _Cell(value_30)
                                            _stmt_stack[-1].append(value_31)
                                            value_32 = local_t2p_l386_24bcf44e94_1.get()
                                            _stmt_stack[-1].append(value_32)
                                            value_33 = _Cell(value_32)
                                            _stmt_stack[-1].append(value_33)
                                            value_34 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReceiver_4778____5b296403d9(state, value_33)
                                            _stmt_stack[-1].append(value_34)
                                            value_35 = _Cell(value_34)
                                            _stmt_stack[-1].append(value_35)
                                            value_36 = _Cell("options")
                                            _stmt_stack[-1].append(value_36)
                                            value_37 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_35, value_36)
                                            _stmt_stack[-1].append(value_37)
                                            value_38 = _Cell(value_37)
                                            _stmt_stack[-1].append(value_38)
                                            value_39 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsCopyDataProperties_3922_2284866b09(state, value_31, value_38)
                                        with _roots.heap.statement_context:
                                            value_40 = local_t2p_l390_a7b6cdc305_28
                                            value_41 = _Cell(value_40)
                                            _stmt_stack[-1].append(value_41)
                                            value_42 = local_t2p_l386_24bcf44e94_1.get()
                                            _stmt_stack[-1].append(value_42)
                                            value_43 = _Cell(value_42)
                                            _stmt_stack[-1].append(value_43)
                                            value_44 = _Cell("legacy_4619")
                                            _stmt_stack[-1].append(value_44)
                                            value_45 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_7238____71252ce387(state, value_43, value_44)
                                            _stmt_stack[-1].append(value_45)
                                            value_46 = _Cell(value_45)
                                            _stmt_stack[-1].append(value_46)
                                            value_47 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsCopyDataProperties_3922_2284866b09(state, value_41, value_46)
                                        value_48 = local_t2p_l390_a7b6cdc305_28
                                        value_49 = value_48
                                    value_50 = _Cell(value_49)
                                    _stmt_stack[-1].append(value_50)
                                    value_51 = _roots.keep(_Vector([value_50], 1))
                                    local_t2p_l391_0a6d4143c5_51 = _roots.bind(_Cell(value_51))
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_53 = _roots.keep(local_t2p_l391_0a6d4143c5_51)
                                value_54 = value_53
                            value_55 = _Cell(value_54)
                            _stmt_stack[-1].append(value_55)
                            value_56 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_23, value_25, value_27, value_55)
                            _stmt_stack[-1].append(value_56)
                            value_57 = value_56
                        local_t2p_l392_0156687b58_57 = value_57
                        _roots.scopes[-1].append(local_t2p_l392_0156687b58_57)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_59 = local_t2p_l392_0156687b58_57
                        value_60 = _Cell(value_59)
                        _stmt_stack[-1].append(value_60)
                        value_61 = "filter"
                        value_62 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_61,))
                        _stmt_stack[-1].append(value_62)
                        value_63 = _Cell(value_62)
                        _stmt_stack[-1].append(value_63)
                        value_64 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_60, value_63)
                        _stmt_stack[-1].append(value_64)
                        local_t2p_l393_684f42a4bb_64 = value_64
                        _roots.scopes[-1].append(local_t2p_l393_684f42a4bb_64)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_66 = local_t2p_l392_0156687b58_57
                        value_67 = _Cell(value_66)
                        _stmt_stack[-1].append(value_67)
                        value_68 = local_t2p_l393_684f42a4bb_64
                        value_69 = _Cell(value_68)
                        _stmt_stack[-1].append(value_69)
                        value_70 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_67, value_69)
                        _stmt_stack[-1].append(value_70)
                        local_t2p_l394_ee865972b1_70 = value_70
                        _roots.scopes[-1].append(local_t2p_l394_ee865972b1_70)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_72 = local_t2p_l394_ee865972b1_70
                    value_73 = _Cell(value_72)
                    _stmt_stack[-1].append(value_73)
                    value_74 = local_t2p_l392_0156687b58_57
                    value_75 = _Cell(value_74)
                    _stmt_stack[-1].append(value_75)
                    value_76 = local_t2p_l393_684f42a4bb_64
                    value_77 = _Cell(value_76)
                    _stmt_stack[-1].append(value_77)
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_78 = _Cell("")
                            _stmt_stack[-1].append(value_78)
                            value_79 = _Cell(1.0)
                            _stmt_stack[-1].append(value_79)
                            value_80 = _Cell("")
                            _stmt_stack[-1].append(value_80)
                            value_81 = _Cell(False)
                            _stmt_stack[-1].append(value_81)
                            value_82 = _Cell(True)
                            _stmt_stack[-1].append(value_82)
                            value_83 = local_t2p_l385_56d5c46ce1_0.get()
                            _stmt_stack[-1].append(value_83)
                            value_84 = _Cell(value_83)
                            _stmt_stack[-1].append(value_84)
                            value_85 = local_t2p_l386_24bcf44e94_1.get()
                            _stmt_stack[-1].append(value_85)
                            value_86 = _Cell(value_85)
                            _stmt_stack[-1].append(value_86)
                            value_87 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReceiver_4778____5b296403d9(state, value_86)
                            _stmt_stack[-1].append(value_87)
                            value_88 = _Cell(value_87)
                            _stmt_stack[-1].append(value_88)
                            value_89 = local_t2p_l386_24bcf44e94_1.get()
                            _stmt_stack[-1].append(value_89)
                            value_90 = _Cell(value_89)
                            _stmt_stack[-1].append(value_90)
                            value_91 = _Cell("legacy_4619")
                            _stmt_stack[-1].append(value_91)
                            value_92 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncCell_4869____fdabf40607(state, value_90, value_91)
                            _stmt_stack[-1].append(value_92)
                            value_93 = _Cell(value_92)
                            _stmt_stack[-1].append(value_93)
                            def value_94(capture0, capture1, capture2):
                                def invoke(argument3, argument4, argument5, argument6):
                                    return unit_de9cf03b56cf.fn_vendor_loader_src_config_entry_ts_t2p_ca_20b19ba693(state, capture0, capture1, capture2, _Cell(argument3), _Cell(argument4), _Cell(argument5), _Cell(argument6))
                                def clone():
                                    value_95 = capture0.get()
                                    value_96 = _Cell(value_95)
                                    value_97 = capture1.get()
                                    value_98 = _storage._copy_e18b50ad06c684(value_97, True)
                                    value_99 = _Cell(value_98)
                                    value_100 = capture2.get()
                                    value_101 = _Cell(value_100)
                                    return value_94(value_96, value_99, value_101)
                                return _Function(unit_de9cf03b56cf.fn_vendor_loader_src_config_entry_ts_t2p_ca_20b19ba693, invoke, clone, state._function_code(unit_de9cf03b56cf.fn_vendor_loader_src_config_entry_ts_t2p_ca_20b19ba693), (state, capture0, capture1, capture2,))
                            value_102 = _roots.keep(value_94(value_84, value_88, value_93))
                            value_103 = _Cell(value_102)
                            _stmt_stack[-1].append(value_103)
                            value_104 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSourceCallable_69742____9385e20999(state, value_78, value_79, value_80, value_81, value_82, value_103)
                            _stmt_stack[-1].append(value_104)
                            value_105 = _Cell(value_104)
                            _stmt_stack[-1].append(value_105)
                            value_106 = _roots.keep(_Vector([value_105], 1))
                            local_t2p_l395_a63f6b0a08_106 = _roots.bind(_Cell(value_106))
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_108 = _roots.keep(local_t2p_l395_a63f6b0a08_106)
                        value_109 = value_108
                    value_110 = _Cell(value_109)
                    _stmt_stack[-1].append(value_110)
                    value_111 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_73, value_75, value_77, value_110)
                    _stmt_stack[-1].append(value_111)
                    value_112 = value_111
                value_113 = _Cell(value_112)
                _stmt_stack[-1].append(value_113)
                value_114 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncSetValue_8875____c00cfb70de(state, value_4, value_113)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_115 = local_t2p_l386_24bcf44e94_1.get()
                _stmt_stack[-1].append(value_115)
                value_116 = _Cell(value_115)
                _stmt_stack[-1].append(value_116)
                value_117 = local_t2p_l385_56d5c46ce1_0.get()
                _stmt_stack[-1].append(value_117)
                value_118 = _Cell(value_117)
                _stmt_stack[-1].append(value_118)
                def value_119(capture0):
                    def invoke(argument1):
                        return fn_vendor_loader_src_config_entry_ts_t2p_as_a2a473f52b(state, capture0, _Cell(argument1))
                    def clone():
                        value_120 = capture0.get()
                        value_121 = _Cell(value_120)
                        return value_119(value_121)
                    return _Function(fn_vendor_loader_src_config_entry_ts_t2p_as_a2a473f52b, invoke, clone, state._function_code(fn_vendor_loader_src_config_entry_ts_t2p_as_a2a473f52b), (state, capture0,))
                value_122 = _roots.keep(value_119(value_118))
                value_123 = _Cell(value_122)
                _stmt_stack[-1].append(value_123)
                value_124 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_116, value_123)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_vendor_loader_src_config_entry_ts_t2p_me_34bf65ef7c = False
def fn_vendor_loader_src_config_entry_ts_t2p_me_34bf65ef7c(state, local_t2p_l547_9596fa1b52_0, local_t2p_l548_ea772ff224_1):
    "Generated function: fn_vendor_loader_src_config_entry_ts_t2p_me_34bf65ef7c"
    global _linked_fn_vendor_loader_src_config_entry_ts_t2p_me_34bf65ef7c, unit_232313f05355, unit_2ba5cc3acfc5, unit_4d89f1d7a209, unit_5eff9a3dc39c, unit_5f1acd6a945c, unit_8708833b1cd3, unit_8f2114b967b5, unit_978244ecfe9e, unit_9cf40e83cb9a, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac73ed8aef22, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f3e69b8f1871, unit_fa6768f26563
    if not _linked_fn_vendor_loader_src_config_entry_ts_t2p_me_34bf65ef7c:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from harness._translated.units.vendor.loader.src.config.entry_b2658ad0dc.functions import part_1 as unit_2ba5cc3acfc5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from harness._translated.units.vendor.cosmokit.src import index_58ce598c87 as unit_5eff9a3dc39c
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from harness._translated.units.vendor.cordis.src import index_f603e153a4 as unit_8708833b1cd3
        from harness._translated.units.vendor.loader.src.config.entry_b2658ad0dc.functions import part_3 as unit_8f2114b967b5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_vendor_loader_src_config_entry_ts_t2p_me_34bf65ef7c = True
    with state._heap.frame(state, (local_t2p_l547_9596fa1b52_0, local_t2p_l548_ea772ff224_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = _Cell("fiber")
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell(False)
                _stmt_stack[-1].append(value_4)
                value_5 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_3, value_4)
                _stmt_stack[-1].append(value_5)
                local_t2p_l549_ee579b0f4e_5 = _roots.bind(_Cell(value_5))
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_7 = _Cell("refs")
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(False)
                _stmt_stack[-1].append(value_8)
                value_9 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_7, value_8)
                _stmt_stack[-1].append(value_9)
                local_t2p_l550_f2642d36b1_9 = value_9
                _roots.scopes[-1].append(local_t2p_l550_f2642d36b1_9)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_11 = _Cell("raw")
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(False)
                _stmt_stack[-1].append(value_12)
                value_13 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_11, value_12)
                _stmt_stack[-1].append(value_13)
                local_t2p_l551_4aa9d21e64_13 = _roots.bind(_Cell(value_13))
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_15 = _Cell("candidate")
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(True)
                _stmt_stack[-1].append(value_16)
                value_17 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_15, value_16)
                _stmt_stack[-1].append(value_17)
                local_t2p_l552_26016538c9_17 = value_17
                _roots.scopes[-1].append(local_t2p_l552_26016538c9_17)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_19 = _Cell("paths")
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(False)
                _stmt_stack[-1].append(value_20)
                value_21 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_19, value_20)
                _stmt_stack[-1].append(value_21)
                local_t2p_l553_2a47907632_21 = value_21
                _roots.scopes[-1].append(local_t2p_l553_2a47907632_21)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_23 = _Cell("self")
                _stmt_stack[-1].append(value_23)
                value_24 = _Cell(False)
                _stmt_stack[-1].append(value_24)
                value_25 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_23, value_24)
                _stmt_stack[-1].append(value_25)
                local_t2p_l554_0f472eb6b2_25 = value_25
                _roots.scopes[-1].append(local_t2p_l554_0f472eb6b2_25)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_27 = local_t2p_l549_ee579b0f4e_5.get()
                _stmt_stack[-1].append(value_27)
                value_28 = _Cell(value_27)
                _stmt_stack[-1].append(value_28)
                value_29 = local_t2p_l548_ea772ff224_1.get()
                _stmt_stack[-1].append(value_29)
                value_30 = _Cell(value_29)
                _stmt_stack[-1].append(value_30)
                value_31 = _Cell("fiber")
                _stmt_stack[-1].append(value_31)
                value_32 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_30, value_31)
                _stmt_stack[-1].append(value_32)
                value_33 = _Cell(value_32)
                _stmt_stack[-1].append(value_33)
                value_34 = _Cell("ctx")
                _stmt_stack[-1].append(value_34)
                value_35 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_33, value_34)
                _stmt_stack[-1].append(value_35)
                value_36 = _Cell(value_35)
                _stmt_stack[-1].append(value_36)
                value_37 = _Cell("fiber")
                _stmt_stack[-1].append(value_37)
                value_38 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_36, value_37)
                _stmt_stack[-1].append(value_38)
                value_39 = _Cell(value_38)
                _stmt_stack[-1].append(value_39)
                value_40 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_28, value_39)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_41 = local_t2p_l550_f2642d36b1_9
                value_42 = _Cell(value_41)
                _stmt_stack[-1].append(value_42)
                value_43 = state.global_vendor_cosmokit_src_index_ts_t2p_module__15ef790459.get()
                _stmt_stack[-1].append(value_43)
                value_44 = _Cell(value_43)
                _stmt_stack[-1].append(value_44)
                value_45 = _Cell("volatileEntries")
                _stmt_stack[-1].append(value_45)
                value_46 = _Cell("volatileEntries")
                _stmt_stack[-1].append(value_46)
                value_47 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleReadImp_0de124bd2a(state, value_44, value_45, value_46)
                _stmt_stack[-1].append(value_47)
                value_48 = _Cell(value_47)
                _stmt_stack[-1].append(value_48)
                value_49 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_49)
                value_50 = _Cell(value_49)
                _stmt_stack[-1].append(value_50)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_51 = local_t2p_l549_ee579b0f4e_5.get()
                        _stmt_stack[-1].append(value_51)
                        value_52 = _Cell(value_51)
                        _stmt_stack[-1].append(value_52)
                        value_53 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_52)
                        _stmt_stack[-1].append(value_53)
                        value_54 = _Cell(value_53)
                        _stmt_stack[-1].append(value_54)
                        value_55 = _Cell("effectiveConfig")
                        _stmt_stack[-1].append(value_55)
                        value_56 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_54, value_55)
                        _stmt_stack[-1].append(value_56)
                        value_57 = _Cell(value_56)
                        _stmt_stack[-1].append(value_57)
                        value_58 = _roots.keep(_Vector([value_57], 1))
                        local_t2p_l555_dfdcbc3755_58 = _roots.bind(_Cell(value_58))
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_60 = _roots.keep(local_t2p_l555_dfdcbc3755_58)
                    value_61 = value_60
                value_62 = _Cell(value_61)
                _stmt_stack[-1].append(value_62)
                value_63 = _Cell("volatileEntries")
                _stmt_stack[-1].append(value_63)
                value_64 = _Cell(True)
                _stmt_stack[-1].append(value_64)
                value_65 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_48, value_50, value_62, value_63, value_64)
                _stmt_stack[-1].append(value_65)
                value_66 = _Cell(value_65)
                _stmt_stack[-1].append(value_66)
                value_67 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_42, value_66)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_68 = local_t2p_l550_f2642d36b1_9
                value_69 = _Cell(value_68)
                _stmt_stack[-1].append(value_69)
                value_70 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_69)
                _stmt_stack[-1].append(value_70)
                value_71 = _Cell(value_70)
                _stmt_stack[-1].append(value_71)
                value_72 = _Cell("length")
                _stmt_stack[-1].append(value_72)
                value_73 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_71, value_72)
                _stmt_stack[-1].append(value_73)
                value_74 = _Cell(value_73)
                _stmt_stack[-1].append(value_74)
                value_75 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_74)
                value_76 = not (value_75)
                value_77 = value_76
                value_78 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_77,))
                _stmt_stack[-1].append(value_78)
                value_79 = _Cell(value_78)
                _stmt_stack[-1].append(value_79)
                value_80 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_79)
                if value_80:
                    _stmt_stack.append([])
                    try:
                        value_81 = True
                        value_82 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_81,))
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
                value_83 = local_t2p_l551_4aa9d21e64_13.get()
                _stmt_stack[-1].append(value_83)
                value_84 = _Cell(value_83)
                _stmt_stack[-1].append(value_84)
                value_85 = local_t2p_l548_ea772ff224_1.get()
                _stmt_stack[-1].append(value_85)
                value_86 = _Cell(value_85)
                _stmt_stack[-1].append(value_86)
                value_87 = _Cell("options")
                _stmt_stack[-1].append(value_87)
                value_88 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_86, value_87)
                _stmt_stack[-1].append(value_88)
                value_89 = _Cell(value_88)
                _stmt_stack[-1].append(value_89)
                value_90 = _Cell("config")
                _stmt_stack[-1].append(value_90)
                value_91 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_89, value_90)
                _stmt_stack[-1].append(value_91)
                value_92 = _Cell(value_91)
                _stmt_stack[-1].append(value_92)
                value_93 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_84, value_92)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_94 = local_t2p_l552_26016538c9_17
                value_95 = _Cell(value_94)
                _stmt_stack[-1].append(value_95)
                value_96 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_96)
                value_97 = _Cell(value_96)
                _stmt_stack[-1].append(value_97)
                value_98 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_95, value_97)
            except (_Return, _Thrown) as _stmt_error:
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
                value_99 = None
                try:
                    try:
                        with _roots.heap.statement_context:
                            with _roots.heap.scope_context:
                                with _roots.heap.scope_context:
                                    with _roots.heap.statement_context:
                                        def value_101():
                                            with _roots.heap.scope_context:
                                                _stmt_stack.append([])
                                                try:
                                                    value_102 = local_t2p_l549_ee579b0f4e_5.get()
                                                    _stmt_stack[-1].append(value_102)
                                                    value_103 = _Cell(value_102)
                                                    _stmt_stack[-1].append(value_103)
                                                    value_104 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_103)
                                                    _stmt_stack[-1].append(value_104)
                                                    local_t2p_l556_15b400df29_104 = value_104
                                                    _roots.scopes[-1].append(local_t2p_l556_15b400df29_104)
                                                except (_Return, _Thrown) as _stmt_error:
                                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                        _stmt_stack[-2].append(_stmt_error.value)
                                                    raise
                                                finally:
                                                    _stmt_stack.pop()
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                                _stmt_stack.append([])
                                                try:
                                                    value_106 = local_t2p_l556_15b400df29_104
                                                    value_107 = _Cell(value_106)
                                                    _stmt_stack[-1].append(value_107)
                                                    value_108 = "resolveConfig"
                                                    value_109 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_108,))
                                                    _stmt_stack[-1].append(value_109)
                                                    value_110 = _Cell(value_109)
                                                    _stmt_stack[-1].append(value_110)
                                                    value_111 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_107, value_110)
                                                    _stmt_stack[-1].append(value_111)
                                                    local_t2p_l557_e2803761bd_111 = value_111
                                                    _roots.scopes[-1].append(local_t2p_l557_e2803761bd_111)
                                                except (_Return, _Thrown) as _stmt_error:
                                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                        _stmt_stack[-2].append(_stmt_error.value)
                                                    raise
                                                finally:
                                                    _stmt_stack.pop()
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                                _stmt_stack.append([])
                                                try:
                                                    value_113 = local_t2p_l556_15b400df29_104
                                                    value_114 = _Cell(value_113)
                                                    _stmt_stack[-1].append(value_114)
                                                    value_115 = local_t2p_l557_e2803761bd_111
                                                    value_116 = _Cell(value_115)
                                                    _stmt_stack[-1].append(value_116)
                                                    value_117 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_114, value_116)
                                                    _stmt_stack[-1].append(value_117)
                                                    local_t2p_l558_a50ee4c0e6_117 = value_117
                                                    _roots.scopes[-1].append(local_t2p_l558_a50ee4c0e6_117)
                                                except (_Return, _Thrown) as _stmt_error:
                                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                        _stmt_stack[-2].append(_stmt_error.value)
                                                    raise
                                                finally:
                                                    _stmt_stack.pop()
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                                value_119 = local_t2p_l558_a50ee4c0e6_117
                                                value_120 = _Cell(value_119)
                                                _stmt_stack[-1].append(value_120)
                                                value_121 = local_t2p_l556_15b400df29_104
                                                value_122 = _Cell(value_121)
                                                _stmt_stack[-1].append(value_122)
                                                value_123 = local_t2p_l557_e2803761bd_111
                                                value_124 = _Cell(value_123)
                                                _stmt_stack[-1].append(value_124)
                                                with _roots.heap.scope_context:
                                                    with _roots.heap.statement_context:
                                                        value_125 = local_t2p_l551_4aa9d21e64_13.get()
                                                        _stmt_stack[-1].append(value_125)
                                                        value_126 = _Cell(value_125)
                                                        _stmt_stack[-1].append(value_126)
                                                        value_127 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_126)
                                                        _stmt_stack[-1].append(value_127)
                                                        value_128 = _Cell(value_127)
                                                        _stmt_stack[-1].append(value_128)
                                                        value_129 = _roots.keep(_Vector([value_128], 1))
                                                        local_t2p_l559_2c535902bc_129 = _roots.bind(_Cell(value_129))
                                                    value_131 = _roots.keep(local_t2p_l559_2c535902bc_129)
                                                    value_132 = value_131
                                                value_133 = _Cell(value_132)
                                                _stmt_stack[-1].append(value_133)
                                                value_134 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_120, value_122, value_124, value_133)
                                                _stmt_stack[-1].append(value_134)
                                                value_135 = value_134
                                            return value_135
                                        value_136 = _roots.keep(value_101())
                                        local_t2p_l560_5d6fc149fa_136 = value_136
                                        _roots.scopes[-1].append(local_t2p_l560_5d6fc149fa_136)
                                    _stmt_stack.append([])
                                    try:
                                        value_138 = local_t2p_l552_26016538c9_17
                                        value_139 = _Cell(value_138)
                                        _stmt_stack[-1].append(value_139)
                                        value_140 = local_t2p_l560_5d6fc149fa_136
                                        value_141 = _Cell(value_140)
                                        _stmt_stack[-1].append(value_141)
                                        value_142 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_139, value_141)
                                    except (_Return, _Thrown) as _stmt_error:
                                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                            _stmt_stack[-2].append(_stmt_error.value)
                                        raise
                                    finally:
                                        _stmt_stack.pop()
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_143 = local_t2p_l560_5d6fc149fa_136
                                    value_144 = value_143
                                value_145 = _roots.keep(value_144)
                    except _Thrown as value_100:
                        if value_100.type_key == "_exception_e18b50ad06c684":
                            with _roots.heap.scope_context:
                                local_t2p_l561_b018810c9d_145 = _roots.bind(_Cell(value_100.value))
                                _stmt_stack.append([])
                                try:
                                    with _roots.heap.scope_context:
                                        _stmt_stack.append([])
                                        try:
                                            value_147 = local_t2p_l548_ea772ff224_1.get()
                                            _stmt_stack[-1].append(value_147)
                                            value_148 = _Cell(value_147)
                                            _stmt_stack[-1].append(value_148)
                                            value_149 = _Cell("ctx")
                                            _stmt_stack[-1].append(value_149)
                                            value_150 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_148, value_149)
                                            _stmt_stack[-1].append(value_150)
                                            value_151 = _Cell(value_150)
                                            _stmt_stack[-1].append(value_151)
                                            value_152 = _Cell("logger")
                                            _stmt_stack[-1].append(value_152)
                                            value_153 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_151, value_152)
                                            _stmt_stack[-1].append(value_153)
                                            local_t2p_l562_5ff29ab6b7_153 = value_153
                                            _roots.scopes[-1].append(local_t2p_l562_5ff29ab6b7_153)
                                        except (_Return, _Thrown) as _stmt_error:
                                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                _stmt_stack[-2].append(_stmt_error.value)
                                            raise
                                        finally:
                                            _stmt_stack.pop()
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        _stmt_stack.append([])
                                        try:
                                            value_155 = local_t2p_l562_5ff29ab6b7_153
                                            value_156 = _Cell(value_155)
                                            _stmt_stack[-1].append(value_156)
                                            value_157 = "warn"
                                            value_158 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_157,))
                                            _stmt_stack[-1].append(value_158)
                                            value_159 = _Cell(value_158)
                                            _stmt_stack[-1].append(value_159)
                                            value_160 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_156, value_159)
                                            _stmt_stack[-1].append(value_160)
                                            local_t2p_l563_4270d02cdb_160 = value_160
                                            _roots.scopes[-1].append(local_t2p_l563_4270d02cdb_160)
                                        except (_Return, _Thrown) as _stmt_error:
                                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                _stmt_stack[-2].append(_stmt_error.value)
                                            raise
                                        finally:
                                            _stmt_stack.pop()
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        _stmt_stack.append([])
                                        try:
                                            value_162 = local_t2p_l562_5ff29ab6b7_153
                                            value_163 = _Cell(value_162)
                                            _stmt_stack[-1].append(value_163)
                                            value_164 = local_t2p_l563_4270d02cdb_160
                                            value_165 = _Cell(value_164)
                                            _stmt_stack[-1].append(value_165)
                                            value_166 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_163, value_165)
                                            _stmt_stack[-1].append(value_166)
                                            local_t2p_l564_efa1141083_166 = value_166
                                            _roots.scopes[-1].append(local_t2p_l564_efa1141083_166)
                                        except (_Return, _Thrown) as _stmt_error:
                                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                _stmt_stack[-2].append(_stmt_error.value)
                                            raise
                                        finally:
                                            _stmt_stack.pop()
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        value_168 = local_t2p_l564_efa1141083_166
                                        value_169 = _Cell(value_168)
                                        _stmt_stack[-1].append(value_169)
                                        value_170 = local_t2p_l562_5ff29ab6b7_153
                                        value_171 = _Cell(value_170)
                                        _stmt_stack[-1].append(value_171)
                                        value_172 = local_t2p_l563_4270d02cdb_160
                                        value_173 = _Cell(value_172)
                                        _stmt_stack[-1].append(value_173)
                                        def value_174():
                                            with _roots.heap.scope_context:
                                                _stmt_stack.append([])
                                                try:
                                                    value_175 = "volatile config update failed for %C"
                                                    value_176 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_175,))
                                                    _stmt_stack[-1].append(value_176)
                                                    value_177 = _Cell(value_176)
                                                    _stmt_stack[-1].append(value_177)
                                                    value_178 = local_t2p_l548_ea772ff224_1.get()
                                                    _stmt_stack[-1].append(value_178)
                                                    value_179 = _Cell(value_178)
                                                    _stmt_stack[-1].append(value_179)
                                                    value_180 = _Cell("options")
                                                    _stmt_stack[-1].append(value_180)
                                                    value_181 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_179, value_180)
                                                    _stmt_stack[-1].append(value_181)
                                                    value_182 = _Cell(value_181)
                                                    _stmt_stack[-1].append(value_182)
                                                    value_183 = _Cell("id")
                                                    _stmt_stack[-1].append(value_183)
                                                    value_184 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_182, value_183)
                                                    _stmt_stack[-1].append(value_184)
                                                    value_185 = _Cell(value_184)
                                                    _stmt_stack[-1].append(value_185)
                                                    value_186 = _roots.keep(_Vector([value_177, value_185], 2))
                                                    local_t2p_l565_579a05e406_186 = _roots.bind(_Cell(value_186))
                                                except (_Return, _Thrown) as _stmt_error:
                                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                        _stmt_stack[-2].append(_stmt_error.value)
                                                    raise
                                                finally:
                                                    _stmt_stack.pop()
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                                value_188 = _roots.keep(local_t2p_l565_579a05e406_186)
                                                value_189 = value_188
                                            return value_189
                                        value_190 = _roots.keep(value_174())
                                        value_191 = _Cell(value_190)
                                        _stmt_stack[-1].append(value_191)
                                        value_192 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_169, value_171, value_173, value_191)
                                        _stmt_stack[-1].append(value_192)
                                        value_193 = value_192
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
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
                                            value_194 = local_t2p_l548_ea772ff224_1.get()
                                            _stmt_stack[-1].append(value_194)
                                            value_195 = _Cell(value_194)
                                            _stmt_stack[-1].append(value_195)
                                            value_196 = _Cell("ctx")
                                            _stmt_stack[-1].append(value_196)
                                            value_197 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_195, value_196)
                                            _stmt_stack[-1].append(value_197)
                                            value_198 = _Cell(value_197)
                                            _stmt_stack[-1].append(value_198)
                                            value_199 = _Cell("logger")
                                            _stmt_stack[-1].append(value_199)
                                            value_200 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_198, value_199)
                                            _stmt_stack[-1].append(value_200)
                                            local_t2p_l566_9f1d9cc683_200 = value_200
                                            _roots.scopes[-1].append(local_t2p_l566_9f1d9cc683_200)
                                        except (_Return, _Thrown) as _stmt_error:
                                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                _stmt_stack[-2].append(_stmt_error.value)
                                            raise
                                        finally:
                                            _stmt_stack.pop()
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        _stmt_stack.append([])
                                        try:
                                            value_202 = local_t2p_l566_9f1d9cc683_200
                                            value_203 = _Cell(value_202)
                                            _stmt_stack[-1].append(value_203)
                                            value_204 = "warn"
                                            value_205 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_204,))
                                            _stmt_stack[-1].append(value_205)
                                            value_206 = _Cell(value_205)
                                            _stmt_stack[-1].append(value_206)
                                            value_207 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_203, value_206)
                                            _stmt_stack[-1].append(value_207)
                                            local_t2p_l567_87123bd059_207 = value_207
                                            _roots.scopes[-1].append(local_t2p_l567_87123bd059_207)
                                        except (_Return, _Thrown) as _stmt_error:
                                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                _stmt_stack[-2].append(_stmt_error.value)
                                            raise
                                        finally:
                                            _stmt_stack.pop()
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        _stmt_stack.append([])
                                        try:
                                            value_209 = local_t2p_l566_9f1d9cc683_200
                                            value_210 = _Cell(value_209)
                                            _stmt_stack[-1].append(value_210)
                                            value_211 = local_t2p_l567_87123bd059_207
                                            value_212 = _Cell(value_211)
                                            _stmt_stack[-1].append(value_212)
                                            value_213 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_210, value_212)
                                            _stmt_stack[-1].append(value_213)
                                            local_t2p_l568_4d938ee070_213 = value_213
                                            _roots.scopes[-1].append(local_t2p_l568_4d938ee070_213)
                                        except (_Return, _Thrown) as _stmt_error:
                                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                _stmt_stack[-2].append(_stmt_error.value)
                                            raise
                                        finally:
                                            _stmt_stack.pop()
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        value_215 = local_t2p_l568_4d938ee070_213
                                        value_216 = _Cell(value_215)
                                        _stmt_stack[-1].append(value_216)
                                        value_217 = local_t2p_l566_9f1d9cc683_200
                                        value_218 = _Cell(value_217)
                                        _stmt_stack[-1].append(value_218)
                                        value_219 = local_t2p_l567_87123bd059_207
                                        value_220 = _Cell(value_219)
                                        _stmt_stack[-1].append(value_220)
                                        def value_221():
                                            with _roots.heap.scope_context:
                                                try:
                                                    value_222 = local_t2p_l561_b018810c9d_145.get()
                                                    value_223 = _Cell(value_222)
                                                    value_224 = _Vector([value_223], 1)
                                                    local_t2p_l569_e4066fede4_224 = _roots.bind(_Cell(value_224))
                                                finally:
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                                value_226 = _roots.keep(local_t2p_l569_e4066fede4_224)
                                                value_227 = value_226
                                            return value_227
                                        value_228 = _roots.keep(value_221())
                                        value_229 = _Cell(value_228)
                                        _stmt_stack[-1].append(value_229)
                                        value_230 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_216, value_218, value_220, value_229)
                                        _stmt_stack[-1].append(value_230)
                                        value_231 = value_230
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_232 = True
                                    value_233 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_232,))
                                    _stmt_stack[-1].append(value_233)
                                    raise _Return(value_233)
                                except (_Return, _Thrown) as _stmt_error:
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
                except BaseException as value_100:
                    value_99 = value_100
                if not isinstance(value_99, (_Exit, _Abort)):
                    try:
                        with _Unwinding(state, value_99):
                            pass
                    except BaseException as value_100:
                        value_99 = value_100
                if value_99 is not None:
                    raise value_99
            _stmt_stack.append([])
            try:
                value_234 = state.global_vendor_cosmokit_src_index_ts_t2p_module__15ef790459.get()
                _stmt_stack[-1].append(value_234)
                value_235 = _Cell(value_234)
                _stmt_stack[-1].append(value_235)
                value_236 = _Cell("deepEqual")
                _stmt_stack[-1].append(value_236)
                value_237 = _Cell("deepEqual")
                _stmt_stack[-1].append(value_237)
                value_238 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleReadImp_0de124bd2a(state, value_235, value_236, value_237)
                _stmt_stack[-1].append(value_238)
                value_239 = _Cell(value_238)
                _stmt_stack[-1].append(value_239)
                value_240 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_240)
                value_241 = _Cell(value_240)
                _stmt_stack[-1].append(value_241)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_242 = local_t2p_l549_ee579b0f4e_5.get()
                        _stmt_stack[-1].append(value_242)
                        value_243 = _Cell(value_242)
                        _stmt_stack[-1].append(value_243)
                        value_244 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_243)
                        _stmt_stack[-1].append(value_244)
                        value_245 = _Cell(value_244)
                        _stmt_stack[-1].append(value_245)
                        value_246 = _Cell("effectiveConfig")
                        _stmt_stack[-1].append(value_246)
                        value_247 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_245, value_246)
                        _stmt_stack[-1].append(value_247)
                        value_248 = _Cell(value_247)
                        _stmt_stack[-1].append(value_248)
                        value_249 = local_t2p_l552_26016538c9_17
                        value_250 = _Cell(value_249)
                        _stmt_stack[-1].append(value_250)
                        value_251 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_250)
                        _stmt_stack[-1].append(value_251)
                        value_252 = _Cell(value_251)
                        _stmt_stack[-1].append(value_252)
                        value_253 = True
                        value_254 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_253,))
                        _stmt_stack[-1].append(value_254)
                        value_255 = _Cell(value_254)
                        _stmt_stack[-1].append(value_255)
                        value_256 = _roots.keep(_Vector([value_248, value_252, value_255], 3))
                        local_t2p_l570_031a6232cd_256 = _roots.bind(_Cell(value_256))
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_258 = _roots.keep(local_t2p_l570_031a6232cd_256)
                    value_259 = value_258
                value_260 = _Cell(value_259)
                _stmt_stack[-1].append(value_260)
                value_261 = _Cell("deepEqual")
                _stmt_stack[-1].append(value_261)
                value_262 = _Cell(True)
                _stmt_stack[-1].append(value_262)
                value_263 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_239, value_241, value_260, value_261, value_262)
                _stmt_stack[-1].append(value_263)
                value_264 = _Cell(value_263)
                _stmt_stack[-1].append(value_264)
                value_265 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_264)
                value_266 = not (value_265)
                value_267 = value_266
                value_268 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_267,))
                _stmt_stack[-1].append(value_268)
                value_269 = _Cell(value_268)
                _stmt_stack[-1].append(value_269)
                value_270 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_269)
                if value_270:
                    _stmt_stack.append([])
                    try:
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                value_271 = local_t2p_l548_ea772ff224_1.get()
                                _stmt_stack[-1].append(value_271)
                                value_272 = _Cell(value_271)
                                _stmt_stack[-1].append(value_272)
                                value_273 = _Cell("ctx")
                                _stmt_stack[-1].append(value_273)
                                value_274 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_272, value_273)
                                _stmt_stack[-1].append(value_274)
                                value_275 = _Cell(value_274)
                                _stmt_stack[-1].append(value_275)
                                value_276 = _Cell("logger")
                                _stmt_stack[-1].append(value_276)
                                value_277 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_275, value_276)
                                _stmt_stack[-1].append(value_277)
                                local_t2p_l571_1d9b267f7c_277 = value_277
                                _roots.scopes[-1].append(local_t2p_l571_1d9b267f7c_277)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_279 = local_t2p_l571_1d9b267f7c_277
                                value_280 = _Cell(value_279)
                                _stmt_stack[-1].append(value_280)
                                value_281 = "debug"
                                value_282 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_281,))
                                _stmt_stack[-1].append(value_282)
                                value_283 = _Cell(value_282)
                                _stmt_stack[-1].append(value_283)
                                value_284 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_280, value_283)
                                _stmt_stack[-1].append(value_284)
                                local_t2p_l572_9c6a68fa26_284 = value_284
                                _roots.scopes[-1].append(local_t2p_l572_9c6a68fa26_284)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_286 = local_t2p_l571_1d9b267f7c_277
                                value_287 = _Cell(value_286)
                                _stmt_stack[-1].append(value_287)
                                value_288 = local_t2p_l572_9c6a68fa26_284
                                value_289 = _Cell(value_288)
                                _stmt_stack[-1].append(value_289)
                                value_290 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_287, value_289)
                                _stmt_stack[-1].append(value_290)
                                local_t2p_l573_faea95a5e7_290 = value_290
                                _roots.scopes[-1].append(local_t2p_l573_faea95a5e7_290)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_292 = local_t2p_l573_faea95a5e7_290
                            value_293 = _Cell(value_292)
                            _stmt_stack[-1].append(value_293)
                            value_294 = local_t2p_l571_1d9b267f7c_277
                            value_295 = _Cell(value_294)
                            _stmt_stack[-1].append(value_295)
                            value_296 = local_t2p_l572_9c6a68fa26_284
                            value_297 = _Cell(value_296)
                            _stmt_stack[-1].append(value_297)
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    value_298 = "ordinary config values of %C changed with its volatile values; applying the ordinary update"
                                    value_299 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_298,))
                                    _stmt_stack[-1].append(value_299)
                                    value_300 = _Cell(value_299)
                                    _stmt_stack[-1].append(value_300)
                                    value_301 = local_t2p_l548_ea772ff224_1.get()
                                    _stmt_stack[-1].append(value_301)
                                    value_302 = _Cell(value_301)
                                    _stmt_stack[-1].append(value_302)
                                    value_303 = _Cell("options")
                                    _stmt_stack[-1].append(value_303)
                                    value_304 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_302, value_303)
                                    _stmt_stack[-1].append(value_304)
                                    value_305 = _Cell(value_304)
                                    _stmt_stack[-1].append(value_305)
                                    value_306 = _Cell("id")
                                    _stmt_stack[-1].append(value_306)
                                    value_307 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_305, value_306)
                                    _stmt_stack[-1].append(value_307)
                                    value_308 = _Cell(value_307)
                                    _stmt_stack[-1].append(value_308)
                                    value_309 = _roots.keep(_Vector([value_300, value_308], 2))
                                    local_t2p_l574_0796ad2be3_309 = _roots.bind(_Cell(value_309))
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_311 = _roots.keep(local_t2p_l574_0796ad2be3_309)
                                value_312 = value_311
                            value_313 = _Cell(value_312)
                            _stmt_stack[-1].append(value_313)
                            value_314 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_293, value_295, value_297, value_313)
                            _stmt_stack[-1].append(value_314)
                            value_315 = value_314
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_316 = False
                        value_317 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_316,))
                        _stmt_stack[-1].append(value_317)
                        raise _Return(value_317)
                    except (_Return, _Thrown) as _stmt_error:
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
                value_318 = local_t2p_l553_2a47907632_21
                value_319 = _Cell(value_318)
                _stmt_stack[-1].append(value_319)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_320 = local_t2p_l550_f2642d36b1_9
                        value_321 = _Cell(value_320)
                        _stmt_stack[-1].append(value_321)
                        value_322 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_321)
                        _stmt_stack[-1].append(value_322)
                        local_t2p_l575_47f4bb310b_322 = value_322
                        _roots.scopes[-1].append(local_t2p_l575_47f4bb310b_322)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_324 = local_t2p_l575_47f4bb310b_322
                        value_325 = _Cell(value_324)
                        _stmt_stack[-1].append(value_325)
                        value_326 = "flatMap"
                        value_327 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_326,))
                        _stmt_stack[-1].append(value_327)
                        value_328 = _Cell(value_327)
                        _stmt_stack[-1].append(value_328)
                        value_329 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_325, value_328)
                        _stmt_stack[-1].append(value_329)
                        local_t2p_l576_40d0b7954d_329 = value_329
                        _roots.scopes[-1].append(local_t2p_l576_40d0b7954d_329)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_331 = local_t2p_l575_47f4bb310b_322
                        value_332 = _Cell(value_331)
                        _stmt_stack[-1].append(value_332)
                        value_333 = local_t2p_l576_40d0b7954d_329
                        value_334 = _Cell(value_333)
                        _stmt_stack[-1].append(value_334)
                        value_335 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_332, value_334)
                        _stmt_stack[-1].append(value_335)
                        local_t2p_l577_ad277bd12b_335 = value_335
                        _roots.scopes[-1].append(local_t2p_l577_ad277bd12b_335)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_337 = local_t2p_l577_ad277bd12b_335
                    value_338 = _Cell(value_337)
                    _stmt_stack[-1].append(value_338)
                    value_339 = local_t2p_l575_47f4bb310b_322
                    value_340 = _Cell(value_339)
                    _stmt_stack[-1].append(value_340)
                    value_341 = local_t2p_l576_40d0b7954d_329
                    value_342 = _Cell(value_341)
                    _stmt_stack[-1].append(value_342)
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_343 = _Cell("")
                            _stmt_stack[-1].append(value_343)
                            value_344 = _Cell(1.0)
                            _stmt_stack[-1].append(value_344)
                            value_345 = _Cell("")
                            _stmt_stack[-1].append(value_345)
                            value_346 = _Cell(False)
                            _stmt_stack[-1].append(value_346)
                            value_347 = _Cell(True)
                            _stmt_stack[-1].append(value_347)
                            value_348 = local_t2p_l547_9596fa1b52_0.get()
                            _stmt_stack[-1].append(value_348)
                            value_349 = _Cell(value_348)
                            _stmt_stack[-1].append(value_349)
                            value_350 = local_t2p_l552_26016538c9_17
                            value_351 = _Cell(value_350)
                            _stmt_stack[-1].append(value_351)
                            def value_352(capture0, capture1):
                                def invoke(argument2, argument3, argument4, argument5):
                                    return unit_2ba5cc3acfc5.fn_vendor_loader_src_config_entry_ts_t2p_ca_b90fc64ff3(state, capture0, capture1, _Cell(argument2), _Cell(argument3), _Cell(argument4), _Cell(argument5))
                                def clone():
                                    value_353 = capture0.get()
                                    value_354 = _Cell(value_353)
                                    value_355 = capture1.get()
                                    value_356 = _Cell(value_355)
                                    return value_352(value_354, value_356)
                                return _Function(unit_2ba5cc3acfc5.fn_vendor_loader_src_config_entry_ts_t2p_ca_b90fc64ff3, invoke, clone, state._function_code(unit_2ba5cc3acfc5.fn_vendor_loader_src_config_entry_ts_t2p_ca_b90fc64ff3), (state, capture0, capture1,))
                            value_357 = _roots.keep(value_352(value_349, value_351))
                            value_358 = _Cell(value_357)
                            _stmt_stack[-1].append(value_358)
                            value_359 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSourceCallable_69742____9385e20999(state, value_343, value_344, value_345, value_346, value_347, value_358)
                            _stmt_stack[-1].append(value_359)
                            value_360 = _Cell(value_359)
                            _stmt_stack[-1].append(value_360)
                            value_361 = _roots.keep(_Vector([value_360], 1))
                            local_t2p_l578_3cf192e1e4_361 = _roots.bind(_Cell(value_361))
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_363 = _roots.keep(local_t2p_l578_3cf192e1e4_361)
                        value_364 = value_363
                    value_365 = _Cell(value_364)
                    _stmt_stack[-1].append(value_365)
                    value_366 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_338, value_340, value_342, value_365)
                    _stmt_stack[-1].append(value_366)
                    value_367 = value_366
                value_368 = _Cell(value_367)
                _stmt_stack[-1].append(value_368)
                value_369 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_319, value_368)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_370 = local_t2p_l553_2a47907632_21
                value_371 = _Cell(value_370)
                _stmt_stack[-1].append(value_371)
                value_372 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_371)
                _stmt_stack[-1].append(value_372)
                value_373 = _Cell(value_372)
                _stmt_stack[-1].append(value_373)
                value_374 = _Cell("length")
                _stmt_stack[-1].append(value_374)
                value_375 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_373, value_374)
                _stmt_stack[-1].append(value_375)
                value_376 = _Cell(value_375)
                _stmt_stack[-1].append(value_376)
                value_377 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_376)
                value_378 = not (value_377)
                value_379 = value_378
                value_380 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_379,))
                _stmt_stack[-1].append(value_380)
                value_381 = _Cell(value_380)
                _stmt_stack[-1].append(value_381)
                value_382 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_381)
                if value_382:
                    _stmt_stack.append([])
                    try:
                        value_383 = True
                        value_384 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_383,))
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
                value_385 = local_t2p_l554_0f472eb6b2_25
                value_386 = _Cell(value_385)
                _stmt_stack[-1].append(value_386)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_387 = _Cell("Object")
                        _stmt_stack[-1].append(value_387)
                        value_388 = _Cell(True)
                        _stmt_stack[-1].append(value_388)
                        value_389 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_387, value_388)
                        _stmt_stack[-1].append(value_389)
                        local_t2p_l579_5663c96628_389 = value_389
                        _roots.scopes[-1].append(local_t2p_l579_5663c96628_389)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_391 = local_t2p_l579_5663c96628_389
                        value_392 = _Cell(value_391)
                        _stmt_stack[-1].append(value_392)
                        value_393 = "create"
                        value_394 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_393,))
                        _stmt_stack[-1].append(value_394)
                        value_395 = _Cell(value_394)
                        _stmt_stack[-1].append(value_395)
                        value_396 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_392, value_395)
                        _stmt_stack[-1].append(value_396)
                        local_t2p_l580_2e3b90f1e5_396 = value_396
                        _roots.scopes[-1].append(local_t2p_l580_2e3b90f1e5_396)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_398 = local_t2p_l579_5663c96628_389
                        value_399 = _Cell(value_398)
                        _stmt_stack[-1].append(value_399)
                        value_400 = local_t2p_l580_2e3b90f1e5_396
                        value_401 = _Cell(value_400)
                        _stmt_stack[-1].append(value_401)
                        value_402 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_399, value_401)
                        _stmt_stack[-1].append(value_402)
                        local_t2p_l581_a21ccbd132_402 = value_402
                        _roots.scopes[-1].append(local_t2p_l581_a21ccbd132_402)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_404 = local_t2p_l581_a21ccbd132_402
                    value_405 = _Cell(value_404)
                    _stmt_stack[-1].append(value_405)
                    value_406 = local_t2p_l579_5663c96628_389
                    value_407 = _Cell(value_406)
                    _stmt_stack[-1].append(value_407)
                    value_408 = local_t2p_l580_2e3b90f1e5_396
                    value_409 = _Cell(value_408)
                    _stmt_stack[-1].append(value_409)
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_410 = local_t2p_l549_ee579b0f4e_5.get()
                            _stmt_stack[-1].append(value_410)
                            value_411 = _Cell(value_410)
                            _stmt_stack[-1].append(value_411)
                            value_412 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_411)
                            _stmt_stack[-1].append(value_412)
                            value_413 = _Cell(value_412)
                            _stmt_stack[-1].append(value_413)
                            value_414 = _Cell("ctx")
                            _stmt_stack[-1].append(value_414)
                            value_415 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_413, value_414)
                            _stmt_stack[-1].append(value_415)
                            value_416 = _Cell(value_415)
                            _stmt_stack[-1].append(value_416)
                            value_417 = _roots.keep(_Vector([value_416], 1))
                            local_t2p_l582_9d7e92cd4c_417 = _roots.bind(_Cell(value_417))
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_419 = _roots.keep(local_t2p_l582_9d7e92cd4c_417)
                        value_420 = value_419
                    value_421 = _Cell(value_420)
                    _stmt_stack[-1].append(value_421)
                    value_422 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_405, value_407, value_409, value_421)
                    _stmt_stack[-1].append(value_422)
                    value_423 = value_422
                value_424 = _Cell(value_423)
                _stmt_stack[-1].append(value_424)
                value_425 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_386, value_424)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                        value_426 = local_t2p_l554_0f472eb6b2_25
                        value_427 = _Cell(value_426)
                        _stmt_stack[-1].append(value_427)
                        value_428 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_427)
                        _stmt_stack[-1].append(value_428)
                        local_t2p_l583_86a49d153c_428 = value_428
                        _roots.scopes[-1].append(local_t2p_l583_86a49d153c_428)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_430 = state.global_vendor_cordis_src_index_ts_t2p_module_re_27b59e2664.get()
                        _stmt_stack[-1].append(value_430)
                        value_431 = _Cell(value_430)
                        _stmt_stack[-1].append(value_431)
                        value_432 = _Cell("Context")
                        _stmt_stack[-1].append(value_432)
                        value_433 = _Cell("Context")
                        _stmt_stack[-1].append(value_433)
                        value_434 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleReadImp_0de124bd2a(state, value_431, value_432, value_433)
                        _stmt_stack[-1].append(value_434)
                        value_435 = _Cell(value_434)
                        _stmt_stack[-1].append(value_435)
                        value_436 = _Cell("filter")
                        _stmt_stack[-1].append(value_436)
                        value_437 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_435, value_436)
                        _stmt_stack[-1].append(value_437)
                        local_t2p_l584_57f02854f9_437 = value_437
                        _roots.scopes[-1].append(local_t2p_l584_57f02854f9_437)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_439 = _Cell("")
                            _stmt_stack[-1].append(value_439)
                            value_440 = _Cell(1.0)
                            _stmt_stack[-1].append(value_440)
                            value_441 = _Cell("")
                            _stmt_stack[-1].append(value_441)
                            value_442 = _Cell(False)
                            _stmt_stack[-1].append(value_442)
                            value_443 = _Cell(True)
                            _stmt_stack[-1].append(value_443)
                            value_444 = local_t2p_l547_9596fa1b52_0.get()
                            _stmt_stack[-1].append(value_444)
                            value_445 = _Cell(value_444)
                            _stmt_stack[-1].append(value_445)
                            value_446 = local_t2p_l549_ee579b0f4e_5.get()
                            _stmt_stack[-1].append(value_446)
                            value_447 = _Cell(value_446)
                            _stmt_stack[-1].append(value_447)
                            def value_448(capture0, capture1):
                                def invoke(argument2, argument3, argument4, argument5):
                                    return unit_8f2114b967b5.fn_vendor_loader_src_config_entry_ts_t2p_ca_9287c8f11b(state, capture0, capture1, _Cell(argument2), _Cell(argument3), _Cell(argument4), _Cell(argument5))
                                def clone():
                                    value_449 = capture0.get()
                                    value_450 = _Cell(value_449)
                                    value_451 = capture1.get()
                                    value_452 = _Cell(value_451)
                                    return value_448(value_450, value_452)
                                return _Function(unit_8f2114b967b5.fn_vendor_loader_src_config_entry_ts_t2p_ca_9287c8f11b, invoke, clone, state._function_code(unit_8f2114b967b5.fn_vendor_loader_src_config_entry_ts_t2p_ca_9287c8f11b), (state, capture0, capture1,))
                            value_453 = _roots.keep(value_448(value_445, value_447))
                            value_454 = _Cell(value_453)
                            _stmt_stack[-1].append(value_454)
                            value_455 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSourceCallable_69742____9385e20999(state, value_439, value_440, value_441, value_442, value_443, value_454)
                            _stmt_stack[-1].append(value_455)
                            local_t2p_l585_ac66cdd81c_455 = value_455
                            _roots.scopes[-1].append(local_t2p_l585_ac66cdd81c_455)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_457 = local_t2p_l583_86a49d153c_428
                            value_458 = _Cell(value_457)
                            _stmt_stack[-1].append(value_458)
                            value_459 = local_t2p_l584_57f02854f9_437
                            value_460 = _Cell(value_459)
                            _stmt_stack[-1].append(value_460)
                            value_461 = local_t2p_l585_ac66cdd81c_455
                            value_462 = _Cell(value_461)
                            _stmt_stack[-1].append(value_462)
                            value_463 = _Cell(True)
                            _stmt_stack[-1].append(value_463)
                            value_464 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsSetKeyMode_350339____2fb91fc3d3(state, value_458, value_460, value_462, value_463)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_465 = local_t2p_l585_ac66cdd81c_455
                        value_466 = value_465
                    value_467 = _roots.keep(value_466)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_468 = None
                try:
                    try:
                        _stmt_stack.append([])
                        try:
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    value_470 = local_t2p_l549_ee579b0f4e_5.get()
                                    _stmt_stack[-1].append(value_470)
                                    value_471 = _Cell(value_470)
                                    _stmt_stack[-1].append(value_471)
                                    value_472 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_471)
                                    _stmt_stack[-1].append(value_472)
                                    value_473 = _Cell(value_472)
                                    _stmt_stack[-1].append(value_473)
                                    value_474 = _Cell("ctx")
                                    _stmt_stack[-1].append(value_474)
                                    value_475 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_473, value_474)
                                    _stmt_stack[-1].append(value_475)
                                    local_t2p_l586_d888c7611e_475 = value_475
                                    _roots.scopes[-1].append(local_t2p_l586_d888c7611e_475)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_477 = local_t2p_l586_d888c7611e_475
                                    value_478 = _Cell(value_477)
                                    _stmt_stack[-1].append(value_478)
                                    value_479 = "emit"
                                    value_480 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_479,))
                                    _stmt_stack[-1].append(value_480)
                                    value_481 = _Cell(value_480)
                                    _stmt_stack[-1].append(value_481)
                                    value_482 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_478, value_481)
                                    _stmt_stack[-1].append(value_482)
                                    local_t2p_l587_ef53ba7415_482 = value_482
                                    _roots.scopes[-1].append(local_t2p_l587_ef53ba7415_482)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_484 = local_t2p_l586_d888c7611e_475
                                    value_485 = _Cell(value_484)
                                    _stmt_stack[-1].append(value_485)
                                    value_486 = local_t2p_l587_ef53ba7415_482
                                    value_487 = _Cell(value_486)
                                    _stmt_stack[-1].append(value_487)
                                    value_488 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_485, value_487)
                                    _stmt_stack[-1].append(value_488)
                                    local_t2p_l588_bc059e6636_488 = value_488
                                    _roots.scopes[-1].append(local_t2p_l588_bc059e6636_488)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_490 = local_t2p_l588_bc059e6636_488
                                value_491 = _Cell(value_490)
                                _stmt_stack[-1].append(value_491)
                                value_492 = local_t2p_l586_d888c7611e_475
                                value_493 = _Cell(value_492)
                                _stmt_stack[-1].append(value_493)
                                value_494 = local_t2p_l587_ef53ba7415_482
                                value_495 = _Cell(value_494)
                                _stmt_stack[-1].append(value_495)
                                with _roots.heap.scope_context:
                                    _stmt_stack.append([])
                                    try:
                                        value_496 = local_t2p_l554_0f472eb6b2_25
                                        value_497 = _Cell(value_496)
                                        _stmt_stack[-1].append(value_497)
                                        value_498 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_497)
                                        _stmt_stack[-1].append(value_498)
                                        value_499 = _Cell(value_498)
                                        _stmt_stack[-1].append(value_499)
                                        value_500 = "loader/volatile-update"
                                        value_501 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_500,))
                                        _stmt_stack[-1].append(value_501)
                                        value_502 = _Cell(value_501)
                                        _stmt_stack[-1].append(value_502)
                                        value_503 = local_t2p_l553_2a47907632_21
                                        value_504 = _Cell(value_503)
                                        _stmt_stack[-1].append(value_504)
                                        value_505 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_504)
                                        _stmt_stack[-1].append(value_505)
                                        value_506 = _Cell(value_505)
                                        _stmt_stack[-1].append(value_506)
                                        value_507 = _roots.keep(_Vector([value_499, value_502, value_506], 3))
                                        local_t2p_l589_4a5b73129b_507 = _roots.bind(_Cell(value_507))
                                    except (_Return, _Thrown) as _stmt_error:
                                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                            _stmt_stack[-2].append(_stmt_error.value)
                                        raise
                                    finally:
                                        _stmt_stack.pop()
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_509 = _roots.keep(local_t2p_l589_4a5b73129b_507)
                                    value_510 = value_509
                                value_511 = _Cell(value_510)
                                _stmt_stack[-1].append(value_511)
                                value_512 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_491, value_493, value_495, value_511)
                                _stmt_stack[-1].append(value_512)
                                value_513 = value_512
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                    except _Thrown as value_469:
                        if value_469.type_key == "_exception_e18b50ad06c684":
                            with _roots.heap.scope_context:
                                local_t2p_l590_c8a82b8591_513 = _roots.bind(_Cell(value_469.value))
                                _stmt_stack.append([])
                                try:
                                    with _roots.heap.scope_context:
                                        _stmt_stack.append([])
                                        try:
                                            value_515 = local_t2p_l548_ea772ff224_1.get()
                                            _stmt_stack[-1].append(value_515)
                                            value_516 = _Cell(value_515)
                                            _stmt_stack[-1].append(value_516)
                                            value_517 = _Cell("ctx")
                                            _stmt_stack[-1].append(value_517)
                                            value_518 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_516, value_517)
                                            _stmt_stack[-1].append(value_518)
                                            value_519 = _Cell(value_518)
                                            _stmt_stack[-1].append(value_519)
                                            value_520 = _Cell("logger")
                                            _stmt_stack[-1].append(value_520)
                                            value_521 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_519, value_520)
                                            _stmt_stack[-1].append(value_521)
                                            local_t2p_l591_f4ccb114d8_521 = value_521
                                            _roots.scopes[-1].append(local_t2p_l591_f4ccb114d8_521)
                                        except (_Return, _Thrown) as _stmt_error:
                                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                _stmt_stack[-2].append(_stmt_error.value)
                                            raise
                                        finally:
                                            _stmt_stack.pop()
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        _stmt_stack.append([])
                                        try:
                                            value_523 = local_t2p_l591_f4ccb114d8_521
                                            value_524 = _Cell(value_523)
                                            _stmt_stack[-1].append(value_524)
                                            value_525 = "warn"
                                            value_526 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_525,))
                                            _stmt_stack[-1].append(value_526)
                                            value_527 = _Cell(value_526)
                                            _stmt_stack[-1].append(value_527)
                                            value_528 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_524, value_527)
                                            _stmt_stack[-1].append(value_528)
                                            local_t2p_l592_8741627745_528 = value_528
                                            _roots.scopes[-1].append(local_t2p_l592_8741627745_528)
                                        except (_Return, _Thrown) as _stmt_error:
                                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                _stmt_stack[-2].append(_stmt_error.value)
                                            raise
                                        finally:
                                            _stmt_stack.pop()
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        _stmt_stack.append([])
                                        try:
                                            value_530 = local_t2p_l591_f4ccb114d8_521
                                            value_531 = _Cell(value_530)
                                            _stmt_stack[-1].append(value_531)
                                            value_532 = local_t2p_l592_8741627745_528
                                            value_533 = _Cell(value_532)
                                            _stmt_stack[-1].append(value_533)
                                            value_534 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_531, value_533)
                                            _stmt_stack[-1].append(value_534)
                                            local_t2p_l593_49880a0aff_534 = value_534
                                            _roots.scopes[-1].append(local_t2p_l593_49880a0aff_534)
                                        except (_Return, _Thrown) as _stmt_error:
                                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                _stmt_stack[-2].append(_stmt_error.value)
                                            raise
                                        finally:
                                            _stmt_stack.pop()
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        value_536 = local_t2p_l593_49880a0aff_534
                                        value_537 = _Cell(value_536)
                                        _stmt_stack[-1].append(value_537)
                                        value_538 = local_t2p_l591_f4ccb114d8_521
                                        value_539 = _Cell(value_538)
                                        _stmt_stack[-1].append(value_539)
                                        value_540 = local_t2p_l592_8741627745_528
                                        value_541 = _Cell(value_540)
                                        _stmt_stack[-1].append(value_541)
                                        def value_542():
                                            with _roots.heap.scope_context:
                                                try:
                                                    value_543 = local_t2p_l590_c8a82b8591_513.get()
                                                    value_544 = _Cell(value_543)
                                                    value_545 = _Vector([value_544], 1)
                                                    local_t2p_l594_2eb9e74e20_545 = _roots.bind(_Cell(value_545))
                                                finally:
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                                value_547 = _roots.keep(local_t2p_l594_2eb9e74e20_545)
                                                value_548 = value_547
                                            return value_548
                                        value_549 = _roots.keep(value_542())
                                        value_550 = _Cell(value_549)
                                        _stmt_stack[-1].append(value_550)
                                        value_551 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_537, value_539, value_541, value_550)
                                        _stmt_stack[-1].append(value_551)
                                        value_552 = value_551
                                except (_Return, _Thrown) as _stmt_error:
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
                except BaseException as value_469:
                    value_468 = value_469
                if not isinstance(value_468, (_Exit, _Abort)):
                    try:
                        with _Unwinding(state, value_468):
                            pass
                    except BaseException as value_469:
                        value_468 = value_469
                if value_468 is not None:
                    raise value_468
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_553 = True
                value_554 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_553,))
                _stmt_stack[-1].append(value_554)
                raise _Return(value_554)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_555 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_555)
                raise _Return(value_555)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_vendor_loader_src_config_entry_ts_t2p_fn_b659c9b62c = False
def fn_vendor_loader_src_config_entry_ts_t2p_fn_b659c9b62c(state, local_t2p_l626_61cc1c48af_0, local_t2p_l627_ec02110cf1_1, local_t2p_l628_7e537a3793_2, local_t2p_l629_84820646ce_3, local_t2p_l630_3cf3c6f06c_4):
    "Generated function: fn_vendor_loader_src_config_entry_ts_t2p_fn_b659c9b62c"
    global _linked_fn_vendor_loader_src_config_entry_ts_t2p_fn_b659c9b62c, unit_3d0c4d3b503e, unit_5f1acd6a945c, unit_8708833b1cd3, unit_8bbb157562b1, unit_a3f5c78ce292, unit_ac73ed8aef22, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f3e69b8f1871
    if not _linked_fn_vendor_loader_src_config_entry_ts_t2p_fn_b659c9b62c:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from harness._translated.units.vendor.cordis.src import index_f603e153a4 as unit_8708833b1cd3
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_vendor_loader_src_config_entry_ts_t2p_fn_b659c9b62c = True
    with state._heap.frame(state, (local_t2p_l626_61cc1c48af_0, local_t2p_l627_ec02110cf1_1, local_t2p_l628_7e537a3793_2, local_t2p_l629_84820646ce_3, local_t2p_l630_3cf3c6f06c_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_6 = local_t2p_l630_3cf3c6f06c_4.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsDestructurable_395932___4a7d06e0ff(state, value_7)
                _stmt_stack[-1].append(value_8)
                local_t2p_l631_a651988f89_8 = value_8
                _roots.scopes[-1].append(local_t2p_l631_a651988f89_8)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_10 = local_t2p_l631_a651988f89_8
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell("message")
                _stmt_stack[-1].append(value_12)
                value_13 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_11, value_12)
                _stmt_stack[-1].append(value_13)
                local_t2p_l632_8be0073996_13 = value_13
                _roots.scopes[-1].append(local_t2p_l632_8be0073996_13)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_15 = local_t2p_l631_a651988f89_8
                value_16 = _Cell(value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell("path")
                _stmt_stack[-1].append(value_17)
                value_18 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_16, value_17)
                _stmt_stack[-1].append(value_18)
                local_t2p_l633_e0a42c7c9f_18 = value_18
                _roots.scopes[-1].append(local_t2p_l633_e0a42c7c9f_18)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                        value_20 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsObjectNew_20922____a57459e7b5(state)
                        _stmt_stack[-1].append(value_20)
                        local_t2p_l634_a026369f9e_20 = value_20
                        _roots.scopes[-1].append(local_t2p_l634_a026369f9e_20)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_22 = local_t2p_l634_a026369f9e_20
                        value_23 = _Cell(value_22)
                        _stmt_stack[-1].append(value_23)
                        value_24 = _Cell("message")
                        _stmt_stack[-1].append(value_24)
                        value_25 = local_t2p_l632_8be0073996_13
                        value_26 = _Cell(value_25)
                        _stmt_stack[-1].append(value_26)
                        value_27 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_23, value_24, value_26)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_28 = local_t2p_l634_a026369f9e_20
                        value_29 = _Cell(value_28)
                        _stmt_stack[-1].append(value_29)
                        value_30 = _Cell("path")
                        _stmt_stack[-1].append(value_30)
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                value_31 = state.global_vendor_cordis_src_index_ts_t2p_module_re_27b59e2664.get()
                                _stmt_stack[-1].append(value_31)
                                value_32 = _Cell(value_31)
                                _stmt_stack[-1].append(value_32)
                                value_33 = _Cell("ValidationError")
                                _stmt_stack[-1].append(value_33)
                                value_34 = _Cell("ValidationError")
                                _stmt_stack[-1].append(value_34)
                                value_35 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleReadImp_0de124bd2a(state, value_32, value_33, value_34)
                                _stmt_stack[-1].append(value_35)
                                local_t2p_l635_82f0ee5a18_35 = value_35
                                _roots.scopes[-1].append(local_t2p_l635_82f0ee5a18_35)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_37 = local_t2p_l635_82f0ee5a18_35
                                value_38 = _Cell(value_37)
                                _stmt_stack[-1].append(value_38)
                                value_39 = "normalizePath"
                                value_40 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_39,))
                                _stmt_stack[-1].append(value_40)
                                value_41 = _Cell(value_40)
                                _stmt_stack[-1].append(value_41)
                                value_42 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_38, value_41)
                                _stmt_stack[-1].append(value_42)
                                local_t2p_l636_6650c94c34_42 = value_42
                                _roots.scopes[-1].append(local_t2p_l636_6650c94c34_42)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_44 = local_t2p_l635_82f0ee5a18_35
                                value_45 = _Cell(value_44)
                                _stmt_stack[-1].append(value_45)
                                value_46 = local_t2p_l636_6650c94c34_42
                                value_47 = _Cell(value_46)
                                _stmt_stack[-1].append(value_47)
                                value_48 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_45, value_47)
                                _stmt_stack[-1].append(value_48)
                                local_t2p_l637_47b830c661_48 = value_48
                                _roots.scopes[-1].append(local_t2p_l637_47b830c661_48)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_50 = local_t2p_l637_47b830c661_48
                            value_51 = _Cell(value_50)
                            _stmt_stack[-1].append(value_51)
                            value_52 = local_t2p_l635_82f0ee5a18_35
                            value_53 = _Cell(value_52)
                            _stmt_stack[-1].append(value_53)
                            value_54 = local_t2p_l636_6650c94c34_42
                            value_55 = _Cell(value_54)
                            _stmt_stack[-1].append(value_55)
                            with _roots.heap.scope_context:
                                try:
                                    value_56 = local_t2p_l633_e0a42c7c9f_18
                                    value_57 = _Cell(value_56)
                                    value_58 = _Vector([value_57], 1)
                                    local_t2p_l638_6444e06f1d_58 = _roots.bind(_Cell(value_58))
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_60 = _roots.keep(local_t2p_l638_6444e06f1d_58)
                                value_61 = value_60
                            value_62 = _Cell(value_61)
                            _stmt_stack[-1].append(value_62)
                            value_63 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_51, value_53, value_55, value_62)
                            _stmt_stack[-1].append(value_63)
                            value_64 = value_63
                        value_65 = _Cell(value_64)
                        _stmt_stack[-1].append(value_65)
                        value_66 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_29, value_30, value_65)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_67 = local_t2p_l634_a026369f9e_20
                    value_68 = value_67
                _roots.operands[0].append(value_68)
                return value_68
            except (_Return, _Thrown) as _stmt_error:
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
