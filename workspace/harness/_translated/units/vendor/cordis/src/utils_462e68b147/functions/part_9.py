# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from harness._translated._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from harness._translated import _values as _storage
_linked_fn_vendor_cordis_src_utils_ts_handleError_9_130c06fea6 = False
def fn_vendor_cordis_src_utils_ts_handleError_9_130c06fea6(state, local_t2p_l169_cfb1510321_0, local_t2p_l170_ee05324780_1, local_t2p_l171_a234491217_2, local_t2p_l172_329f1406cf_3, local_t2p_l173_06567c6827_4, local_t2p_l174_40543aba3e_5):
    "Generated function: fn_vendor_cordis_src_utils_ts_handleError_9_130c06fea6"
    global _linked_fn_vendor_cordis_src_utils_ts_handleError_9_130c06fea6, unit_4d89f1d7a209, unit_51fda80c043a, unit_73e301235121, unit_978244ecfe9e, unit_9cf40e83cb9a, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac73ed8aef22, unit_c5fed1039dd5, unit_d79bc5f7d0bd, unit_de618a50001c, unit_eb829ee37b31, unit_f27a6b9cd6f7, unit_fa6768f26563
    if not _linked_fn_vendor_cordis_src_utils_ts_handleError_9_130c06fea6:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_vendor_cordis_src_utils_ts_handleError_9_130c06fea6 = True
    with state._heap.frame(state, (local_t2p_l169_cfb1510321_0, local_t2p_l170_ee05324780_1, local_t2p_l171_a234491217_2, local_t2p_l172_329f1406cf_3, local_t2p_l173_06567c6827_4, local_t2p_l174_40543aba3e_5,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_7 = _Cell("innerLines")
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(False)
                _stmt_stack[-1].append(value_8)
                value_9 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_7, value_8)
                _stmt_stack[-1].append(value_9)
                local_t2p_l175_9a4619eb6b_9 = value_9
                _roots.scopes[-1].append(local_t2p_l175_9a4619eb6b_9)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_11 = _Cell("lines")
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(False)
                _stmt_stack[-1].append(value_12)
                value_13 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_11, value_12)
                _stmt_stack[-1].append(value_13)
                local_t2p_l176_e12fe5541c_13 = value_13
                _roots.scopes[-1].append(local_t2p_l176_e12fe5541c_13)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_15 = _Cell("index")
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(True)
                _stmt_stack[-1].append(value_16)
                value_17 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_15, value_16)
                _stmt_stack[-1].append(value_17)
                local_t2p_l177_6943ff4e80_17 = value_17
                _roots.scopes[-1].append(local_t2p_l177_6943ff4e80_17)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_19 = local_t2p_l175_9a4619eb6b_9
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_21 = local_t2p_l172_329f1406cf_3.get()
                        _stmt_stack[-1].append(value_21)
                        value_22 = _Cell(value_21)
                        _stmt_stack[-1].append(value_22)
                        value_23 = _Cell("error")
                        _stmt_stack[-1].append(value_23)
                        value_24 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsGet_39012____fd669cfbf1(state, value_22, value_23)
                        _stmt_stack[-1].append(value_24)
                        value_25 = _Cell(value_24)
                        _stmt_stack[-1].append(value_25)
                        value_26 = _Cell("stack")
                        _stmt_stack[-1].append(value_26)
                        value_27 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsGet_39012____fd669cfbf1(state, value_25, value_26)
                        _stmt_stack[-1].append(value_27)
                        local_t2p_l178_3fae759af4_27 = value_27
                        _roots.scopes[-1].append(local_t2p_l178_3fae759af4_27)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_29 = local_t2p_l178_3fae759af4_27
                        value_30 = _Cell(value_29)
                        _stmt_stack[-1].append(value_30)
                        value_31 = "split"
                        value_32 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_31,))
                        _stmt_stack[-1].append(value_32)
                        value_33 = _Cell(value_32)
                        _stmt_stack[-1].append(value_33)
                        value_34 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsPreparePropertyKey_1256_2959aa86f3(state, value_30, value_33)
                        _stmt_stack[-1].append(value_34)
                        local_t2p_l179_3f91bb9e57_34 = value_34
                        _roots.scopes[-1].append(local_t2p_l179_3f91bb9e57_34)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_36 = local_t2p_l178_3fae759af4_27
                        value_37 = _Cell(value_36)
                        _stmt_stack[-1].append(value_37)
                        value_38 = local_t2p_l179_3f91bb9e57_34
                        value_39 = _Cell(value_38)
                        _stmt_stack[-1].append(value_39)
                        value_40 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsGetProperty_39229____052027f0e0(state, value_37, value_39)
                        _stmt_stack[-1].append(value_40)
                        local_t2p_l180_1b5db7117d_40 = value_40
                        _roots.scopes[-1].append(local_t2p_l180_1b5db7117d_40)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_42 = local_t2p_l180_1b5db7117d_40
                    value_43 = _Cell(value_42)
                    _stmt_stack[-1].append(value_43)
                    value_44 = local_t2p_l178_3fae759af4_27
                    value_45 = _Cell(value_44)
                    _stmt_stack[-1].append(value_45)
                    value_46 = local_t2p_l179_3f91bb9e57_34
                    value_47 = _Cell(value_46)
                    _stmt_stack[-1].append(value_47)
                    with _roots.heap.scope_context:
                        try:
                            value_48 = "\n"
                            value_49 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_48,))
                            value_50 = _Cell(value_49)
                            value_51 = _Vector([value_50], 1)
                            local_t2p_l181_d33c509333_51 = _roots.bind(_Cell(value_51))
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_53 = _roots.keep(local_t2p_l181_d33c509333_51)
                        value_54 = value_53
                    value_55 = _Cell(value_54)
                    _stmt_stack[-1].append(value_55)
                    value_56 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsCallPropertyMember_1296_e1a53335a3(state, value_43, value_45, value_47, value_55)
                    _stmt_stack[-1].append(value_56)
                    value_57 = value_56
                value_58 = _Cell(value_57)
                _stmt_stack[-1].append(value_58)
                value_59 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_20, value_58)
            except (_Return, _Thrown) as _stmt_error:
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
                        value_60 = local_t2p_l173_06567c6827_4.get()
                        local_t2p_l182_cadb927072_60 = value_60
                        _roots.scopes[-1].append(local_t2p_l182_cadb927072_60)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_62 = local_t2p_l182_cadb927072_60
                    value_63 = value_62.tag
                    value_64 = value_63 == 0
                    value_65 = value_64
                    if not value_64:
                        value_66 = local_t2p_l182_cadb927072_60
                        value_67 = value_66.tag
                        value_68 = value_67 == 1
                        value_65 = value_68
                    if value_65:
                        value_70 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                        _stmt_stack[-1].append(value_70)
                        value_69 = value_70
                    else:
                        value_71 = local_t2p_l182_cadb927072_60
                        value_72 = _Cell(value_71)
                        _stmt_stack[-1].append(value_72)
                        value_73 = _Cell("stack")
                        _stmt_stack[-1].append(value_73)
                        value_74 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsGet_39012____fd669cfbf1(state, value_72, value_73)
                        _stmt_stack[-1].append(value_74)
                        value_69 = value_74
                    value_75 = _roots.keep(value_69)
                value_76 = _Cell(value_75)
                _stmt_stack[-1].append(value_76)
                value_77 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsTypeof_132111____8a12ae327f(state, value_76)
                value_78 = value_77
                value_79 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_78,))
                _stmt_stack[-1].append(value_79)
                value_80 = _Cell(value_79)
                _stmt_stack[-1].append(value_80)
                value_81 = "string"
                value_82 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_81,))
                _stmt_stack[-1].append(value_82)
                value_83 = _Cell(value_82)
                _stmt_stack[-1].append(value_83)
                value_84 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsStrictEqual_116566____0f31831115(state, value_80, value_83)
                value_85 = not (value_84)
                value_86 = value_85
                value_87 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_86,))
                _stmt_stack[-1].append(value_87)
                value_88 = _Cell(value_87)
                _stmt_stack[-1].append(value_88)
                value_89 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_133328____bd14c9e5fd(state, value_88)
                if value_89:
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_90 = _Cell("outerError")
                            _stmt_stack[-1].append(value_90)
                            value_91 = _Cell(False)
                            _stmt_stack[-1].append(value_91)
                            value_92 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_90, value_91)
                            _stmt_stack[-1].append(value_92)
                            local_t2p_l183_c8ce4b4dfb_92 = value_92
                            _roots.scopes[-1].append(local_t2p_l183_c8ce4b4dfb_92)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_94 = _Cell("lines")
                            _stmt_stack[-1].append(value_94)
                            value_95 = _Cell(False)
                            _stmt_stack[-1].append(value_95)
                            value_96 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_94, value_95)
                            _stmt_stack[-1].append(value_96)
                            local_t2p_l184_b59a86a168_96 = _roots.bind(_Cell(value_96))
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_98 = local_t2p_l183_c8ce4b4dfb_92
                            value_99 = _Cell(value_98)
                            _stmt_stack[-1].append(value_99)
                            value_100 = _Cell("Error")
                            _stmt_stack[-1].append(value_100)
                            value_101 = _Cell(True)
                            _stmt_stack[-1].append(value_101)
                            value_102 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_100, value_101)
                            _stmt_stack[-1].append(value_102)
                            value_103 = _Cell(value_102)
                            _stmt_stack[-1].append(value_103)
                            with _roots.heap.scope_context:
                                try:
                                    value_104 = local_t2p_l173_06567c6827_4.get()
                                    value_105 = _Cell(value_104)
                                    value_106 = _Vector([value_105], 1)
                                    local_t2p_l185_cf50a3ed13_106 = _roots.bind(_Cell(value_106))
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_108 = _roots.keep(local_t2p_l185_cf50a3ed13_106)
                                value_109 = value_108
                            value_110 = _Cell(value_109)
                            _stmt_stack[-1].append(value_110)
                            value_111 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsConstruct_92536____eb569546dd(state, value_103, value_110)
                            _stmt_stack[-1].append(value_111)
                            value_112 = _Cell(value_111)
                            _stmt_stack[-1].append(value_112)
                            value_113 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_99, value_112)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_114 = local_t2p_l184_b59a86a168_96.get()
                            _stmt_stack[-1].append(value_114)
                            value_115 = _Cell(value_114)
                            _stmt_stack[-1].append(value_115)
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    value_116 = local_t2p_l183_c8ce4b4dfb_92
                                    value_117 = _Cell(value_116)
                                    _stmt_stack[-1].append(value_117)
                                    value_118 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_117)
                                    _stmt_stack[-1].append(value_118)
                                    value_119 = _Cell(value_118)
                                    _stmt_stack[-1].append(value_119)
                                    value_120 = _Cell("stack")
                                    _stmt_stack[-1].append(value_120)
                                    value_121 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsGet_39012____fd669cfbf1(state, value_119, value_120)
                                    _stmt_stack[-1].append(value_121)
                                    local_t2p_l186_9ff616a9ae_121 = value_121
                                    _roots.scopes[-1].append(local_t2p_l186_9ff616a9ae_121)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_123 = local_t2p_l186_9ff616a9ae_121
                                    value_124 = _Cell(value_123)
                                    _stmt_stack[-1].append(value_124)
                                    value_125 = "split"
                                    value_126 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_125,))
                                    _stmt_stack[-1].append(value_126)
                                    value_127 = _Cell(value_126)
                                    _stmt_stack[-1].append(value_127)
                                    value_128 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsPreparePropertyKey_1256_2959aa86f3(state, value_124, value_127)
                                    _stmt_stack[-1].append(value_128)
                                    local_t2p_l187_a8ac76b31e_128 = value_128
                                    _roots.scopes[-1].append(local_t2p_l187_a8ac76b31e_128)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_130 = local_t2p_l186_9ff616a9ae_121
                                    value_131 = _Cell(value_130)
                                    _stmt_stack[-1].append(value_131)
                                    value_132 = local_t2p_l187_a8ac76b31e_128
                                    value_133 = _Cell(value_132)
                                    _stmt_stack[-1].append(value_133)
                                    value_134 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsGetProperty_39229____052027f0e0(state, value_131, value_133)
                                    _stmt_stack[-1].append(value_134)
                                    local_t2p_l188_42f5e9db0d_134 = value_134
                                    _roots.scopes[-1].append(local_t2p_l188_42f5e9db0d_134)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_136 = local_t2p_l188_42f5e9db0d_134
                                value_137 = _Cell(value_136)
                                _stmt_stack[-1].append(value_137)
                                value_138 = local_t2p_l186_9ff616a9ae_121
                                value_139 = _Cell(value_138)
                                _stmt_stack[-1].append(value_139)
                                value_140 = local_t2p_l187_a8ac76b31e_128
                                value_141 = _Cell(value_140)
                                _stmt_stack[-1].append(value_141)
                                with _roots.heap.scope_context:
                                    try:
                                        value_142 = "\n"
                                        value_143 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_142,))
                                        value_144 = _Cell(value_143)
                                        value_145 = _Vector([value_144], 1)
                                        local_t2p_l189_8a5c294126_145 = _roots.bind(_Cell(value_145))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_147 = _roots.keep(local_t2p_l189_8a5c294126_145)
                                    value_148 = value_147
                                value_149 = _Cell(value_148)
                                _stmt_stack[-1].append(value_149)
                                value_150 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsCallPropertyMember_1296_e1a53335a3(state, value_137, value_139, value_141, value_149)
                                _stmt_stack[-1].append(value_150)
                                value_151 = value_150
                            value_152 = _Cell(value_151)
                            _stmt_stack[-1].append(value_152)
                            value_153 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_115, value_152)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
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
                                    value_154 = local_t2p_l184_b59a86a168_96.get()
                                    _stmt_stack[-1].append(value_154)
                                    value_155 = _Cell(value_154)
                                    _stmt_stack[-1].append(value_155)
                                    value_156 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_155)
                                    _stmt_stack[-1].append(value_156)
                                    local_t2p_l190_f685e4f0ec_156 = value_156
                                    _roots.scopes[-1].append(local_t2p_l190_f685e4f0ec_156)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_158 = local_t2p_l190_f685e4f0ec_156
                                    value_159 = _Cell(value_158)
                                    _stmt_stack[-1].append(value_159)
                                    value_160 = "splice"
                                    value_161 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_160,))
                                    _stmt_stack[-1].append(value_161)
                                    value_162 = _Cell(value_161)
                                    _stmt_stack[-1].append(value_162)
                                    value_163 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsPreparePropertyKey_1256_2959aa86f3(state, value_159, value_162)
                                    _stmt_stack[-1].append(value_163)
                                    local_t2p_l191_cb775d94fb_163 = value_163
                                    _roots.scopes[-1].append(local_t2p_l191_cb775d94fb_163)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_165 = local_t2p_l190_f685e4f0ec_156
                                    value_166 = _Cell(value_165)
                                    _stmt_stack[-1].append(value_166)
                                    value_167 = local_t2p_l191_cb775d94fb_163
                                    value_168 = _Cell(value_167)
                                    _stmt_stack[-1].append(value_168)
                                    value_169 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsGetProperty_39229____052027f0e0(state, value_166, value_168)
                                    _stmt_stack[-1].append(value_169)
                                    local_t2p_l192_b4c235048b_169 = value_169
                                    _roots.scopes[-1].append(local_t2p_l192_b4c235048b_169)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_171 = local_t2p_l192_b4c235048b_169
                                value_172 = _Cell(value_171)
                                _stmt_stack[-1].append(value_172)
                                value_173 = local_t2p_l190_f685e4f0ec_156
                                value_174 = _Cell(value_173)
                                _stmt_stack[-1].append(value_174)
                                value_175 = local_t2p_l191_cb775d94fb_163
                                value_176 = _Cell(value_175)
                                _stmt_stack[-1].append(value_176)
                                with _roots.heap.scope_context:
                                    try:
                                        value_177 = _Vector([], 0)
                                        local_t2p_l193_447a231ebb_177 = _roots.bind(_Cell(value_177))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    _stmt_stack.append([])
                                    try:
                                        value_179 = local_t2p_l193_447a231ebb_177.get()
                                        _stmt_stack[-1].append(value_179)
                                        value_180 = 1.0
                                        value_181 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_180,))
                                        _stmt_stack[-1].append(value_181)
                                        value_182 = value_179.capacity
                                        try:
                                            value_179.cells.append(_Cell(value_181))
                                            value_183 = len(value_179.cells)
                                            value_179.capacity = value_182 if value_183 <= value_182 else max(value_183, max(1, value_182 * 2))
                                            if value_179.capacity != value_182:
                                                value_179.owner = object()
                                        except (MemoryError, OverflowError):
                                            raise PortableFault(1, None)
                                    except (_Return, _Thrown) as _stmt_error:
                                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                            _stmt_stack[-2].append(_stmt_error.value)
                                        raise
                                    finally:
                                        _stmt_stack.pop()
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    _stmt_stack.append([])
                                    try:
                                        value_184 = local_t2p_l193_447a231ebb_177.get()
                                        _stmt_stack[-1].append(value_184)
                                        value_185 = _Cell("Infinity")
                                        _stmt_stack[-1].append(value_185)
                                        value_186 = _Cell(True)
                                        _stmt_stack[-1].append(value_186)
                                        value_187 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_185, value_186)
                                        _stmt_stack[-1].append(value_187)
                                        value_188 = value_184.capacity
                                        try:
                                            value_184.cells.append(_Cell(value_187))
                                            value_189 = len(value_184.cells)
                                            value_184.capacity = value_188 if value_189 <= value_188 else max(value_189, max(1, value_188 * 2))
                                            if value_184.capacity != value_188:
                                                value_184.owner = object()
                                        except (MemoryError, OverflowError):
                                            raise PortableFault(1, None)
                                    except (_Return, _Thrown) as _stmt_error:
                                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                            _stmt_stack[-2].append(_stmt_error.value)
                                        raise
                                    finally:
                                        _stmt_stack.pop()
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    _stmt_stack.append([])
                                    try:
                                        value_190 = _roots.keep(local_t2p_l193_447a231ebb_177)
                                        value_191 = _Cell(value_190)
                                        _stmt_stack[-1].append(value_191)
                                        value_192 = local_t2p_l174_40543aba3e_5.get()
                                        _stmt_stack[-1].append(value_192)
                                        value_193 = _Cell(value_192)
                                        _stmt_stack[-1].append(value_193)
                                        value_194 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                        _stmt_stack[-1].append(value_194)
                                        value_195 = _Cell(value_194)
                                        _stmt_stack[-1].append(value_195)
                                        def value_196():
                                            with _roots.heap.scope_context:
                                                try:
                                                    value_197 = _Vector([], 0)
                                                    local_t2p_l194_cfeac37c04_197 = _roots.bind(_Cell(value_197))
                                                finally:
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                                value_199 = _roots.keep(local_t2p_l194_cfeac37c04_197)
                                                value_200 = value_199
                                            return value_200
                                        value_201 = _roots.keep(value_196())
                                        value_202 = _Cell(value_201)
                                        _stmt_stack[-1].append(value_202)
                                        value_203 = _Cell("getOuterStack")
                                        _stmt_stack[-1].append(value_203)
                                        value_204 = _Cell(True)
                                        _stmt_stack[-1].append(value_204)
                                        value_205 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsCallSource_90212____7ac7db4136(state, value_193, value_195, value_202, value_203, value_204)
                                        _stmt_stack[-1].append(value_205)
                                        value_206 = _Cell(value_205)
                                        _stmt_stack[-1].append(value_206)
                                        value_207 = unit_73e301235121.fn_t2p_rt_core_ts_jsSpreadInto_287229____f4274b8655(state, value_191, value_206)
                                    except (_Return, _Thrown) as _stmt_error:
                                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                            _stmt_stack[-2].append(_stmt_error.value)
                                        raise
                                    finally:
                                        _stmt_stack.pop()
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_208 = _roots.keep(local_t2p_l193_447a231ebb_177)
                                    value_209 = value_208
                                value_210 = _Cell(value_209)
                                _stmt_stack[-1].append(value_210)
                                value_211 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsCallPropertyMember_1296_e1a53335a3(state, value_172, value_174, value_176, value_210)
                                _stmt_stack[-1].append(value_211)
                                value_212 = value_211
                        except (_Return, _Thrown) as _stmt_error:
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
                                    value_213 = local_t2p_l183_c8ce4b4dfb_92
                                    value_214 = _Cell(value_213)
                                    _stmt_stack[-1].append(value_214)
                                    value_215 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_214)
                                    _stmt_stack[-1].append(value_215)
                                    local_t2p_l195_c327a541d6_215 = value_215
                                    _roots.scopes[-1].append(local_t2p_l195_c327a541d6_215)
                                except (_Return, _Thrown) as _stmt_error:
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
                                    value_217 = "stack"
                                    value_218 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_217,))
                                    local_t2p_l196_c7afb23433_218 = value_218
                                    _roots.scopes[-1].append(local_t2p_l196_c7afb23433_218)
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                with _roots.heap.scope_context:
                                    with _roots.heap.statement_context:
                                        def value_220():
                                            with _roots.heap.scope_context:
                                                _stmt_stack.append([])
                                                try:
                                                    value_221 = local_t2p_l184_b59a86a168_96.get()
                                                    _stmt_stack[-1].append(value_221)
                                                    value_222 = _Cell(value_221)
                                                    _stmt_stack[-1].append(value_222)
                                                    value_223 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_222)
                                                    _stmt_stack[-1].append(value_223)
                                                    local_t2p_l197_205f8a75d2_223 = value_223
                                                    _roots.scopes[-1].append(local_t2p_l197_205f8a75d2_223)
                                                except (_Return, _Thrown) as _stmt_error:
                                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                        _stmt_stack[-2].append(_stmt_error.value)
                                                    raise
                                                finally:
                                                    _stmt_stack.pop()
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                                _stmt_stack.append([])
                                                try:
                                                    value_225 = local_t2p_l197_205f8a75d2_223
                                                    value_226 = _Cell(value_225)
                                                    _stmt_stack[-1].append(value_226)
                                                    value_227 = "join"
                                                    value_228 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_227,))
                                                    _stmt_stack[-1].append(value_228)
                                                    value_229 = _Cell(value_228)
                                                    _stmt_stack[-1].append(value_229)
                                                    value_230 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsPreparePropertyKey_1256_2959aa86f3(state, value_226, value_229)
                                                    _stmt_stack[-1].append(value_230)
                                                    local_t2p_l198_da5bf2b888_230 = value_230
                                                    _roots.scopes[-1].append(local_t2p_l198_da5bf2b888_230)
                                                except (_Return, _Thrown) as _stmt_error:
                                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                        _stmt_stack[-2].append(_stmt_error.value)
                                                    raise
                                                finally:
                                                    _stmt_stack.pop()
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                                _stmt_stack.append([])
                                                try:
                                                    value_232 = local_t2p_l197_205f8a75d2_223
                                                    value_233 = _Cell(value_232)
                                                    _stmt_stack[-1].append(value_233)
                                                    value_234 = local_t2p_l198_da5bf2b888_230
                                                    value_235 = _Cell(value_234)
                                                    _stmt_stack[-1].append(value_235)
                                                    value_236 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsGetProperty_39229____052027f0e0(state, value_233, value_235)
                                                    _stmt_stack[-1].append(value_236)
                                                    local_t2p_l199_7c77063e68_236 = value_236
                                                    _roots.scopes[-1].append(local_t2p_l199_7c77063e68_236)
                                                except (_Return, _Thrown) as _stmt_error:
                                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                        _stmt_stack[-2].append(_stmt_error.value)
                                                    raise
                                                finally:
                                                    _stmt_stack.pop()
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                                value_238 = local_t2p_l199_7c77063e68_236
                                                value_239 = _Cell(value_238)
                                                _stmt_stack[-1].append(value_239)
                                                value_240 = local_t2p_l197_205f8a75d2_223
                                                value_241 = _Cell(value_240)
                                                _stmt_stack[-1].append(value_241)
                                                value_242 = local_t2p_l198_da5bf2b888_230
                                                value_243 = _Cell(value_242)
                                                _stmt_stack[-1].append(value_243)
                                                with _roots.heap.scope_context:
                                                    try:
                                                        value_244 = "\n"
                                                        value_245 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_244,))
                                                        value_246 = _Cell(value_245)
                                                        value_247 = _Vector([value_246], 1)
                                                        local_t2p_l200_41909c15b8_247 = _roots.bind(_Cell(value_247))
                                                    finally:
                                                        if _stmt_heap.tables:
                                                            _stmt_heap.work += 1
                                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                _stmt_heap.collect()
                                                    value_249 = _roots.keep(local_t2p_l200_41909c15b8_247)
                                                    value_250 = value_249
                                                value_251 = _Cell(value_250)
                                                _stmt_stack[-1].append(value_251)
                                                value_252 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsCallPropertyMember_1296_e1a53335a3(state, value_239, value_241, value_243, value_251)
                                                _stmt_stack[-1].append(value_252)
                                                value_253 = value_252
                                            return value_253
                                        value_254 = _roots.keep(value_220())
                                        local_t2p_l201_6cec617665_254 = value_254
                                        _roots.scopes[-1].append(local_t2p_l201_6cec617665_254)
                                    _stmt_stack.append([])
                                    try:
                                        value_256 = local_t2p_l195_c327a541d6_215
                                        value_257 = _Cell(value_256)
                                        _stmt_stack[-1].append(value_257)
                                        value_258 = local_t2p_l196_c7afb23433_218
                                        value_259 = _Cell(value_258)
                                        _stmt_stack[-1].append(value_259)
                                        value_260 = local_t2p_l201_6cec617665_254
                                        value_261 = _Cell(value_260)
                                        _stmt_stack[-1].append(value_261)
                                        value_262 = _Cell(True)
                                        _stmt_stack[-1].append(value_262)
                                        value_263 = unit_de618a50001c.fn_t2p_rt_core_ts_jsSetKeyMode_348268____62982283cd(state, value_257, value_259, value_261, value_262)
                                    except (_Return, _Thrown) as _stmt_error:
                                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                            _stmt_stack[-2].append(_stmt_error.value)
                                        raise
                                    finally:
                                        _stmt_stack.pop()
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_264 = local_t2p_l201_6cec617665_254
                                    value_265 = value_264
                                value_266 = _roots.keep(value_265)
                        _stmt_stack.append([])
                        try:
                            value_267 = local_t2p_l183_c8ce4b4dfb_92
                            value_268 = _Cell(value_267)
                            _stmt_stack[-1].append(value_268)
                            value_269 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_268)
                            _stmt_stack[-1].append(value_269)
                            raise _Thrown("_exception_e18b50ad06c684", value_269, True)
                        except (_Return, _Thrown) as _stmt_error:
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
            _stmt_stack.append([])
            try:
                value_270 = local_t2p_l176_e12fe5541c_13
                value_271 = _Cell(value_270)
                _stmt_stack[-1].append(value_271)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_272 = local_t2p_l173_06567c6827_4.get()
                        _stmt_stack[-1].append(value_272)
                        value_273 = _Cell(value_272)
                        _stmt_stack[-1].append(value_273)
                        value_274 = _Cell("stack")
                        _stmt_stack[-1].append(value_274)
                        value_275 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsGet_39012____fd669cfbf1(state, value_273, value_274)
                        _stmt_stack[-1].append(value_275)
                        local_t2p_l202_29620d5fd4_275 = value_275
                        _roots.scopes[-1].append(local_t2p_l202_29620d5fd4_275)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_277 = local_t2p_l202_29620d5fd4_275
                        value_278 = _Cell(value_277)
                        _stmt_stack[-1].append(value_278)
                        value_279 = "split"
                        value_280 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_279,))
                        _stmt_stack[-1].append(value_280)
                        value_281 = _Cell(value_280)
                        _stmt_stack[-1].append(value_281)
                        value_282 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsPreparePropertyKey_1256_2959aa86f3(state, value_278, value_281)
                        _stmt_stack[-1].append(value_282)
                        local_t2p_l203_4e0e49947a_282 = value_282
                        _roots.scopes[-1].append(local_t2p_l203_4e0e49947a_282)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_284 = local_t2p_l202_29620d5fd4_275
                        value_285 = _Cell(value_284)
                        _stmt_stack[-1].append(value_285)
                        value_286 = local_t2p_l203_4e0e49947a_282
                        value_287 = _Cell(value_286)
                        _stmt_stack[-1].append(value_287)
                        value_288 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsGetProperty_39229____052027f0e0(state, value_285, value_287)
                        _stmt_stack[-1].append(value_288)
                        local_t2p_l204_5d2babe075_288 = value_288
                        _roots.scopes[-1].append(local_t2p_l204_5d2babe075_288)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_290 = local_t2p_l204_5d2babe075_288
                    value_291 = _Cell(value_290)
                    _stmt_stack[-1].append(value_291)
                    value_292 = local_t2p_l202_29620d5fd4_275
                    value_293 = _Cell(value_292)
                    _stmt_stack[-1].append(value_293)
                    value_294 = local_t2p_l203_4e0e49947a_282
                    value_295 = _Cell(value_294)
                    _stmt_stack[-1].append(value_295)
                    with _roots.heap.scope_context:
                        try:
                            value_296 = "\n"
                            value_297 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_296,))
                            value_298 = _Cell(value_297)
                            value_299 = _Vector([value_298], 1)
                            local_t2p_l205_1523613f66_299 = _roots.bind(_Cell(value_299))
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_301 = _roots.keep(local_t2p_l205_1523613f66_299)
                        value_302 = value_301
                    value_303 = _Cell(value_302)
                    _stmt_stack[-1].append(value_303)
                    value_304 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsCallPropertyMember_1296_e1a53335a3(state, value_291, value_293, value_295, value_303)
                    _stmt_stack[-1].append(value_304)
                    value_305 = value_304
                value_306 = _Cell(value_305)
                _stmt_stack[-1].append(value_306)
                value_307 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_271, value_306)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_308 = local_t2p_l177_6943ff4e80_17
                value_309 = _Cell(value_308)
                _stmt_stack[-1].append(value_309)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_310 = local_t2p_l176_e12fe5541c_13
                        value_311 = _Cell(value_310)
                        _stmt_stack[-1].append(value_311)
                        value_312 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_311)
                        _stmt_stack[-1].append(value_312)
                        local_t2p_l206_5d7f623191_312 = value_312
                        _roots.scopes[-1].append(local_t2p_l206_5d7f623191_312)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_314 = local_t2p_l206_5d7f623191_312
                        value_315 = _Cell(value_314)
                        _stmt_stack[-1].append(value_315)
                        value_316 = "indexOf"
                        value_317 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_316,))
                        _stmt_stack[-1].append(value_317)
                        value_318 = _Cell(value_317)
                        _stmt_stack[-1].append(value_318)
                        value_319 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsPreparePropertyKey_1256_2959aa86f3(state, value_315, value_318)
                        _stmt_stack[-1].append(value_319)
                        local_t2p_l207_f203ca8f52_319 = value_319
                        _roots.scopes[-1].append(local_t2p_l207_f203ca8f52_319)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_321 = local_t2p_l206_5d7f623191_312
                        value_322 = _Cell(value_321)
                        _stmt_stack[-1].append(value_322)
                        value_323 = local_t2p_l207_f203ca8f52_319
                        value_324 = _Cell(value_323)
                        _stmt_stack[-1].append(value_324)
                        value_325 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsGetProperty_39229____052027f0e0(state, value_322, value_324)
                        _stmt_stack[-1].append(value_325)
                        local_t2p_l208_22c452a454_325 = value_325
                        _roots.scopes[-1].append(local_t2p_l208_22c452a454_325)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_327 = local_t2p_l208_22c452a454_325
                    value_328 = _Cell(value_327)
                    _stmt_stack[-1].append(value_328)
                    value_329 = local_t2p_l206_5d7f623191_312
                    value_330 = _Cell(value_329)
                    _stmt_stack[-1].append(value_330)
                    value_331 = local_t2p_l207_f203ca8f52_319
                    value_332 = _Cell(value_331)
                    _stmt_stack[-1].append(value_332)
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_333 = local_t2p_l175_9a4619eb6b_9
                            value_334 = _Cell(value_333)
                            _stmt_stack[-1].append(value_334)
                            value_335 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_334)
                            _stmt_stack[-1].append(value_335)
                            value_336 = _Cell(value_335)
                            _stmt_stack[-1].append(value_336)
                            value_337 = 2.0
                            value_338 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_337,))
                            _stmt_stack[-1].append(value_338)
                            value_339 = _Cell(value_338)
                            _stmt_stack[-1].append(value_339)
                            value_340 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGetKey_352536____6b528d1819(state, value_336, value_339)
                            _stmt_stack[-1].append(value_340)
                            value_341 = _Cell(value_340)
                            _stmt_stack[-1].append(value_341)
                            value_342 = _roots.keep(_Vector([value_341], 1))
                            local_t2p_l209_724b6680cc_342 = _roots.bind(_Cell(value_342))
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_344 = _roots.keep(local_t2p_l209_724b6680cc_342)
                        value_345 = value_344
                    value_346 = _Cell(value_345)
                    _stmt_stack[-1].append(value_346)
                    value_347 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsCallPropertyMember_1296_e1a53335a3(state, value_328, value_330, value_332, value_346)
                    _stmt_stack[-1].append(value_347)
                    value_348 = value_347
                value_349 = _Cell(value_348)
                _stmt_stack[-1].append(value_349)
                value_350 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_309, value_349)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_351 = local_t2p_l177_6943ff4e80_17
                value_352 = _Cell(value_351)
                _stmt_stack[-1].append(value_352)
                value_353 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_352)
                _stmt_stack[-1].append(value_353)
                value_354 = _Cell(value_353)
                _stmt_stack[-1].append(value_354)
                value_355 = 1.0
                value_356 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_355,))
                _stmt_stack[-1].append(value_356)
                value_357 = _Cell(value_356)
                _stmt_stack[-1].append(value_357)
                value_358 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsNegate_155810____b7009050f0(state, value_357)
                _stmt_stack[-1].append(value_358)
                value_359 = _Cell(value_358)
                _stmt_stack[-1].append(value_359)
                value_360 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsStrictEqual_116566____0f31831115(state, value_354, value_359)
                value_361 = value_360
                value_362 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_361,))
                _stmt_stack[-1].append(value_362)
                value_363 = _Cell(value_362)
                _stmt_stack[-1].append(value_363)
                value_364 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_133328____bd14c9e5fd(state, value_363)
                if value_364:
                    _stmt_stack.append([])
                    try:
                        value_365 = local_t2p_l173_06567c6827_4.get()
                        _stmt_stack[-1].append(value_365)
                        raise _Thrown("_exception_e18b50ad06c684", value_365, True)
                    except (_Return, _Thrown) as _stmt_error:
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
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_366 = local_t2p_l177_6943ff4e80_17
                            value_367 = _Cell(value_366)
                            _stmt_stack[-1].append(value_367)
                            value_368 = _Cell("index")
                            _stmt_stack[-1].append(value_368)
                            value_369 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_367, value_368)
                            _stmt_stack[-1].append(value_369)
                            local_t2p_l210_0f00f135c2_369 = value_369
                            _roots.scopes[-1].append(local_t2p_l210_0f00f135c2_369)
                        except (_Return, _Thrown) as _stmt_error:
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
                                value_371 = local_t2p_l210_0f00f135c2_369
                                value_372 = _Cell(value_371)
                                _stmt_stack[-1].append(value_372)
                                value_373 = local_t2p_l172_329f1406cf_3.get()
                                _stmt_stack[-1].append(value_373)
                                value_374 = _Cell(value_373)
                                _stmt_stack[-1].append(value_374)
                                value_375 = _Cell("offset")
                                _stmt_stack[-1].append(value_375)
                                value_376 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsGet_39012____fd669cfbf1(state, value_374, value_375)
                                _stmt_stack[-1].append(value_376)
                                value_377 = _Cell(value_376)
                                _stmt_stack[-1].append(value_377)
                                value_378 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsSubtract_364052____907cf2c74e(state, value_372, value_377)
                                _stmt_stack[-1].append(value_378)
                                local_t2p_l211_804722c2e7_378 = value_378
                                _roots.scopes[-1].append(local_t2p_l211_804722c2e7_378)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_380 = local_t2p_l177_6943ff4e80_17
                                value_381 = _Cell(value_380)
                                _stmt_stack[-1].append(value_381)
                                value_382 = local_t2p_l211_804722c2e7_378
                                value_383 = _Cell(value_382)
                                _stmt_stack[-1].append(value_383)
                                value_384 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_381, value_383)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_385 = local_t2p_l211_804722c2e7_378
                            value_386 = value_385
                        value_387 = _roots.keep(value_386)
                    value_388 = _roots.keep(value_387)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                while True:
                    _stmt_stack.append([])
                    try:
                        value_389 = local_t2p_l177_6943ff4e80_17
                        value_390 = _Cell(value_389)
                        _stmt_stack[-1].append(value_390)
                        value_391 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_390)
                        _stmt_stack[-1].append(value_391)
                        value_392 = _Cell(value_391)
                        _stmt_stack[-1].append(value_392)
                        value_393 = 0.0
                        value_394 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_393,))
                        _stmt_stack[-1].append(value_394)
                        value_395 = _Cell(value_394)
                        _stmt_stack[-1].append(value_395)
                        value_396 = _Cell("Gt")
                        _stmt_stack[-1].append(value_396)
                        value_397 = unit_de618a50001c.fn_t2p_rt_core_ts_jsRelational_365140____715cd701ef(state, value_392, value_395, value_396)
                        value_398 = value_397
                        value_399 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_398,))
                        _stmt_stack[-1].append(value_399)
                        value_400 = _Cell(value_399)
                        _stmt_stack[-1].append(value_400)
                        value_401 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_133328____bd14c9e5fd(state, value_400)
                        value_402 = value_401
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    if not value_402:
                        break
                    try:
                        _stmt_stack.append([])
                        try:
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    value_403 = local_t2p_l176_e12fe5541c_13
                                    value_404 = _Cell(value_403)
                                    _stmt_stack[-1].append(value_404)
                                    value_405 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_404)
                                    _stmt_stack[-1].append(value_405)
                                    value_406 = _Cell(value_405)
                                    _stmt_stack[-1].append(value_406)
                                    value_407 = local_t2p_l177_6943ff4e80_17
                                    value_408 = _Cell(value_407)
                                    _stmt_stack[-1].append(value_408)
                                    value_409 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_408)
                                    _stmt_stack[-1].append(value_409)
                                    value_410 = _Cell(value_409)
                                    _stmt_stack[-1].append(value_410)
                                    value_411 = 1.0
                                    value_412 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_411,))
                                    _stmt_stack[-1].append(value_412)
                                    value_413 = _Cell(value_412)
                                    _stmt_stack[-1].append(value_413)
                                    value_414 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsSubtract_364052____907cf2c74e(state, value_410, value_413)
                                    _stmt_stack[-1].append(value_414)
                                    value_415 = _Cell(value_414)
                                    _stmt_stack[-1].append(value_415)
                                    value_416 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGetKey_352536____6b528d1819(state, value_406, value_415)
                                    _stmt_stack[-1].append(value_416)
                                    local_t2p_l212_c44a312e45_416 = value_416
                                    _roots.scopes[-1].append(local_t2p_l212_c44a312e45_416)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_418 = local_t2p_l212_c44a312e45_416
                                    value_419 = _Cell(value_418)
                                    _stmt_stack[-1].append(value_419)
                                    value_420 = "endsWith"
                                    value_421 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_420,))
                                    _stmt_stack[-1].append(value_421)
                                    value_422 = _Cell(value_421)
                                    _stmt_stack[-1].append(value_422)
                                    value_423 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsPreparePropertyKey_1256_2959aa86f3(state, value_419, value_422)
                                    _stmt_stack[-1].append(value_423)
                                    local_t2p_l213_82c75efeee_423 = value_423
                                    _roots.scopes[-1].append(local_t2p_l213_82c75efeee_423)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_425 = local_t2p_l212_c44a312e45_416
                                    value_426 = _Cell(value_425)
                                    _stmt_stack[-1].append(value_426)
                                    value_427 = local_t2p_l213_82c75efeee_423
                                    value_428 = _Cell(value_427)
                                    _stmt_stack[-1].append(value_428)
                                    value_429 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsGetProperty_39229____052027f0e0(state, value_426, value_428)
                                    _stmt_stack[-1].append(value_429)
                                    local_t2p_l214_0cab2ba1c0_429 = value_429
                                    _roots.scopes[-1].append(local_t2p_l214_0cab2ba1c0_429)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_431 = local_t2p_l214_0cab2ba1c0_429
                                value_432 = _Cell(value_431)
                                _stmt_stack[-1].append(value_432)
                                value_433 = local_t2p_l212_c44a312e45_416
                                value_434 = _Cell(value_433)
                                _stmt_stack[-1].append(value_434)
                                value_435 = local_t2p_l213_82c75efeee_423
                                value_436 = _Cell(value_435)
                                _stmt_stack[-1].append(value_436)
                                with _roots.heap.scope_context:
                                    try:
                                        value_437 = " (<anonymous>)"
                                        value_438 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_437,))
                                        value_439 = _Cell(value_438)
                                        value_440 = _Vector([value_439], 1)
                                        local_t2p_l215_d22d0faa12_440 = _roots.bind(_Cell(value_440))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_442 = _roots.keep(local_t2p_l215_d22d0faa12_440)
                                    value_443 = value_442
                                value_444 = _Cell(value_443)
                                _stmt_stack[-1].append(value_444)
                                value_445 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsCallPropertyMember_1296_e1a53335a3(state, value_432, value_434, value_436, value_444)
                                _stmt_stack[-1].append(value_445)
                                value_446 = value_445
                            value_447 = _Cell(value_446)
                            _stmt_stack[-1].append(value_447)
                            value_448 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_133328____bd14c9e5fd(state, value_447)
                            value_449 = not (value_448)
                            value_450 = value_449
                            value_451 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_450,))
                            _stmt_stack[-1].append(value_451)
                            value_452 = _Cell(value_451)
                            _stmt_stack[-1].append(value_452)
                            value_453 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_133328____bd14c9e5fd(state, value_452)
                            if value_453:
                                _stmt_stack.append([])
                                try:
                                    raise _Break()
                                except (_Return, _Thrown) as _stmt_error:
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
                                with _roots.heap.scope_context:
                                    _stmt_stack.append([])
                                    try:
                                        value_454 = local_t2p_l177_6943ff4e80_17
                                        value_455 = _Cell(value_454)
                                        _stmt_stack[-1].append(value_455)
                                        value_456 = _Cell("index")
                                        _stmt_stack[-1].append(value_456)
                                        value_457 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_455, value_456)
                                        _stmt_stack[-1].append(value_457)
                                        local_t2p_l216_8c17a7d239_457 = value_457
                                        _roots.scopes[-1].append(local_t2p_l216_8c17a7d239_457)
                                    except (_Return, _Thrown) as _stmt_error:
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
                                            value_459 = local_t2p_l216_8c17a7d239_457
                                            value_460 = _Cell(value_459)
                                            _stmt_stack[-1].append(value_460)
                                            value_461 = 1.0
                                            value_462 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_461,))
                                            _stmt_stack[-1].append(value_462)
                                            value_463 = _Cell(value_462)
                                            _stmt_stack[-1].append(value_463)
                                            value_464 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsSubtract_364052____907cf2c74e(state, value_460, value_463)
                                            _stmt_stack[-1].append(value_464)
                                            local_t2p_l217_b4ca42f6f8_464 = value_464
                                            _roots.scopes[-1].append(local_t2p_l217_b4ca42f6f8_464)
                                        except (_Return, _Thrown) as _stmt_error:
                                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                _stmt_stack[-2].append(_stmt_error.value)
                                            raise
                                        finally:
                                            _stmt_stack.pop()
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        _stmt_stack.append([])
                                        try:
                                            value_466 = local_t2p_l177_6943ff4e80_17
                                            value_467 = _Cell(value_466)
                                            _stmt_stack[-1].append(value_467)
                                            value_468 = local_t2p_l217_b4ca42f6f8_464
                                            value_469 = _Cell(value_468)
                                            _stmt_stack[-1].append(value_469)
                                            value_470 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_467, value_469)
                                        except (_Return, _Thrown) as _stmt_error:
                                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                _stmt_stack[-2].append(_stmt_error.value)
                                            raise
                                        finally:
                                            _stmt_stack.pop()
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        value_471 = local_t2p_l217_b4ca42f6f8_464
                                        value_472 = value_471
                                    value_473 = _roots.keep(value_472)
                                value_474 = _roots.keep(value_473)
                        except (_Return, _Thrown) as _stmt_error:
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
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_475 = local_t2p_l176_e12fe5541c_13
                        value_476 = _Cell(value_475)
                        _stmt_stack[-1].append(value_476)
                        value_477 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_476)
                        _stmt_stack[-1].append(value_477)
                        local_t2p_l218_d0778f7314_477 = value_477
                        _roots.scopes[-1].append(local_t2p_l218_d0778f7314_477)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_479 = local_t2p_l218_d0778f7314_477
                        value_480 = _Cell(value_479)
                        _stmt_stack[-1].append(value_480)
                        value_481 = "splice"
                        value_482 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_481,))
                        _stmt_stack[-1].append(value_482)
                        value_483 = _Cell(value_482)
                        _stmt_stack[-1].append(value_483)
                        value_484 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsPreparePropertyKey_1256_2959aa86f3(state, value_480, value_483)
                        _stmt_stack[-1].append(value_484)
                        local_t2p_l219_02df5149c4_484 = value_484
                        _roots.scopes[-1].append(local_t2p_l219_02df5149c4_484)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_486 = local_t2p_l218_d0778f7314_477
                        value_487 = _Cell(value_486)
                        _stmt_stack[-1].append(value_487)
                        value_488 = local_t2p_l219_02df5149c4_484
                        value_489 = _Cell(value_488)
                        _stmt_stack[-1].append(value_489)
                        value_490 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsGetProperty_39229____052027f0e0(state, value_487, value_489)
                        _stmt_stack[-1].append(value_490)
                        local_t2p_l220_e44eb8cb0e_490 = value_490
                        _roots.scopes[-1].append(local_t2p_l220_e44eb8cb0e_490)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_492 = local_t2p_l220_e44eb8cb0e_490
                    value_493 = _Cell(value_492)
                    _stmt_stack[-1].append(value_493)
                    value_494 = local_t2p_l218_d0778f7314_477
                    value_495 = _Cell(value_494)
                    _stmt_stack[-1].append(value_495)
                    value_496 = local_t2p_l219_02df5149c4_484
                    value_497 = _Cell(value_496)
                    _stmt_stack[-1].append(value_497)
                    with _roots.heap.scope_context:
                        try:
                            value_498 = _Vector([], 0)
                            local_t2p_l221_d6c300ab65_498 = _roots.bind(_Cell(value_498))
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_500 = local_t2p_l221_d6c300ab65_498.get()
                            _stmt_stack[-1].append(value_500)
                            value_501 = local_t2p_l177_6943ff4e80_17
                            value_502 = _Cell(value_501)
                            _stmt_stack[-1].append(value_502)
                            value_503 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_502)
                            _stmt_stack[-1].append(value_503)
                            value_504 = value_500.capacity
                            try:
                                value_500.cells.append(_Cell(value_503))
                                value_505 = len(value_500.cells)
                                value_500.capacity = value_504 if value_505 <= value_504 else max(value_505, max(1, value_504 * 2))
                                if value_500.capacity != value_504:
                                    value_500.owner = object()
                            except (MemoryError, OverflowError):
                                raise PortableFault(1, None)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_506 = local_t2p_l221_d6c300ab65_498.get()
                            _stmt_stack[-1].append(value_506)
                            value_507 = _Cell("Infinity")
                            _stmt_stack[-1].append(value_507)
                            value_508 = _Cell(True)
                            _stmt_stack[-1].append(value_508)
                            value_509 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_507, value_508)
                            _stmt_stack[-1].append(value_509)
                            value_510 = value_506.capacity
                            try:
                                value_506.cells.append(_Cell(value_509))
                                value_511 = len(value_506.cells)
                                value_506.capacity = value_510 if value_511 <= value_510 else max(value_511, max(1, value_510 * 2))
                                if value_506.capacity != value_510:
                                    value_506.owner = object()
                            except (MemoryError, OverflowError):
                                raise PortableFault(1, None)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_512 = _roots.keep(local_t2p_l221_d6c300ab65_498)
                            value_513 = _Cell(value_512)
                            _stmt_stack[-1].append(value_513)
                            value_514 = local_t2p_l174_40543aba3e_5.get()
                            _stmt_stack[-1].append(value_514)
                            value_515 = _Cell(value_514)
                            _stmt_stack[-1].append(value_515)
                            value_516 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                            _stmt_stack[-1].append(value_516)
                            value_517 = _Cell(value_516)
                            _stmt_stack[-1].append(value_517)
                            with _roots.heap.scope_context:
                                try:
                                    value_518 = _Vector([], 0)
                                    local_t2p_l222_6f0d581dde_518 = _roots.bind(_Cell(value_518))
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_520 = _roots.keep(local_t2p_l222_6f0d581dde_518)
                                value_521 = value_520
                            value_522 = _Cell(value_521)
                            _stmt_stack[-1].append(value_522)
                            value_523 = _Cell("getOuterStack")
                            _stmt_stack[-1].append(value_523)
                            value_524 = _Cell(True)
                            _stmt_stack[-1].append(value_524)
                            value_525 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsCallSource_90212____7ac7db4136(state, value_515, value_517, value_522, value_523, value_524)
                            _stmt_stack[-1].append(value_525)
                            value_526 = _Cell(value_525)
                            _stmt_stack[-1].append(value_526)
                            value_527 = unit_73e301235121.fn_t2p_rt_core_ts_jsSpreadInto_287229____f4274b8655(state, value_513, value_526)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_528 = _roots.keep(local_t2p_l221_d6c300ab65_498)
                        value_529 = value_528
                    value_530 = _Cell(value_529)
                    _stmt_stack[-1].append(value_530)
                    value_531 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsCallPropertyMember_1296_e1a53335a3(state, value_493, value_495, value_497, value_530)
                    _stmt_stack[-1].append(value_531)
                    value_532 = value_531
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                        value_533 = local_t2p_l173_06567c6827_4.get()
                        local_t2p_l223_5ab93ccfa9_533 = value_533
                        _roots.scopes[-1].append(local_t2p_l223_5ab93ccfa9_533)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    try:
                        value_535 = "stack"
                        value_536 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_535,))
                        local_t2p_l224_cf6aece5de_536 = value_536
                        _roots.scopes[-1].append(local_t2p_l224_cf6aece5de_536)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    value_538 = local_t2p_l176_e12fe5541c_13
                                    value_539 = _Cell(value_538)
                                    _stmt_stack[-1].append(value_539)
                                    value_540 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_539)
                                    _stmt_stack[-1].append(value_540)
                                    local_t2p_l225_a8efe57cb0_540 = value_540
                                    _roots.scopes[-1].append(local_t2p_l225_a8efe57cb0_540)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_542 = local_t2p_l225_a8efe57cb0_540
                                    value_543 = _Cell(value_542)
                                    _stmt_stack[-1].append(value_543)
                                    value_544 = "join"
                                    value_545 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_544,))
                                    _stmt_stack[-1].append(value_545)
                                    value_546 = _Cell(value_545)
                                    _stmt_stack[-1].append(value_546)
                                    value_547 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsPreparePropertyKey_1256_2959aa86f3(state, value_543, value_546)
                                    _stmt_stack[-1].append(value_547)
                                    local_t2p_l226_6c9e9c148d_547 = value_547
                                    _roots.scopes[-1].append(local_t2p_l226_6c9e9c148d_547)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_549 = local_t2p_l225_a8efe57cb0_540
                                    value_550 = _Cell(value_549)
                                    _stmt_stack[-1].append(value_550)
                                    value_551 = local_t2p_l226_6c9e9c148d_547
                                    value_552 = _Cell(value_551)
                                    _stmt_stack[-1].append(value_552)
                                    value_553 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsGetProperty_39229____052027f0e0(state, value_550, value_552)
                                    _stmt_stack[-1].append(value_553)
                                    local_t2p_l227_2d4d13c241_553 = value_553
                                    _roots.scopes[-1].append(local_t2p_l227_2d4d13c241_553)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_555 = local_t2p_l227_2d4d13c241_553
                                value_556 = _Cell(value_555)
                                _stmt_stack[-1].append(value_556)
                                value_557 = local_t2p_l225_a8efe57cb0_540
                                value_558 = _Cell(value_557)
                                _stmt_stack[-1].append(value_558)
                                value_559 = local_t2p_l226_6c9e9c148d_547
                                value_560 = _Cell(value_559)
                                _stmt_stack[-1].append(value_560)
                                with _roots.heap.scope_context:
                                    try:
                                        value_561 = "\n"
                                        value_562 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_561,))
                                        value_563 = _Cell(value_562)
                                        value_564 = _Vector([value_563], 1)
                                        local_t2p_l228_6a7fb1bc94_564 = _roots.bind(_Cell(value_564))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_566 = _roots.keep(local_t2p_l228_6a7fb1bc94_564)
                                    value_567 = value_566
                                value_568 = _Cell(value_567)
                                _stmt_stack[-1].append(value_568)
                                value_569 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsCallPropertyMember_1296_e1a53335a3(state, value_556, value_558, value_560, value_568)
                                _stmt_stack[-1].append(value_569)
                                value_570 = value_569
                            local_t2p_l229_5aaa784563_570 = value_570
                            _roots.scopes[-1].append(local_t2p_l229_5aaa784563_570)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_572 = local_t2p_l223_5ab93ccfa9_533
                            value_573 = _Cell(value_572)
                            _stmt_stack[-1].append(value_573)
                            value_574 = local_t2p_l224_cf6aece5de_536
                            value_575 = _Cell(value_574)
                            _stmt_stack[-1].append(value_575)
                            value_576 = local_t2p_l229_5aaa784563_570
                            value_577 = _Cell(value_576)
                            _stmt_stack[-1].append(value_577)
                            value_578 = _Cell(True)
                            _stmt_stack[-1].append(value_578)
                            value_579 = unit_de618a50001c.fn_t2p_rt_core_ts_jsSetKeyMode_348268____62982283cd(state, value_573, value_575, value_577, value_578)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_580 = local_t2p_l229_5aaa784563_570
                        value_581 = value_580
                    value_582 = _roots.keep(value_581)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_583 = local_t2p_l173_06567c6827_4.get()
                _stmt_stack[-1].append(value_583)
                raise _Thrown("_exception_e18b50ad06c684", value_583, True)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_584 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_584)
                raise _Return(value_584)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_vendor_cordis_src_utils_ts_buildOuterSta_098e6edee5 = False
def fn_vendor_cordis_src_utils_ts_buildOuterSta_098e6edee5(state, local_t2p_l251_ee109d0e5e_0, local_t2p_l252_8ef0626be3_1, local_t2p_l253_976a7ba71d_2, local_t2p_l254_9eb1c5a67d_3):
    "Generated function: fn_vendor_cordis_src_utils_ts_buildOuterSta_098e6edee5"
    global _linked_fn_vendor_cordis_src_utils_ts_buildOuterSta_098e6edee5, unit_978244ecfe9e, unit_9cf40e83cb9a, unit_a3f5c78ce292, unit_d79bc5f7d0bd, unit_fa6768f26563
    if not _linked_fn_vendor_cordis_src_utils_ts_buildOuterSta_098e6edee5:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_vendor_cordis_src_utils_ts_buildOuterSta_098e6edee5 = True
    with state._heap.frame(state, (local_t2p_l251_ee109d0e5e_0, local_t2p_l252_8ef0626be3_1, local_t2p_l253_976a7ba71d_2, local_t2p_l254_9eb1c5a67d_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    try:
                        value_5 = local_t2p_l254_9eb1c5a67d_3.get()
                        local_t2p_l255_f3b5395029_5 = value_5
                        _roots.scopes[-1].append(local_t2p_l255_f3b5395029_5)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_7 = local_t2p_l255_f3b5395029_5
                    value_8 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                    _stmt_stack[-1].append(value_8)
                    value_9 = _storage._equal_e18b50ad06c684(value_7, value_8)
                    if value_9:
                        value_11 = 0.0
                        value_12 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_11,))
                        _stmt_stack[-1].append(value_12)
                        value_10 = value_12
                    else:
                        value_13 = local_t2p_l255_f3b5395029_5
                        value_10 = value_13
                    value_14 = _roots.keep(value_10)
                local_t2p_l256_f6bd75e590_14 = value_14
                _roots.scopes[-1].append(local_t2p_l256_f6bd75e590_14)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_16 = _Cell("outerError")
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(False)
                _stmt_stack[-1].append(value_17)
                value_18 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_16, value_17)
                _stmt_stack[-1].append(value_18)
                local_t2p_l257_5f50f1db47_18 = value_18
                _roots.scopes[-1].append(local_t2p_l257_5f50f1db47_18)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_20 = local_t2p_l257_5f50f1db47_18
                value_21 = _Cell(value_20)
                _stmt_stack[-1].append(value_21)
                value_22 = _Cell("Error")
                _stmt_stack[-1].append(value_22)
                value_23 = _Cell(True)
                _stmt_stack[-1].append(value_23)
                value_24 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_22, value_23)
                _stmt_stack[-1].append(value_24)
                value_25 = _Cell(value_24)
                _stmt_stack[-1].append(value_25)
                with _roots.heap.scope_context:
                    try:
                        value_26 = _Vector([], 0)
                        local_t2p_l258_e93f55970c_26 = _roots.bind(_Cell(value_26))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_28 = _roots.keep(local_t2p_l258_e93f55970c_26)
                    value_29 = value_28
                value_30 = _Cell(value_29)
                _stmt_stack[-1].append(value_30)
                value_31 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsConstruct_92536____eb569546dd(state, value_25, value_30)
                _stmt_stack[-1].append(value_31)
                value_32 = _Cell(value_31)
                _stmt_stack[-1].append(value_32)
                value_33 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_21, value_32)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_34 = _Cell("")
                _stmt_stack[-1].append(value_34)
                value_35 = _Cell(0.0)
                _stmt_stack[-1].append(value_35)
                value_36 = _Cell("")
                _stmt_stack[-1].append(value_36)
                value_37 = _Cell(False)
                _stmt_stack[-1].append(value_37)
                value_38 = _Cell(True)
                _stmt_stack[-1].append(value_38)
                value_39 = local_t2p_l256_f6bd75e590_14
                value_40 = _Cell(value_39)
                _stmt_stack[-1].append(value_40)
                value_41 = local_t2p_l257_5f50f1db47_18
                value_42 = _Cell(value_41)
                _stmt_stack[-1].append(value_42)
                def value_43(capture0, capture1):
                    def invoke(argument2, argument3, argument4, argument5):
                        return fn_vendor_cordis_src_utils_ts_t2p_call_1086_5d04cc79af(state, capture0, capture1, _Cell(argument2), _Cell(argument3), _Cell(argument4), _Cell(argument5))
                    def clone():
                        value_44 = capture0.get()
                        value_45 = _storage._copy_e18b50ad06c684(value_44, True)
                        value_46 = _Cell(value_45)
                        value_47 = capture1.get()
                        value_48 = _Cell(value_47)
                        return value_43(value_46, value_48)
                    return _Function(fn_vendor_cordis_src_utils_ts_t2p_call_1086_5d04cc79af, invoke, clone, state._function_code(fn_vendor_cordis_src_utils_ts_t2p_call_1086_5d04cc79af), (state, capture0, capture1,))
                value_49 = _roots.keep(value_43(value_40, value_42))
                value_50 = _Cell(value_49)
                _stmt_stack[-1].append(value_50)
                value_51 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsSourceCallable_69247____948cef9c8f(state, value_34, value_35, value_36, value_37, value_38, value_50)
                _stmt_stack[-1].append(value_51)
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
            try:
                value_52 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _roots.operands[0].append(value_52)
                return value_52
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_vendor_cordis_src_utils_ts_t2p_method_78_a8db671d9e = False
def fn_vendor_cordis_src_utils_ts_t2p_method_78_a8db671d9e(state, local_t2p_l426_7af04a8f4d_0, local_t2p_l427_7597dba74e_1):
    "Generated function: fn_vendor_cordis_src_utils_ts_t2p_method_78_a8db671d9e"
    global _linked_fn_vendor_cordis_src_utils_ts_t2p_method_78_a8db671d9e, unit_a3f5c78ce292, unit_c5fed1039dd5, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f27a6b9cd6f7
    if not _linked_fn_vendor_cordis_src_utils_ts_t2p_method_78_a8db671d9e:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        _linked_fn_vendor_cordis_src_utils_ts_t2p_method_78_a8db671d9e = True
    with state._heap.frame(state, (local_t2p_l426_7af04a8f4d_0, local_t2p_l427_7597dba74e_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_3 = local_t2p_l427_7597dba74e_1.get()
                        _stmt_stack[-1].append(value_3)
                        value_4 = _Cell(value_3)
                        _stmt_stack[-1].append(value_4)
                        value_5 = _Cell("map")
                        _stmt_stack[-1].append(value_5)
                        value_6 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsGet_39012____fd669cfbf1(state, value_4, value_5)
                        _stmt_stack[-1].append(value_6)
                        local_t2p_l428_bb839307d8_6 = value_6
                        _roots.scopes[-1].append(local_t2p_l428_bb839307d8_6)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_8 = local_t2p_l428_bb839307d8_6
                        value_9 = _Cell(value_8)
                        _stmt_stack[-1].append(value_9)
                        value_10 = "values"
                        value_11 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_10,))
                        _stmt_stack[-1].append(value_11)
                        value_12 = _Cell(value_11)
                        _stmt_stack[-1].append(value_12)
                        value_13 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsPreparePropertyKey_1256_2959aa86f3(state, value_9, value_12)
                        _stmt_stack[-1].append(value_13)
                        local_t2p_l429_566fb868c4_13 = value_13
                        _roots.scopes[-1].append(local_t2p_l429_566fb868c4_13)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_15 = local_t2p_l428_bb839307d8_6
                        value_16 = _Cell(value_15)
                        _stmt_stack[-1].append(value_16)
                        value_17 = local_t2p_l429_566fb868c4_13
                        value_18 = _Cell(value_17)
                        _stmt_stack[-1].append(value_18)
                        value_19 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsGetProperty_39229____052027f0e0(state, value_16, value_18)
                        _stmt_stack[-1].append(value_19)
                        local_t2p_l430_688a88d892_19 = value_19
                        _roots.scopes[-1].append(local_t2p_l430_688a88d892_19)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_21 = local_t2p_l430_688a88d892_19
                    value_22 = _Cell(value_21)
                    _stmt_stack[-1].append(value_22)
                    value_23 = local_t2p_l428_bb839307d8_6
                    value_24 = _Cell(value_23)
                    _stmt_stack[-1].append(value_24)
                    value_25 = local_t2p_l429_566fb868c4_13
                    value_26 = _Cell(value_25)
                    _stmt_stack[-1].append(value_26)
                    with _roots.heap.scope_context:
                        try:
                            value_27 = _Vector([], 0)
                            local_t2p_l431_a3c7a6ae7b_27 = _roots.bind(_Cell(value_27))
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_29 = _roots.keep(local_t2p_l431_a3c7a6ae7b_27)
                        value_30 = value_29
                    value_31 = _Cell(value_30)
                    _stmt_stack[-1].append(value_31)
                    value_32 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsCallPropertyMember_1296_e1a53335a3(state, value_22, value_24, value_26, value_31)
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

_linked_fn_vendor_cordis_src_utils_ts_t2p_call_vend_5b2a645ba8 = False
def fn_vendor_cordis_src_utils_ts_t2p_call_vend_5b2a645ba8(state, local_t2p_l522_60f1e343f3_0, local_t2p_l523_dc52ff6926_1, local_t2p_l524_fe15ee999e_2, local_t2p_l525_a3d70e171d_3):
    "Generated function: fn_vendor_cordis_src_utils_ts_t2p_call_vend_5b2a645ba8"
    global _linked_fn_vendor_cordis_src_utils_ts_t2p_call_vend_5b2a645ba8, unit_309c3ac679f3, unit_4d89f1d7a209
    if not _linked_fn_vendor_cordis_src_utils_ts_t2p_call_vend_5b2a645ba8:
        from harness._translated.units.vendor.cordis.src.utils_462e68b147.functions import part_4 as unit_309c3ac679f3
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        _linked_fn_vendor_cordis_src_utils_ts_t2p_call_vend_5b2a645ba8 = True
    with state._heap.frame(state, (local_t2p_l522_60f1e343f3_0, local_t2p_l523_dc52ff6926_1, local_t2p_l524_fe15ee999e_2, local_t2p_l525_a3d70e171d_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l523_dc52ff6926_1.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l525_a3d70e171d_3.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l522_60f1e343f3_0.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l525_a3d70e171d_3.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(0.0)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsArg_101821____add279c5ed(state, value_12, value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = local_t2p_l525_a3d70e171d_3.get()
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(1.0)
                _stmt_stack[-1].append(value_18)
                value_19 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsArg_101821____add279c5ed(state, value_17, value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = unit_309c3ac679f3.fn_vendor_cordis_src_utils_ts_getTraceable__2eb7423f14(state, value_6, value_8, value_10, value_15, value_20)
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

_linked_fn_vendor_cordis_src_utils_ts_t2p_call_1086_5d04cc79af = False
def fn_vendor_cordis_src_utils_ts_t2p_call_1086_5d04cc79af(state, local_t2p_l714_8cfc59fefb_0, local_t2p_l715_cfe8407563_1, local_t2p_l716_627dc18c6e_2, local_t2p_l717_52e2ccf3b4_3, local_t2p_l718_7619bdef54_4, local_t2p_l719_923b901014_5):
    "Generated function: fn_vendor_cordis_src_utils_ts_t2p_call_1086_5d04cc79af"
    global _linked_fn_vendor_cordis_src_utils_ts_t2p_call_1086_5d04cc79af, unit_b350aa6fa179
    if not _linked_fn_vendor_cordis_src_utils_ts_t2p_call_1086_5d04cc79af:
        from harness._translated.units.vendor.cordis.src.utils_462e68b147.functions import part_5 as unit_b350aa6fa179
        _linked_fn_vendor_cordis_src_utils_ts_t2p_call_1086_5d04cc79af = True
    with state._heap.frame(state, (local_t2p_l714_8cfc59fefb_0, local_t2p_l715_cfe8407563_1, local_t2p_l716_627dc18c6e_2, local_t2p_l717_52e2ccf3b4_3, local_t2p_l718_7619bdef54_4, local_t2p_l719_923b901014_5,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_7 = local_t2p_l714_8cfc59fefb_0.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l715_cfe8407563_1.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l719_923b901014_5.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = local_t2p_l716_627dc18c6e_2.get()
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = local_t2p_l717_52e2ccf3b4_3.get()
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = unit_b350aa6fa179.fn_vendor_cordis_src_utils_ts_t2p_fn_10860__d626a3c64a(state, value_8, value_10, value_12, value_14, value_16)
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
